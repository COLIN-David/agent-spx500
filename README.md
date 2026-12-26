# Agent SPX500 — Intelec System IO

Agent d'analyse et de **simulation** sur le S&P 500. Il ne passe **aucun ordre réel**.

## Ce qu'il fait

- **Entraînement** (`backtest.py`) : simule les 2 dernières semaines avec 100 € fictifs,
  2 % de risque max par trade, 3 trades/jour max, limites ±2,50 €/jour.
  Il teste 3 ratios gain:risque en parallèle (1:1, 1,5:1, 2:1), analyse chaque perte
  et étudie les ouvertures de New York.
  → Rapport : `reports/DERNIER_ENTRAINEMENT.md`
- **Suivi en direct** (`live.py`) : toutes les 5 min pendant la séance US, il simule les
  trades du jour et envoie une **alerte ntfy uniquement** si la catégorie du setup a
  prouvé ≥ 75 % de réussite sur ≥ 20 trades simulés.
  → Bilan du jour : `state/daily/AAAA-MM-JJ.md`
- **Apprentissage** (`learn.py`) : taux de réussite par catégorie (sens + note A/B/C)
  et par ratio, causes de pertes les plus fréquentes. Les réglages sont proposés
  dans la leçon de 17h et modifiés **seulement après validation**.

- **2e famille testée à part** (`orb.py`) : Opening Range Breakout 9h30-9h45 NY,
  portefeuilles séparés, backtest uniquement tant qu'elle n'a pas prouvé un résultat
  positif hors réglage (`reports/VALIDATION.md`).

## Règles de setup (projet « Alerte Trading SP500 »)

- ACHAT : tendance H1 haussière, structure M15 HH/HL, pullback sur l'EMA20 M5,
  bougie de rejet haussière, stop sous le dernier creux.
- VENTE : symétrique.
- Refus : range, structure confuse, prix loin de l'EMA20, stop trop serré ou trop large,
  limites du jour atteintes.

## Réglages

Tout est dans `config.py` (capital, risque, horaires, filtres, seuils d'alerte).
`SPREAD_POINTS` est à ajuster selon le spread réel de XTrend Speed.

## Secrets GitHub (Settings → Secrets and variables → Actions)

- `NTFY_TOPIC` : nom secret du sujet ntfy
- `CONTROL_CODE` : code affiché en bas de chaque vraie alerte

## Limites connues

- Données Yahoo Finance de l'indice cash (^GSPC) : le CFD XTrend peut différer de quelques points.
- Les horaires GitHub Actions peuvent avoir quelques minutes de retard.
- Les performances passées ne garantissent pas les résultats futurs.
