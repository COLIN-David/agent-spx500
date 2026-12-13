"""Zones d'offre et de demande (M15).

Zone de DEMANDE : petite bougie de « base » suivie d'une impulsion haussière forte
(≥ 1,5 ATR en 3 bougies). Les acheteurs y ont laissé des ordres.
Zone d'OFFRE : symétrique, base suivie d'une chute forte.

Une zone est connue seulement après l'impulsion (pas de lecture du futur).
Elle reste active jusqu'à sa cassure (clôture au-delà) ou 3 séances.
"""
import pandas as pd

IMPULSE_ATR = 1.5
BASE_MAX_ATR = 0.6
MAX_AGE = pd.Timedelta("3D")


def detect(m15: pd.DataFrame) -> list:
    z = []
    h, l, c, a = m15["high"].values, m15["low"].values, m15["close"].values, m15["atr"].values
    idx = m15.index
    for i in range(1, len(m15) - 3):
        if (h[i] - l[i]) > BASE_MAX_ATR * a[i]:
            continue
        up = c[i + 1:i + 4].max() - h[i]
        down = l[i] - c[i + 1:i + 4].min()
        known = idx[i + 3] + pd.Timedelta("15min")
        if up >= IMPULSE_ATR * a[i]:
            z.append({"type": "demande", "bas": l[i], "haut": h[i], "connue": known, "atr": a[i]})
        elif down >= IMPULSE_ATR * a[i]:
            z.append({"type": "offre", "bas": l[i], "haut": h[i], "connue": known, "atr": a[i]})
    return z


def mark(m5: pd.DataFrame, zones: list) -> pd.DataFrame:
    """Ajoute aux bougies M5 : en_zone_demande / en_zone_offre (zone active touchée)."""
    m5 = m5.copy()
    dem = pd.Series(False, index=m5.index)
    off = pd.Series(False, index=m5.index)
    ends = m5.index + pd.Timedelta("5min")
    for zn in zones:
        win = (ends > zn["connue"]) & (ends <= zn["connue"] + MAX_AGE)
        seg = m5[win]
        if seg.empty:
            continue
        if zn["type"] == "demande":
            broken = (seg["close"] < zn["bas"]).cummax()
            touch = (seg["low"] <= zn["haut"]) & ~broken
            dem[seg.index[touch.values]] = True
        else:
            broken = (seg["close"] > zn["haut"]).cummax()
            touch = (seg["high"] >= zn["bas"]) & ~broken
            off[seg.index[touch.values]] = True
    m5["en_zone_demande"] = dem.values
    m5["en_zone_offre"] = off.values
    return m5


def study(m5: pd.DataFrame, zones: list) -> dict:
    """Quelle part des zones a été respectée (rebond ≥ 1 ATR) au premier retour ?"""
    res = {"demande": [0, 0], "offre": [0, 0]}
    ends = m5.index + pd.Timedelta("5min")
    for zn in zones:
        seg = m5[(ends > zn["connue"]) & (ends <= zn["connue"] + MAX_AGE)]
        if zn["type"] == "demande":
            hit = seg.index[seg["low"] <= zn["haut"]]
        else:
            hit = seg.index[seg["high"] >= zn["bas"]]
        if len(hit) == 0:
            continue
        after = seg.loc[hit[0]:]
        ok = None
        for _, b in after.iterrows():
            if zn["type"] == "demande":
                if b["close"] < zn["bas"]:
                    ok = False; break
                if b["high"] >= zn["haut"] + zn["atr"]:
                    ok = True; break
            else:
                if b["close"] > zn["haut"]:
                    ok = False; break
                if b["low"] <= zn["bas"] - zn["atr"]:
                    ok = True; break
        if ok is not None:
            res[zn["type"]][0] += 1
            res[zn["type"]][1] += int(ok)
    out = {"zones_detectees": len(zones)}
    for k, (n, w) in res.items():
        out[k] = {"testees": n, "respectees_pct": round(100 * w / n) if n else None}
    return out
