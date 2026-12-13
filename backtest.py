"""Entraînement : simule les 2 dernières semaines et produit le rapport.

Usage : python backtest.py            (données Yahoo Finance)
        python backtest.py data.csv   (données locales, pour les tests)
"""
import json
import os
import sys
from datetime import datetime

import config
import data
import engine
import learn
import openings
import report
import zones
from strategy import prepare


def main():
    m5 = data.load_csv(sys.argv[1]) if len(sys.argv) > 1 else data.fetch_m5("60d")
    df = prepare(m5)
    sessions = sorted({d for d in df.between_time("09:30", "15:55").index.date})
    test_days = sessions[-config.BACKTEST_SESSIONS:]
    fx = data.eurusd() if len(sys.argv) == 1 else config.EURUSD_FALLBACK
    pfs, signals, refus = engine.run(df, test_days, eurusd=fx)

    all_trades = [t for pf in pfs.values() for t in pf.trades]
    stats = learn.compute(all_trades)
    ouv = openings.study(m5)
    zst = zones.study(df, df.attrs["zones"])
    period = f"{test_days[0]:%d/%m/%Y} → {test_days[-1]:%d/%m/%Y}"

    os.makedirs("state", exist_ok=True)
    os.makedirs("reports", exist_ok=True)
    learn.save(stats)
    with open("state/trades_backtest.json", "w", encoding="utf-8") as f:
        json.dump(all_trades, f, ensure_ascii=False, indent=1, default=str)
    with open("state/openings.json", "w", encoding="utf-8") as f:
        json.dump({"ouvertures": ouv, "zones": zst}, f, ensure_ascii=False, indent=1, default=str)

    md = report.build("Entraînement SPX500 — simulation 2 semaines", pfs, stats, ouv, refus, period, zst)
    name = f"reports/entrainement_{datetime.now():%Y-%m-%d}.md"
    for path in (name, "reports/DERNIER_ENTRAINEMENT.md"):
        with open(path, "w", encoding="utf-8") as f:
            f.write(md)
    print(md[:3000])


if __name__ == "__main__":
    main()
