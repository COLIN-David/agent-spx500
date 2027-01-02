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
import orb
import report
import zones
from strategy import prepare


# Variantes comparées : {nom: (réglages config modifiés, famille)}. « actuel » = config.py tel quel.
VARIANTES = {
    "référence (sans assouplissement M15)": ({"ACCEPT_INDECISE_M15": False}, "EMA"),
    "actuel": ({}, "EMA"),
    "test : H1 repli toléré (0,5 ATR)": ({"H1_RANGE_TOL_ATR": 0.5}, "EMA"),
    "ORB 9h30-9h45 (brut)": ({"ORB_H1_FILTER": False}, "ORB"),
    "ORB + filtre tendance H1": ({"ORB_H1_FILTER": True}, "ORB"),
}
FAMILLES = {"EMA": None, "ORB": orb.evaluate}


def run_family(df, days, fx, famille):
    ev = FAMILLES[famille]
    if ev is None:
        return engine.run(df, days, eurusd=fx)
    return engine.run(df, days, eurusd=fx, evaluator=ev)


def _metrics(pfs) -> dict:
    out = {}
    for r, pf in pfs.items():
        ts = [t for t in pf.trades if t.get("pnl_eur") is not None]
        n = len(ts)
        out[r] = {"n": n, "w": sum(t["win"] for t in ts),
                  "r": round(sum(t["r_multiple"] for t in ts), 2),
                  "eur": round(sum(t["pnl_eur"] for t in ts), 2)}
    return out


def validation(df, sessions, fx) -> str:
    """Compare les variantes sur la période de réglage ET sur une période jamais utilisée."""
    reglage = sessions[-config.BACKTEST_SESSIONS:]
    valid = sessions[config.VALIDATION_SKIP_FIRST:-config.BACKTEST_SESSIONS]
    periods = [("Réglage", reglage), ("Validation (hors réglage)", valid)]
    lines = ["# Validation des réglages", "",
             "Un changement n'est gardé que s'il améliore AUSSI la période de validation,",
             "jamais utilisée pour le régler. Simulation uniquement.", ""]
    for name, days in periods:
        if not days:
            lines += [f"## {name}", "", "Pas assez de séances.", ""]
            continue
        lines += [f"## {name} : {days[0]:%d/%m} → {days[-1]:%d/%m} ({len(days)} séances)", "",
                  "| Variante | Ratio | Trades | Réussite | Total R | R moyen | Résultat |",
                  "|---|---|---|---|---|---|---|"]
        for vname, (over, famille) in VARIANTES.items():
            saved = {k: getattr(config, k) for k in over}
            for k, v in over.items():
                setattr(config, k, v)
            try:
                pfs, _, _ = run_family(df, days, fx, famille)
            finally:
                for k, v in saved.items():
                    setattr(config, k, v)
            for r, m in _metrics(pfs).items():
                wr = f"{100 * m['w'] / m['n']:.0f} %" if m["n"] else "–"
                rm = f"{m['r'] / m['n']:+.2f}" if m["n"] else "–"
                lines.append(f"| {vname} | {r}:1 | {m['n']} | {wr} | {m['r']:+.2f} | {rm} | {m['eur']:+.2f} € |")
        lines.append("")
    return "\n".join(lines)


def orb_section(df, days, fx) -> tuple:
    """2e famille testée à part : Opening Range Breakout 9h30-9h45 NY."""
    pfs, _, refus = engine.run(df, days, eurusd=fx, evaluator=orb.evaluate)
    lines = ["", "## 2e famille testée à part : Opening Range Breakout 9h30-9h45 NY", "",
             "> Portefeuilles séparés, backtest uniquement : aucune alerte tant que",
             "> l'ORB n'a pas prouvé un résultat positif hors réglage (voir VALIDATION.md).", "",
             f"Réglages : stop = {config.ORB_SL}, dernière entrée {config.ORB_LAST_ENTRY} NY, "
             f"filtre H1 = {'oui' if config.ORB_H1_FILTER else 'non'}", "",
             report.portfolio_table(pfs), ""]
    for pf in pfs.values():
        lines += [report.trades_section(pf), ""]
    lines += ["Raisons de refus ORB :", ""]
    lines += [f"- {k} : {v}" for k, v in refus.most_common(8)]
    trades = [t for pf in pfs.values() for t in pf.trades]
    return "\n".join(lines), trades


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
    orb_md, orb_trades = orb_section(df, test_days, fx)
    md += "\n" + orb_md + "\n"
    with open("state/orb_backtest.json", "w", encoding="utf-8") as f:
        json.dump(orb_trades, f, ensure_ascii=False, indent=1, default=str)
    name = f"reports/entrainement_{datetime.now():%Y-%m-%d}.md"
    for path in (name, "reports/DERNIER_ENTRAINEMENT.md"):
        with open(path, "w", encoding="utf-8") as f:
            f.write(md)
    val = validation(df, sessions, fx)
    with open("reports/VALIDATION.md", "w", encoding="utf-8") as f:
        f.write(val)
    print(md[:3000])
    print(val)


if __name__ == "__main__":
    main()
