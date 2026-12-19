# Journal des modifications — agent SPX500 (simulation)

Règle : un changement n'est gardé que s'il améliore aussi la période de validation
(séances jamais utilisées pour le régler). Voir `reports/VALIDATION.md`.

## 2026-12-19 — Révision hebdomadaire n°1

**Constat (07/12 → 18/12)** : 2 trades seulement en 10 séances (backtest) et 1 trade en
direct sur la semaine. Refus principaux : H1 en range (102), structure M15 « indécise »
alors que H1 est en tendance (106 bougies).

1. **Validation réglage / hors réglage** (`backtest.py`) : chaque entraînement compare
   la référence et la version actuelle sur les 10 dernières séances (réglage) et sur
   les séances plus anciennes des 60 jours Yahoo (validation). Rapport : `reports/VALIDATION.md`.
   - Raison : éviter de garder un réglage qui ne marche que sur la période observée.
2. **Structure M15 indécise acceptée en note B** (`config.ACCEPT_INDECISE_M15`) :
   si H1 en tendance nette (écart EMA20/EMA60 ≥ 0,5 ATR H1) et clôture M15 du bon côté
   de son EMA20. Jamais en note A. Catégorie mesurée à part : `M15-INDECISE`.
   - Raison : l'agent prend trop peu de trades pour apprendre (objectif ≥ 20 trades/catégorie).
   - Effet mesuré : _en attente du backtest GitHub Actions_
