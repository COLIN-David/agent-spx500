"""Rapports Markdown lisibles sur téléphone (GitHub les affiche directement)."""
import pandas as pd

import config


def _h(ts) -> str:
    """Heure de New York → heure Réunion."""
    return pd.Timestamp(ts).tz_convert(config.TZ_USER).strftime("%d/%m %Hh%M")


def portfolio_table(pfs) -> str:
    lines = ["| Ratio gain:risque | Trades | Gagnants | Réussite | Résultat | Capital final |",
             "|---|---|---|---|---|---|"]
    for r, pf in pfs.items():
        closed = [t for t in pf.trades if t.get("pnl_eur") is not None]
        n = len(closed)
        w = sum(t["win"] for t in closed)
        pnl = sum(t["pnl_eur"] for t in closed)
        wr = f"{100 * w / n:.0f} %" if n else "–"
        lines.append(f"| {r}:1 | {n} | {w} | {wr} | {pnl:+.2f} € | {pf.capital:.2f} € |")
    return "\n".join(lines)


def trades_section(pf) -> str:
    out = [f"### Détail des trades — ratio {pf.ratio}:1", "",
           "| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for t in pf.trades:
        if t.get("pnl_eur") is None:
            out.append(f"| {_h(t['time'])} | {t['side']} | {t['grade']} | {t['lots']:.2f} | {t['entry']:.1f} | "
                       f"{t['sl']:.1f} | {t['tp']:.1f} | en cours | – | – |")
            continue
        out.append(f"| {_h(t['time'])} | {t['side']} | {t['grade']} | {t['lots']:.2f} | {t['entry']:.1f} | "
                   f"{t['sl']:.1f} | {t['tp']:.1f} | {t['exit_reason']} | "
                   f"{t['r_multiple']:+.2f} | {t['pnl_eur']:+.2f} |")
    return "\n".join(out)


def losses_section(pf) -> str:
    losses = [t for t in pf.trades if t.get("pnl_eur") is not None and not t["win"]]
    if not losses:
        return "Aucune perte."
    out = []
    for t in losses:
        out.append(f"**{_h(t['time'])} — {t['side']} (note {t['grade']}, score {t['score']})** "
                   f": {t['pnl_eur']:+.2f} €, sortie {t['exit_reason']} après "
                   f"{t['bars_held'] * 5} min, meilleur moment +{t['mfe_r']} R")
        out += [f"- {r}" for r in t["loss_reasons"]]
        out.append("")
    return "\n".join(out)


def categories_section(stats) -> str:
    out = ["| Catégorie | Ratio | Trades | Réussite | Réussite prudente | R moyen | Alerte |",
           "|---|---|---|---|---|---|---|"]
    for c in stats["categories"].values():
        out.append(f"| {c['bucket']} | {c['ratio']}:1 | {c['trades']} | "
                   f"{100 * c['taux_reussite']:.0f} % | {100 * c['taux_prudent']:.0f} % | "
                   f"{c['r_moyen']:+.2f} | {'✅' if c['alerte_autorisee'] else '—'} |")
    return "\n".join(out)


def openings_section(o) -> str:
    if not o.get("jours"):
        return "Pas assez de données."
    return "\n".join([
        f"Étude sur **{o['jours']} séances** :",
        "",
        f"- Amplitude moyenne des 30 premières minutes : **{o['range_30min_moyen_pts']} pts** "
        f"({o['part_range_30min_pct']:.0f} % de l'amplitude de la journée, {o['range_jour_moyen_pts']} pts)",
        f"- Le sens des 30 premières minutes donne le sens de la journée dans "
        f"**{o['sens_30min_egal_sens_jour_pct']:.0f} %** des cas",
        f"- Gaps d'ouverture ≥ 0,1 % : {o['gaps_significatifs']}, comblés dans la journée : "
        f"**{o['gaps_combles_pct']} %**",
        f"- Première cassure du range des 30 min tenue jusqu'à la clôture : "
        f"**{o['cassure_tenue_pct']} %** ({o['cassures']} cas)",
    ])


def zones_section(z) -> str:
    if not z:
        return "Pas de données."
    d, o = z["demande"], z["offre"]
    return "\n".join([
        f"- Zones détectées (M15) : **{z['zones_detectees']}**",
        f"- Zones de demande testées : {d['testees']}, respectées (rebond ≥ 1 ATR) : **{d['respectees_pct']} %**",
        f"- Zones d'offre testées : {o['testees']}, respectées : **{o['respectees_pct']} %**",
    ])


def build(title, pfs, stats, openings, refus, period, zones=None) -> str:
    causes = "\n".join(f"- {c} : {n} fois" for c, n in stats["causes_de_pertes"][:8]) or "- aucune"
    top_refus = "\n".join(f"- {c} : {n}" for c, n in refus.most_common(10)) or "- aucun"
    parts = [
        f"# {title}", "",
        f"Période : {period} · Capital de départ : {config.CAPITAL_INITIAL:.0f} € simulés · "
        f"Risque : {config.RISK_PCT * 100:.0f} % du capital restant par trade · 1 trade à la fois · "
        + ("Mode test : pas de limite journalière" if config.TEST_MODE else
           f"Max {config.MAX_TRADES_PER_DAY} trades/jour · Limites jour ±{config.DAILY_MAX_GAIN:.2f} €"), "",
        "> Simulation uniquement. Aucun ordre réel n'est passé.", "",
        "## Résultat par ratio", "", portfolio_table(pfs), "",
        "## Taux de réussite par catégorie de setup", "", categories_section(stats), "",
        "## Causes de pertes les plus fréquentes", "", causes, "",
        "## Analyse de chaque perte", "",
    ]
    for pf in pfs.values():
        parts += [f"### Ratio {pf.ratio}:1", "", losses_section(pf), ""]
    parts += ["## Étude des ouvertures de New York", "", openings_section(openings), "",
              "## Zones d'offre et de demande", "", zones_section(zones), "",
              "## Pourquoi l'agent n'a pas pris position (bougies examinées)", "", top_refus, ""]
    for pf in pfs.values():
        parts += [trades_section(pf), ""]
    return "\n".join(parts)
