# Entraînement SPX500 — simulation 2 semaines

Période : 07/12/2026 → 18/12/2026 · Capital de départ : 100 € simulés · Risque : 2 % du capital restant par trade · 1 trade à la fois · Mode test : pas de limite journalière

> Simulation uniquement. Aucun ordre réel n'est passé.

## Résultat par ratio

| Ratio gain:risque | Trades | Gagnants | Réussite | Résultat | Capital final |
|---|---|---|---|---|---|
| 1.0:1 | 2 | 2 | 100 % | +3.02 € | 103.02 € |
| 1.5:1 | 2 | 2 | 100 % | +4.58 € | 104.59 € |
| 2.0:1 | 2 | 1 | 50 % | -1.09 € | 98.91 € |

## Taux de réussite par catégorie de setup

| Catégorie | Ratio | Trades | Réussite | Réussite prudente | R moyen | Alerte |
|---|---|---|---|---|---|---|
| HORS-ZONE | 1.0:1 | 2 | 100 % | 43 % | +1.00 | — |
| HORS-ZONE | 1.5:1 | 2 | 100 % | 43 % | +1.50 | — |
| HORS-ZONE | 2.0:1 | 2 | 50 % | 12 % | -0.11 | — |
| M15-INDECISE | 1.0:1 | 1 | 100 % | 27 % | +1.00 | — |
| M15-INDECISE | 1.5:1 | 1 | 100 % | 27 % | +1.50 | — |
| M15-INDECISE | 2.0:1 | 1 | 0 % | 0 % | -1.00 | — |
| TOUS | 1.0:1 | 2 | 100 % | 43 % | +1.00 | — |
| TOUS | 1.5:1 | 2 | 100 % | 43 % | +1.50 | — |
| TOUS | 2.0:1 | 2 | 50 % | 12 % | -0.11 | — |
| VENTE-A | 1.0:1 | 1 | 100 % | 27 % | +1.00 | — |
| VENTE-A | 1.5:1 | 1 | 100 % | 27 % | +1.50 | — |
| VENTE-A | 2.0:1 | 1 | 100 % | 27 % | +0.77 | — |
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

**16/12 19h30 — VENTE (note B, score 82.8)** : -1.97 €, sortie stop-loss après 80 min, meilleur moment +1.59 R
- Hors zone d'offre/demande M15
- Structure M15 indécise (acceptée car H1 en tendance nette)
- Le prix est allé à plus de +0,5 R avant de se retourner : objectif peut-être trop loin


## Étude des ouvertures de New York

Étude sur **50 séances** :

- Amplitude moyenne des 30 premières minutes : **44.1 pts** (46 % de l'amplitude de la journée, 107.5 pts)
- Le sens des 30 premières minutes donne le sens de la journée dans **62 %** des cas
- Gaps d'ouverture ≥ 0,1 % : 45, comblés dans la journée : **51.0 %**
- Première cassure du range des 30 min tenue jusqu'à la clôture : **54.0 %** (48 cas)

## Zones d'offre et de demande

- Zones détectées (M15) : **63**
- Zones de demande testées : 25, respectées (rebond ≥ 1 ATR) : **56 %**
- Zones d'offre testées : 31, respectées : **61 %**

## Pourquoi l'agent n'a pas pris position (bougies examinées)

- pas de pullback sur l'EMA20 : 116
- H1 en range : 102
- pas de clôture du bon côté de l'EMA20 : 31
- structure M15 HH/HL non alignée avec H1 baissière : 21
- structure M15 LH/LL non alignée avec H1 haussière : 12
- bougie de rejet trop faible : 11
- prix trop loin de l'EMA20 : 7
- structure M15 indécise et M15 du mauvais côté de l'EMA20 : 7
- [1.0] position déjà ouverte : 1
- [1.5] position déjà ouverte : 1

### Détail des trades — ratio 1.0:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 07/12 21h00 | VENTE | A | 0.01 | 7234.8 | 7247.8 | 7221.7 | take-profit | +1.00 | +1.16 |
| 16/12 19h30 | VENTE | B | 0.01 | 6981.2 | 7001.6 | 6960.9 | take-profit | +1.00 | +1.86 |

### Détail des trades — ratio 1.5:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 07/12 21h00 | VENTE | A | 0.01 | 7234.8 | 7247.8 | 7215.2 | take-profit | +1.50 | +1.77 |
| 16/12 19h30 | VENTE | B | 0.01 | 6981.2 | 7001.6 | 6950.7 | take-profit | +1.50 | +2.81 |

### Détail des trades — ratio 2.0:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 07/12 21h00 | VENTE | A | 0.01 | 7234.8 | 7247.8 | 7208.7 | clôture forcée (fin de séance) | +0.77 | +0.88 |
| 16/12 19h30 | VENTE | B | 0.01 | 6981.2 | 7001.6 | 6940.5 | stop-loss | -1.00 | -1.97 |
