"""2e famille de setups : Opening Range Breakout (ORB) 9h30-9h45 New York.

Testée EN PARALLÈLE de la stratégie EMA (portefeuilles séparés), en backtest
seulement tant qu'elle n'a pas prouvé un résultat positif hors réglage.

Règles :
- Range d'ouverture = plus haut / plus bas des 3 bougies M5 de 9h30 à 9h45.
- ACHAT : 1re clôture M5 au-dessus du plus haut du range (entre 9h50 et ORB_LAST_ENTRY).
- VENTE : 1re clôture M5 sous le plus bas du range.
- Une seule tentative par jour (la 1re cassure clôturée).
- Stop-loss : milieu du range (ou extrémité opposée si ORB_SL = "opposite").
- Refus si le range est trop étroit ou trop large, ou si le stop est trop large.
- Option ORB_H1_FILTER : refus si la cassure va contre la tendance H1.
"""
import pandas as pd

import config


def _session(df: pd.DataFrame, i: int):
    """Indices de la séance du jour de la bougie i (de 9h30 à la bougie i)."""
    day = df.index[i].date()
    j = i
    while j > 0 and df.index[j - 1].date() == day:
        j -= 1
    idx = [k for k in range(j, i + 1) if df.index[k].strftime("%H:%M") >= config.SESSION_OPEN]
    return idx


def evaluate(df: pd.DataFrame, i: int):
    """Analyse la bougie M5 n° i (clôturée). Retourne (signal | None, raison)."""
    r = df.iloc[i]
    t = (df.index[i] + pd.Timedelta("5min")).strftime("%H:%M")
    if not (config.ORB_END < t <= config.ORB_LAST_ENTRY):
        return None, "hors fenêtre"
    sess = _session(df, i)
    rng_idx = [k for k in sess if (df.index[k] + pd.Timedelta("5min")).strftime("%H:%M") <= config.ORB_END]
    if len(rng_idx) < 3:
        return None, "ORB : range d'ouverture incomplet"
    hi = float(df["high"].iloc[rng_idx].max())
    lo = float(df["low"].iloc[rng_idx].min())
    width = hi - lo
    a = float(r["atr"])
    if width < config.ORB_MIN_WIDTH_ATR * a:
        return None, "ORB : range d'ouverture trop étroit"
    if width > config.ORB_MAX_WIDTH_ATR * a:
        return None, "ORB : range d'ouverture trop large"

    # Une seule tentative : la bougie i doit être la 1re clôture hors du range.
    for k in sess:
        if k in rng_idx or k >= i:
            continue
        c = df["close"].iloc[k]
        if c > hi or c < lo:
            return None, "ORB : cassure du jour déjà passée"
    c = float(r["close"])
    if c > hi:
        side = "ACHAT"
    elif c < lo:
        side = "VENTE"
    else:
        return None, "ORB : pas de cassure"

    trend = r.get("h1_trend")
    contra = (side == "ACHAT" and trend == "baissière") or (side == "VENTE" and trend == "haussière")
    if config.ORB_H1_FILTER and contra:
        return None, "ORB : cassure contre la tendance H1"

    mid = (hi + lo) / 2
    if config.ORB_SL == "opposite":
        sl = lo if side == "ACHAT" else hi
    else:
        sl = mid
    sl_dist = abs(c - sl)
    if sl_dist < config.SL_MIN_ATR * a:
        return None, "ORB : stop trop serré"
    if sl_dist > config.ORB_SL_MAX_ATR * a:
        return None, "ORB : stop trop large"

    tags = []
    if contra:
        tags.append("Cassure contre la tendance H1")
    if trend == "range":
        tags.append("H1 en range")
    if width > 2.5 * a:
        tags.append("Range d'ouverture large (> 2,5 ATR)")
    ext = (c - hi) if side == "ACHAT" else (lo - c)
    if ext > 0.5 * a:
        tags.append("Clôture de cassure déjà loin du range (> 0,5 ATR)")

    return {
        "bar": i, "time": df.index[i] + pd.Timedelta("5min"), "side": side,
        "entry": c, "sl": float(sl), "sl_dist": float(sl_dist), "atr": a,
        "score": 0.0, "grade": "B", "bucket": f"ORB-{side}", "family": "ORB",
        "h1_trend": trend, "struct": "–", "ema20": float(r["ema20"]), "ema60": float(r["ema60"]),
        "h1_strength": 0.0, "wick": 0.0, "engulf": False, "dist_ema_atr": 0.0,
        "orb_high": hi, "orb_low": lo, "orb_width_atr": round(width / a, 2),
        "in_zone": False, "struct_relax": False, "entry_tags": tags,
    }, "setup valide"
