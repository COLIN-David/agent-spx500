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
   - Effet mesuré (backtest Actions du 19/12, ES=F 5 min Yahoo) :
     - Réglage 07/12→18/12 : 2 trades dans les deux cas ; 1:1 +2,00 R = ; 1,5:1 +0,50 → +3,00 R ; 2:1 −0,23 R =.
     - Validation 14/10→04/12 (37 séances) : 6 → 10 trades ; 1:1 +2,00 → +4,00 R ;
       1,5:1 +1,50 → +3,96 R ; 2:1 0,00 → +3,46 R.
   - **Décision : gardé.** Amélioration sur les deux périodes. Échantillon encore faible
     (10 trades en 7 semaines) : à surveiller.

**Prochaines étapes prévues** : Opening Range Breakout 9h30-9h45 NY en 2e famille testée
en parallèle ; filtre annonces US (FOMC, CPI, NFP) ; mesures Smart Money (order blocks,
FVG, BOS/CHoCH, liquidité). Le filtre « H1 en range » (1er motif de refus) sera étudié aussi.
