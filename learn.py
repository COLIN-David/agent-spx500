"""Apprentissage statistique : quels setups méritent une alerte ?

Pas de « boîte noire » : chaque catégorie de setup (sens + note A/B/C) et
chaque ratio sont mesurés sur les trades simulés. Une catégorie ne déclenche
une alerte que si elle a prouvé ≥ 75 % de réussite sur ≥ 20 trades.
Les ajustements de paramètres sont proposés dans la leçon du jour et
appliqués seulement après validation de David.
"""
import json
import math
from collections import Counter, defaultdict

import config


def wilson_low(wins: int, n: int, z: float = 1.64) -> float:
    """Taux de réussite « prudent » (borne basse à 90 %) : pénalise les petits échantillons."""
    if n == 0:
        return 0.0
    p = wins / n
    den = 1 + z * z / n
    centre = p + z * z / (2 * n)
    marge = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (centre - marge) / den


def compute(trades: list) -> dict:
    closed = [t for t in trades if t.get("pnl_eur") is not None]
    by = defaultdict(list)
    for t in closed:
        by[(t["bucket"], t["ratio"])].append(t)
        by[("TOUS", t["ratio"])].append(t)
        by[("SUR-ZONE" if t.get("in_zone") else "HORS-ZONE", t["ratio"])].append(t)
        if t.get("struct_relax"):
            by[("M15-INDECISE", t["ratio"])].append(t)
        if t.get("h1_relax"):
            by[("H1-REPLI", t["ratio"])].append(t)
    cats = {}
    for (bucket, ratio), ts in sorted(by.items(), key=lambda x: (x[0][0], x[0][1])):
        n = len(ts)
        w = sum(1 for t in ts if t["win"])
        wr = w / n
        cats[f"{bucket}|{ratio}"] = {
            "bucket": bucket, "ratio": ratio, "trades": n, "gagnants": w,
            "taux_reussite": round(wr, 3), "taux_prudent": round(wilson_low(w, n), 3),
            "r_moyen": round(sum(t["r_multiple"] for t in ts) / n, 2),
            "pnl_eur": round(sum(t["pnl_eur"] for t in ts), 2),
            "alerte_autorisee": bucket not in ("TOUS", "SUR-ZONE", "HORS-ZONE", "M15-INDECISE", "H1-REPLI") and n >= config.ALERT_MIN_SAMPLES
            and wr >= config.ALERT_MIN_WINRATE,
        }
    reasons = Counter(r for t in closed if not t["win"] for r in t.get("loss_reasons", []))
    return {"categories": cats, "causes_de_pertes": reasons.most_common()}


def best_alert(stats: dict, bucket: str):
    """Meilleur ratio autorisé pour cette catégorie (ou None → pas d'alerte)."""
    ok = [c for c in stats.get("categories", {}).values()
          if c["bucket"] == bucket and c["alerte_autorisee"]]
    if not ok:
        return None
    return max(ok, key=lambda c: (c["r_moyen"], c["taux_prudent"]))


def save(stats: dict, path: str = "state/stats.json"):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=1, default=str)
