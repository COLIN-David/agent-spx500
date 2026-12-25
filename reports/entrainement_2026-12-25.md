# Entraînement SPX500 — simulation 2 semaines

Période : 11/12/2026 → 24/12/2026 · Capital de départ : 100 € simulés · Risque : 2 % du capital restant par trade · 1 trade à la fois · Mode test : pas de limite journalière

> Simulation uniquement. Aucun ordre réel n'est passé.

## Résultat par ratio

| Ratio gain:risque | Trades | Gagnants | Réussite | Résultat | Capital final |
|---|---|---|---|---|---|
| 1.0:1 | 2 | 2 | 100 % | +3.20 € | 103.20 € |
| 1.5:1 | 2 | 2 | 100 % | +4.89 € | 104.89 € |
| 2.0:1 | 2 | 1 | 50 % | +0.86 € | 100.86 € |

## Taux de réussite par catégorie de setup

| Catégorie | Ratio | Trades | Réussite | Réussite prudente | R moyen | Alerte |
|---|---|---|---|---|---|---|
| ACHAT-A | 1.0:1 | 1 | 100 % | 27 % | +1.00 | — |
| ACHAT-A | 1.5:1 | 1 | 100 % | 27 % | +1.50 | — |
| ACHAT-A | 2.0:1 | 1 | 100 % | 27 % | +2.00 | — |
| HORS-ZONE | 1.0:1 | 2 | 100 % | 43 % | +1.00 | — |
| HORS-ZONE | 1.5:1 | 2 | 100 % | 43 % | +1.50 | — |
| HORS-ZONE | 2.0:1 | 2 | 50 % | 12 % | +0.50 | — |
| M15-INDECISE | 1.0:1 | 1 | 100 % | 27 % | +1.00 | — |
| M15-INDECISE | 1.5:1 | 1 | 100 % | 27 % | +1.50 | — |
| M15-INDECISE | 2.0:1 | 1 | 0 % | 0 % | -1.00 | — |
| TOUS | 1.0:1 | 2 | 100 % | 43 % | +1.00 | — |
| TOUS | 1.5:1 | 2 | 100 % | 43 % | +1.50 | — |
| TOUS | 2.0:1 | 2 | 50 % | 12 % | +0.50 | — |
| VENTE-B | 1.0:1 | 1 | 100 % | 27 % | +1.00 | — |
| VENTE-B | 1.5:1 | 1 | 100 % | 27 % | +1.50 | — |
| VENTE-B | 2.0:1 | 1 | 0 % | 0 % | -1.00 | — |

## Causes de pertes les plus fréquentes

- Hors zone d'offre/demande M15 : 1 fois
- Structure M15 indécise (acceptée car H1 en tendance nette) : 1 fois
- Le prix est allé à plus de +0,5 R avant de se retourner : objectif peut-être trop loin : 1 fois

## Analyse de chaque perte

### Ratio 1.0:1

Aucune perte.

### Ratio 1.5:1

Aucune perte.

### Ratio 2.0:1

**16/12 19h30 — VENTE (note B, score 82.8)** : -1.96 €, sortie stop-loss après 80 min, meilleur moment +1.59 R
- Hors zone d'offre/demande M15
- Structure M15 indécise (acceptée car H1 en tendance nette)
- Le prix est allé à plus de +0,5 R avant de se retourner : objectif peut-être trop loin


## Étude des ouvertures de New York

Étude sur **50 séances** :

- Amplitude moyenne des 30 premières minutes : **45.4 pts** (48 % de l'amplitude de la journée, 108.0 pts)
- Le sens des 30 premières minutes donne le sens de la journée dans **62 %** des cas
- Gaps d'ouverture ≥ 0,1 % : 46, comblés dans la journée : **48.0 %**
- Première cassure du range des 30 min tenue jusqu'à la clôture : **52.0 %** (48 cas)

## Zones d'offre et de demande

- Zones détectées (M15) : **63**
- Zones de demande testées : 24, respectées (rebond ≥ 1 ATR) : **54 %**
- Zones d'offre testées : 30, respectées : **57 %**

## Pourquoi l'agent n'a pas pris position (bougies examinées)

- pas de pullback sur l'EMA20 : 113
- H1 en range : 102
- pas de clôture du bon côté de l'EMA20 : 38
- structure M15 LH/LL non alignée avec H1 haussière : 22
- bougie de rejet trop faible : 11
- structure M15 indécise et M15 du mauvais côté de l'EMA20 : 9
- prix trop loin de l'EMA20 : 6
- structure M15 HH/HL non alignée avec H1 baissière : 3
- [1.0] stop trop large pour 0,01 lot avec ce risque : 3
- [1.5] stop trop large pour 0,01 lot avec ce risque : 3

### Détail des trades — ratio 1.0:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 16/12 19h30 | VENTE | B | 0.01 | 6981.2 | 7001.6 | 6960.9 | take-profit | +1.00 | +1.85 |
| 23/12 20h20 | ACHAT | A | 0.02 | 7391.0 | 7383.2 | 7398.8 | take-profit | +1.00 | +1.35 |

### Détail des trades — ratio 1.5:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 16/12 19h30 | VENTE | B | 0.01 | 6981.2 | 7001.6 | 6950.7 | take-profit | +1.50 | +2.80 |
| 23/12 20h20 | ACHAT | A | 0.02 | 7391.0 | 7383.2 | 7402.8 | take-profit | +1.50 | +2.09 |

### Détail des trades — ratio 2.0:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 16/12 19h30 | VENTE | B | 0.01 | 6981.2 | 7001.6 | 6940.5 | stop-loss | -1.00 | -1.96 |
| 23/12 20h20 | ACHAT | A | 0.02 | 7391.0 | 7383.2 | 7406.7 | take-profit | +2.00 | +2.82 |
