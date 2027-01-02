"""Détection des setups selon les règles du projet (H1 → M15 → M5).

ACHAT : tendance H1 haussière + structure M15 HH/HL + pullback sur l'EMA20 M5
        + bougie de rejet haussière + stop sous le dernier creux (HL).
VENTE : symétrique.
"""
import pandas as pd

import config
from data import resample
from indicators import add_basics, h1_trend, structure
import zones as zn


def prepare(m5: pd.DataFrame) -> pd.DataFrame:
    """Assemble M5 + infos M15/H1 connues à la clôture de chaque bougie M5."""
    m5 = add_basics(m5)
    m15 = add_basics(resample(m5[["open", "high", "low", "close"]], "15min"))
    m15["struct"] = structure(m15)
    zlist = zn.detect(m15)
    m5 = zn.mark(m5, zlist)
    h1 = add_basics(resample(m5[["open", "high", "low", "close"]], "1h"))
    h1["trend"] = h1_trend(h1)
    h1["strength"] = (h1["ema20"] - h1["ema60"]) / h1["atr"]
    h1["slope"] = h1["ema20"] - h1["ema20"].shift(3)

    base = m5.reset_index(names="ts")
    base["end"] = base["ts"] + pd.Timedelta("5min")

    def side(df, dur, cols, prefix):
        t = df[cols].reset_index(names="ts_" + prefix)
        t["end"] = t["ts_" + prefix] + pd.Timedelta(dur)
        return t.rename(columns={c: f"{prefix}_{c}" for c in cols})

    out = pd.merge_asof(base.sort_values("end"),
                        side(m15, "15min", ["close", "ema20", "struct"], "m15")
                        .drop(columns="ts_m15").sort_values("end"),
                        on="end", direction="backward")
    out = pd.merge_asof(out,
                        side(h1, "1h", ["close", "ema20", "ema60", "atr", "trend", "strength", "slope"], "h1")
                        .drop(columns="ts_h1").sort_values("end"),
                        on="end", direction="backward")
    out = out.set_index("ts")
    out.attrs["zones"] = zlist
    return out


def _hhmm(ts) -> str:
    return ts.strftime("%H:%M")


def _h1_pullback_trend(r) -> str:
    """H1 « range » seulement parce que la clôture H1 repasse sous (sur) son EMA20
    pendant le repli, alors que EMA20/EMA60 restent alignées avec une pente nette.
    Accepté si : écart EMA20/EMA60 ≥ H1_RANGE_MIN_STRENGTH ATR H1, pente EMA20 dans
    le même sens, et clôture H1 à moins de H1_RANGE_TOL_ATR ATR H1 de son EMA20."""
    vals = [r.get(c) for c in ("h1_close", "h1_ema20", "h1_ema60", "h1_atr", "h1_slope")]
    if any(pd.isna(v) for v in vals) or vals[3] <= 0:
        return "range"
    close, e20, e60, a, slope = vals
    strength = (e20 - e60) / a
    if abs(strength) < config.H1_RANGE_MIN_STRENGTH:
        return "range"
    if strength > 0 and slope > 0 and close >= e20 - config.H1_RANGE_TOL_ATR * a:
        return "haussière"
    if strength < 0 and slope < 0 and close <= e20 + config.H1_RANGE_TOL_ATR * a:
        return "baissière"
    return "range"


def _h1_range_cause(r) -> str:
    """Diagnostic : pourquoi H1 est classé « range » (mesure seulement)."""
    vals = [r.get(c) for c in ("h1_close", "h1_ema20", "h1_ema60", "h1_atr", "h1_slope")]
    if any(pd.isna(v) for v in vals) or vals[3] <= 0:
        return "H1 en range"
    close, e20, e60, a, slope = vals
    strength = (e20 - e60) / a
    if abs(strength) < 0.3:
        return "H1 en range : EMA20/EMA60 H1 collées (< 0,3 ATR)"
    if (strength > 0) != (slope > 0):
        return "H1 en range : pente EMA20 H1 contraire à l'écart EMA20/EMA60"
    return "H1 en range : clôture H1 de l'autre côté de son EMA20"


def evaluate(df: pd.DataFrame, i: int):
    """Analyse la bougie M5 n° i (clôturée). Retourne (signal | None, raison)."""
    r = df.iloc[i]
    t = _hhmm(df.index[i] + pd.Timedelta("5min"))  # heure de clôture
    if not (config.NO_ENTRY_BEFORE <= t <= config.LAST_ENTRY):
        return None, "hors fenêtre"
    if i < 1 or pd.isna(r.get("h1_trend")):
        return None, "historique insuffisant"

    trend, struct = r["h1_trend"], r["m15_struct"]
    relaxed = False
    h1_relaxed = False
    if trend == "range" and config.H1_RANGE_TOL_ATR > 0:
        trend = _h1_pullback_trend(r)
        h1_relaxed = trend != "range"
    if trend == "haussière" and struct == "HH/HL":
        side = "ACHAT"
    elif trend == "baissière" and struct == "LH/LL":
        side = "VENTE"
    elif trend == "range":
        return None, _h1_range_cause(r)
    elif struct == "indécise" and config.ACCEPT_INDECISE_M15:
        h1s = abs(r["h1_strength"]) if pd.notna(r["h1_strength"]) else 0
        side = "ACHAT" if trend == "haussière" else "VENTE"
        right = (r["m15_close"] > r["m15_ema20"]) if side == "ACHAT" else (r["m15_close"] < r["m15_ema20"])
        if h1s < config.INDECISE_MIN_H1_STRENGTH:
            return None, "structure M15 indécise et tendance H1 pas assez nette"
        if not right:
            return None, "structure M15 indécise et M15 du mauvais côté de l'EMA20"
        relaxed = True
    else:
        return None, f"structure M15 {struct} non alignée avec H1 {trend}"

    p = df.iloc[i - 1]
    a = r["atr"]
    rng = max(r["high"] - r["low"], 1e-9)
    if side == "ACHAT":
        touched = r["low"] <= r["ema20"] + config.TOUCH_EMA_ATR * a
        held = r["close"] > r["ema20"] and r["close"] > r["open"]
        wick = (min(r["open"], r["close"]) - r["low"]) / rng
        engulf = p["close"] < p["open"] and r["close"] > p["open"] and r["open"] <= p["close"]
        dist = (r["close"] - r["ema20"]) / a
        lows = df["low"].iloc[max(0, i - config.SL_LOOKBACK_BARS + 1): i + 1]
        sl = lows.min() - config.SL_BUFFER_ATR * a
        m15_ok = r["m15_close"] > r["m15_ema20"]
    else:
        touched = r["high"] >= r["ema20"] - config.TOUCH_EMA_ATR * a
        held = r["close"] < r["ema20"] and r["close"] < r["open"]
        wick = (r["high"] - max(r["open"], r["close"])) / rng
        engulf = p["close"] > p["open"] and r["close"] < p["open"] and r["open"] >= p["close"]
        dist = (r["ema20"] - r["close"]) / a
        highs = df["high"].iloc[max(0, i - config.SL_LOOKBACK_BARS + 1): i + 1]
        sl = highs.max() + config.SL_BUFFER_ATR * a
        m15_ok = r["m15_close"] < r["m15_ema20"]

    in_zone = bool(r["en_zone_demande"] if side == "ACHAT" else r["en_zone_offre"])
    if not touched:
        return None, "pas de pullback sur l'EMA20"
    if not held:
        return None, "pas de clôture du bon côté de l'EMA20"
    if wick < config.MIN_WICK_RATIO and not engulf:
        return None, "bougie de rejet trop faible"
    if dist > config.MAX_DIST_EMA_ATR:
        return None, "prix trop loin de l'EMA20"

    entry = r["close"]
    sl_dist = abs(entry - sl)
    if sl_dist < config.SL_MIN_ATR * a:
        return None, "stop trop serré"
    if sl_dist > config.SL_MAX_ATR * a:
        return None, "stop trop large"

    strength = abs(r["h1_strength"]) if pd.notna(r["h1_strength"]) else 0
    score = (min(strength, 1.0) * 30 + 20
             + min(max(wick, 0.6 if engulf else 0), 1.0) * 20
             + max(0.0, 1 - dist / config.MAX_DIST_EMA_ATR) * 15
             + (15 if m15_ok else 0))
    grade = "A" if score >= 75 else "B" if score >= 55 else "C"
    if (relaxed or h1_relaxed) and grade == "A":
        grade = "B"  # structure M15 ou tendance H1 non confirmée : jamais en note A

    tags = []
    if t < "10:00":
        tags.append("Entrée dans les 30 premières minutes (volatilité d'ouverture)")
    if strength < 0.3:
        tags.append("Tendance H1 faible (EMA20 et EMA60 trop proches)")
    if sl_dist < 0.8 * a:
        tags.append("Stop serré par rapport à la volatilité (< 0,8 ATR)")
    if dist > 0.4:
        tags.append("Entrée un peu éloignée de l'EMA20")
    if wick < 0.5 and not engulf:
        tags.append("Bougie de rejet moyenne")
    if not in_zone:
        tags.append("Hors zone d'offre/demande M15")
    if not m15_ok:
        tags.append("M15 pas encore du bon côté de son EMA20")
    if relaxed:
        tags.append("Structure M15 indécise (acceptée car H1 en tendance nette)")
    if h1_relaxed:
        tags.append("H1 en repli sous/sur son EMA20 (accepté : EMA20/EMA60 H1 alignées)")

    return {
        "bar": i, "time": df.index[i] + pd.Timedelta("5min"), "side": side,
        "entry": float(entry), "sl": float(sl), "sl_dist": float(sl_dist),
        "atr": float(a), "score": round(float(score), 1), "grade": grade,
        "bucket": f"{side}-{grade}", "h1_trend": trend, "struct": struct,
        "ema20": float(r["ema20"]), "ema60": float(r["ema60"]),
        "h1_strength": round(float(strength), 2), "wick": round(float(wick), 2),
        "engulf": bool(engulf), "dist_ema_atr": round(float(dist), 2),
        "in_zone": in_zone, "struct_relax": relaxed, "h1_relax": h1_relaxed,
        "entry_tags": tags,
    }, "setup valide"
