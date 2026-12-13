"""Suivi en direct (lancé toutes les 5 min par GitHub Actions pendant la séance US).

- Simule les trades de la journée (capital fictif, 3 portefeuilles : 1:1, 1,5:1, 2:1).
- Envoie une alerte ntfy UNIQUEMENT si la catégorie du setup a prouvé ≥ 75 % de réussite.
- Écrit le bilan du jour pour la leçon de 17h.
"""
import json
import os
from datetime import datetime

import pandas as pd

import config
import data
import engine
import learn
import notify
import report
from strategy import prepare

JOURNAL = "state/journal.json"


def load(path, default):
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return default


def alert_text(sig, cat, pf, t) -> str:
    h = pd.Timestamp(sig["time"]).tz_convert(config.TZ_USER).strftime("%Hh%M")
    gain = t["risk_eur"] * cat["ratio"]
    return "\n".join([
        f"Décision : {sig['side']} (à valider par toi)",
        f"Confiance mesurée : {100 * cat['taux_reussite']:.0f} % sur {cat['trades']} trades simulés",
        f"Heure : {h} (Réunion)",
        f"Tendance H1 : {sig['h1_trend']}",
        f"Structure : {sig['struct']}",
        f"EMA20 / EMA60 : {sig['ema20']:.1f} / {sig['ema60']:.1f}",
        f"Zone d'entrée : {sig['entry']:.1f}",
        f"Stop-loss : {sig['sl']:.1f}",
        f"Take-profit : {t['tp']:.1f}",
        f"Taille : {t['lots']:.2f} lot",
        f"Risque estimé : {t['risk_eur']:.2f} € (capital simulé {pf.capital:.2f} €)",
        f"Gain potentiel : {gain:.2f} €",
        f"Ratio : {cat['ratio']}:1",
        f"Note du setup : {sig['grade']} (score {sig['score']})",
        f"Trades aujourd'hui : {pf.day_trades}",
        "Prix = future S&P 500 (ES) : vérifie le prix XTrend avant toute décision.",
    ])


def main():
    m5 = data.fetch_m5("30d")
    df = prepare(m5)
    today = df.index[-1].date()
    journal = load(JOURNAL, {"trades": [], "alerted": []})

    capitals = {}
    for r in config.RATIOS:
        past = [t["pnl_eur"] for t in journal["trades"]
                if t["ratio"] == r and t.get("pnl_eur") is not None and t["date"] < str(today)]
        capitals[str(r)] = config.CAPITAL_INITIAL + sum(past)

    pfs, signals, refus = engine.run(df, [today], capitals, data.eurusd())
    new_today = []
    for pf in pfs.values():
        for t in pf.trades:
            new_today.append({**t, "date": str(today)})
    journal["trades"] = [t for t in journal["trades"] if t["date"] != str(today)] + new_today

    bt = load("state/trades_backtest.json", [])
    stats = learn.compute(bt + journal["trades"])
    learn.save(stats)

    now = pd.Timestamp.now(tz=config.TZ_MARKET)
    for sig in signals:
        sid = f"{sig['time']}|{sig['side']}"
        if sid in journal["alerted"] or now - sig["time"] > pd.Timedelta("20min"):
            continue
        cat = learn.best_alert(stats, sig["bucket"])
        if not cat:
            continue
        pf = pfs[cat["ratio"]]
        t = next((x for x in pf.trades if x["bar"] == sig["bar"]), None)
        if t is None:  # refusé par les règles du jour (3 trades, limites…)
            continue
        if notify.send("ALERTE SPX500", alert_text(sig, cat, pf, t)):
            journal["alerted"].append(sid)

    os.makedirs("state/daily", exist_ok=True)
    md = report.build(f"Bilan simulé du {today:%d/%m/%Y}", pfs, stats, {}, refus,
                      f"{today:%d/%m/%Y}")
    with open(f"state/daily/{today}.md", "w", encoding="utf-8") as f:
        f.write(md)
    with open(JOURNAL, "w", encoding="utf-8") as f:
        json.dump(journal, f, ensure_ascii=False, indent=1, default=str)
    print(f"{datetime.now():%H:%M} — {len(signals)} setup(s) aujourd'hui")


if __name__ == "__main__":
    main()
