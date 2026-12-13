"""Étude des ouvertures de New York : gaps, range des 30 premières minutes, cassures."""
import pandas as pd


def study(m5: pd.DataFrame) -> dict:
    rows = []
    days = sorted(set(m5.index.date))
    prev_close = None
    for d in days:
        s = m5[m5.index.date == d]
        s = s.between_time("09:30", "15:55")
        if len(s) < 30:
            prev_close = float(s["close"].iloc[-1]) if len(s) else prev_close
            continue
        o = float(s["open"].iloc[0])
        orb = s.between_time("09:30", "09:55")           # 6 bougies = 30 min
        orh, orl = float(orb["high"].max()), float(orb["low"].min())
        or_dir = "hausse" if orb["close"].iloc[-1] > o else "baisse"
        rest = s.between_time("10:00", "15:55")
        c = float(s["close"].iloc[-1])
        day_dir = "hausse" if c > o else "baisse"
        first_break, follow = None, None
        for _, b in rest.iterrows():
            if b["high"] > orh:
                first_break = "haut"
                break
            if b["low"] < orl:
                first_break = "bas"
                break
        if first_break:
            follow = (c > orh) if first_break == "haut" else (c < orl)
        gap = (o - prev_close) / prev_close * 100 if prev_close else None
        gap_filled = None
        if gap is not None and abs(gap) >= 0.1:
            gap_filled = (s["low"].min() <= prev_close) if gap > 0 else (s["high"].max() >= prev_close)
        rows.append({"date": str(d), "gap_pct": None if gap is None else round(gap, 2),
                     "gap_comblé": gap_filled, "range_30min_pts": round(orh - orl, 1),
                     "range_jour_pts": round(float(s["high"].max() - s["low"].min()), 1),
                     "sens_30min": or_dir, "sens_jour": day_dir,
                     "1re_cassure": first_break, "cassure_tenue": follow})
        prev_close = c

    df = pd.DataFrame(rows)
    if df.empty:
        return {"jours": 0, "detail": []}
    gaps = df.dropna(subset=["gap_comblé"])
    brk = df.dropna(subset=["cassure_tenue"])
    pct = lambda x: round(100 * float(x), 0)
    return {
        "jours": len(df),
        "range_30min_moyen_pts": round(df["range_30min_pts"].mean(), 1),
        "range_jour_moyen_pts": round(df["range_jour_pts"].mean(), 1),
        "part_range_30min_pct": pct((df["range_30min_pts"] / df["range_jour_pts"]).mean()),
        "sens_30min_egal_sens_jour_pct": pct((df["sens_30min"] == df["sens_jour"]).mean()),
        "gaps_significatifs": len(gaps),
        "gaps_combles_pct": pct(gaps["gap_comblé"].mean()) if len(gaps) else None,
        "cassures": len(brk),
        "cassure_tenue_pct": pct(brk["cassure_tenue"].astype(bool).mean()) if len(brk) else None,
        "detail": df.tail(15).to_dict("records"),
    }
