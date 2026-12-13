"""Simulation des trades (capital fictif) : un portefeuille par ratio gain:risque."""
import pandas as pd

import config


def run_trade(df: pd.DataFrame, sig: dict, ratio: float) -> dict:
    """Suit le trade bougie par bougie jusqu'au stop, à l'objectif ou à la clôture forcée.

    Règle prudente : si le stop et l'objectif sont touchés dans la même bougie,
    on considère que le stop a été touché en premier.
    """
    long = sig["side"] == "ACHAT"
    e, sl, d = sig["entry"], sig["sl"], sig["sl_dist"]
    tp = e + ratio * d if long else e - ratio * d
    day = df.index[sig["bar"]].date()
    exit_px, reason, j = None, None, sig["bar"]
    mfe = 0.0
    n = len(df)
    for j in range(sig["bar"] + 1, n):
        ts = df.index[j]
        if ts.date() != day:
            j -= 1
            exit_px, reason = float(df["close"].iloc[j]), "clôture forcée (fin de séance)"
            break
        h, l = df["high"].iloc[j], df["low"].iloc[j]
        fav = (h - e) if long else (e - l)
        mfe = max(mfe, fav / d)
        if (long and l <= sl) or (not long and h >= sl):
            exit_px, reason = sl, "stop-loss"
            break
        if (long and h >= tp) or (not long and l <= tp):
            exit_px, reason = tp, "take-profit"
            break
        if (ts + pd.Timedelta("5min")).strftime("%H:%M") >= config.FORCE_CLOSE:
            exit_px, reason = float(df["close"].iloc[j]), "clôture forcée (fin de séance)"
            break
    if exit_px is None:  # données terminées : trade encore ouvert
        return {"open": True, "tp": tp, "last_bar": j, "mfe_r": round(mfe, 2)}

    pts = (exit_px - e) if long else (e - exit_px)
    # Le prix a-t-il atteint l'objectif plus tard dans la séance ? (utile pour les pertes)
    later_tp = False
    if reason == "stop-loss":
        for k in range(j + 1, n):
            if df.index[k].date() != day:
                break
            if (long and df["high"].iloc[k] >= tp) or (not long and df["low"].iloc[k] <= tp):
                later_tp = True
                break
    return {"open": False, "tp": tp, "exit": exit_px, "exit_reason": reason,
            "exit_bar": j, "exit_time": df.index[j] + pd.Timedelta("5min"),
            "points": pts, "r_multiple": round(pts / d, 2), "mfe_r": round(mfe, 2),
            "bars_held": j - sig["bar"], "later_tp": later_tp}


def loss_analysis(sig: dict, res: dict) -> list:
    """Raisons probables d'une perte, pour l'apprentissage et la leçon du jour."""
    out = list(sig["entry_tags"])
    if res["exit_reason"] == "stop-loss":
        if res["bars_held"] <= 3:
            out.append("Stop touché en 15 min ou moins : entrée prématurée ou contre une impulsion")
        if res["mfe_r"] >= 0.5:
            out.append("Le prix est allé à plus de +0,5 R avant de se retourner : objectif peut-être trop loin")
        if res["later_tp"]:
            out.append("L'objectif a été atteint plus tard dans la séance : stop probablement trop serré")
    else:
        out.append("Clôture forcée en fin de séance : le mouvement n'a pas eu le temps de se développer")
    if not out:
        out.append("Aucun défaut repéré : perte « normale » d'un setup valide")
    return out


class Portfolio:
    def __init__(self, ratio: float, capital: float = config.CAPITAL_INITIAL,
                 eurusd: float = config.EURUSD_FALLBACK):
        self.ratio = ratio
        self.eurusd = eurusd
        self.capital = capital
        self.trades = []
        self.day = None
        self.day_pnl = 0.0
        self.day_trades = 0
        self.busy_until = -1

    def _new_day(self, day):
        if day != self.day:
            self.day, self.day_pnl, self.day_trades = day, 0.0, 0

    def can_trade(self, sig: dict):
        self._new_day(sig["time"].date())
        if sig["bar"] <= self.busy_until:
            return None, "position déjà ouverte"
        if config.TEST_MODE:
            risk = self.capital * config.RISK_PCT
            return (risk, "ok") if risk >= config.MIN_RISK_EUR else (None, "capital épuisé")
        if self.day_trades >= config.MAX_TRADES_PER_DAY:
            return None, "3 trades déjà pris aujourd'hui"
        if self.day_pnl >= config.DAILY_MAX_GAIN:
            return None, "objectif du jour atteint"
        if self.day_pnl <= -config.DAILY_MAX_LOSS:
            return None, "perte max du jour atteinte"
        risk = min(self.capital * config.RISK_PCT, config.DAILY_MAX_LOSS + self.day_pnl)
        if risk < config.MIN_RISK_EUR:
            return None, "risque restant trop faible"
        return risk, "ok"

    def take(self, df, sig: dict, risk_eur: float):
        """Taille réelle XTrend : lots par pas de 0,01 (0,10 $/point), arrondi vers le bas.

        Le spread est inclus : la perte au stop ne dépasse jamais le risque prévu.
        Retourne None si même 0,01 lot dépasse le risque autorisé.
        """
        risk_usd = risk_eur * self.eurusd
        usd_per_pt = risk_usd / (sig["sl_dist"] + config.SPREAD_POINTS)
        lots = int(usd_per_pt / config.USD_PER_POINT_PER_LOT / config.LOT_STEP) * config.LOT_STEP
        lots = round(lots, 2)
        if lots < config.MIN_LOT:
            return None
        usd_pt = lots * config.USD_PER_POINT_PER_LOT
        real_risk = usd_pt * (sig["sl_dist"] + config.SPREAD_POINTS) / self.eurusd
        res = run_trade(df, sig, self.ratio)
        t = {**sig, "ratio": self.ratio, "lots": lots, "risk_eur": round(real_risk, 2), **res}
        if res["open"]:
            t["pnl_eur"] = None
            self.busy_until = 10 ** 9
        else:
            pnl = usd_pt * (res["points"] - config.SPREAD_POINTS) / self.eurusd
            t["pnl_eur"] = round(pnl, 2)
            t["win"] = pnl > 0
            self.capital += pnl
            self.day_pnl += pnl
            self.busy_until = res["exit_bar"]
            if not t["win"]:
                t["loss_reasons"] = loss_analysis(sig, res)
        t["capital_after"] = round(self.capital, 2)
        self.day_trades += 1
        self.trades.append(t)
        return t
