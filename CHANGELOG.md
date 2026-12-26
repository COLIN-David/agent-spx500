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

## 2026-12-26 — Révision hebdomadaire n°2

**Constat (11/12 → 24/12)** : toujours très peu de trades. Backtest 10 séances : 2 trades
(1:1 +3,21 € ; 1,5:1 +4,90 € ; 2:1 +1,00 €). Direct semaine 21→24/12 : 1 trade
(23/12 ACHAT note A, take-profit : +1,40 € en 1:1, +2,16 € en 1,5:1, +2,92 € en 2:1).
Refus principaux : pas de pullback EMA20 (113), H1 en range (102).
L'assouplissement M15 du 19/12 tient toujours hors réglage (6 → 10 trades, +4,0 → +6,0 R en 1:1).

1. **Opening Range Breakout 9h30-9h45 NY** (`orb.py`, `config.ORB_*`) : 2e famille testée
   en parallèle, portefeuilles séparés, **backtest uniquement, aucune alerte**.
   Range = 3 premières bougies M5 ; entrée à la 1re clôture hors du range (9h50 → 11h00 NY) ;
   stop au milieu du range ; une tentative par jour. Deux variantes mesurées : brute et
   avec filtre tendance H1 (pas de cassure contre H1). Trades : `state/orb_backtest.json`.
   - Raison : multiplier les occasions de mesure sans toucher à la stratégie EMA.
   - Effet mesuré (Actions du 26/12, ES=F 5 min Yahoo) :
     - Réglage 11/12→24/12 : 2 trades clôturés, 2 pertes (−2,0 R) pour les deux variantes.
       5 cassures refusées : stop (milieu du range ≈ 15-20 pts) trop large pour 0,01 lot
       avec 2 % de 100 €.
     - Validation 20/10→10/12 (37 séances) : brut 17-19 trades, 53 % ; +1,0 R (1:1),
       +5,1 R (1,5:1), +7,8 R (2:1). Filtre H1 : 11-12 trades, 67-73 % ; +5,0 R (1:1),
       +8,1 R (1,5:1), +8,8 R (2:1).
   - **Décision : gardé en mesure seulement, pas d'alerte.** Négatif sur la période de
     réglage, positif hors réglage : pas assez de preuve. Le choix brut / filtre H1 ne sera
     pas fait sur la période de validation (sinon elle ne sert plus de contrôle) ; on
     attend plus de séances.

**Points relevés** :
- Avec 100 € et 0,01 lot minimum, le stop max est ≈ 22 pts : l'ORB y bute souvent.
- Séance courte du 24/12 (clôture 13h) : un trade simulé reste « ouvert » faute de
  clôture forcée avant la fin des données. À corriger (clôture forcée à la dernière
  bougie de la séance).

**Prochaines étapes prévues** : filtre annonces US (FOMC, CPI, NFP) avec un calendrier
vérifié ; mesures Smart Money (order blocks, FVG, BOS/CHoCH, liquidité) ; étude du
refus « H1 en range ».
