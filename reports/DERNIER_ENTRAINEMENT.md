# Entraînement SPX500 — simulation 2 semaines

Période : 07/12/2026 → 18/12/2026 · Capital de départ : 100 € simulés · Risque : 2 % du capital restant par trade · 1 trade à la fois · Mode test : pas de limite journalière

> Simulation uniquement. Aucun ordre réel n'est passé.

## Résultat par ratio

| Ratio gain:risque | Trades | Gagnants | Réussite | Résultat | Capital final |
|---|---|---|---|---|---|
| 1.0:1 | 2 | 2 | 100 % | +2.70 € | 102.70 € |
| 1.5:1 | 2 | 1 | 50 % | +0.12 € | 100.12 € |
| 2.0:1 | 2 | 1 | 50 % | -0.77 € | 99.23 € |

## Taux de réussite par catégorie de setup

| Catégorie | Ratio | Trades | Réussite | Réussite prudente | R moyen | Alerte |
|---|---|---|---|---|---|---|
| HORS-ZONE | 1.0:1 | 2 | 100 % | 43 % | +1.00 | — |
| HORS-ZONE | 1.5:1 | 2 | 50 % | 12 % | +0.25 | — |
| HORS-ZONE | 2.0:1 | 2 | 50 % | 12 % | -0.11 | — |
| TOUS | 1.0:1 | 2 | 100 % | 43 % | +1.00 | — |
| TOUS | 1.5:1 | 2 | 50 % | 12 % | +0.25 | — |
| TOUS | 2.0:1 | 2 | 50 % | 12 % | -0.11 | — |
| VENTE-A | 1.0:1 | 2 | 100 % | 43 % | +1.00 | — |
| VENTE-A | 1.5:1 | 2 | 50 % | 12 % | +0.25 | — |
| VENTE-A | 2.0:1 | 2 | 50 % | 12 % | -0.11 | — |

## Causes de pertes les plus fréquentes

- Entrée un peu éloignée de l'EMA20 : 2 fois
- Bougie de rejet moyenne : 2 fois
- Hors zone d'offre/demande M15 : 2 fois
- Le prix est allé à plus de +0,5 R avant de se retourner : objectif peut-être trop loin : 2 fois

## Analyse de chaque perte

### Ratio 1.0:1

Aucune perte.

### Ratio 1.5:1

**16/12 20h00 — VENTE (note A, score 75.1)** : -1.65 €, sortie stop-loss après 45 min, meilleur moment +1.38 R
- Entrée un peu éloignée de l'EMA20
- Bougie de rejet moyenne
- Hors zone d'offre/demande M15
- Le prix est allé à plus de +0,5 R avant de se retourner : objectif peut-être trop loin


### Ratio 2.0:1

**16/12 20h00 — VENTE (note A, score 75.1)** : -1.65 €, sortie stop-loss après 45 min, meilleur moment +1.38 R
- Entrée un peu éloignée de l'EMA20
- Bougie de rejet moyenne
- Hors zone d'offre/demande M15
- Le prix est allé à plus de +0,5 R avant de se retourner : objectif peut-être trop loin


## Étude des ouvertures de New York

Étude sur **50 séances** :

- Amplitude moyenne des 30 premières minutes : **44.1 pts** (46 % de l'amplitude de la journée, 107.5 pts)
- Le sens des 30 premières minutes donne le sens de la journée dans **62 %** des cas
- Gaps d'ouverture ≥ 0,1 % : 45, comblés dans la journée : **51.0 %**
- Première cassure du range des 30 min tenue jusqu'à la clôture : **54.0 %** (48 cas)

## Zones d'offre et de demande

- Zones détectées (M15) : **65**
- Zones de demande testées : 25, respectées (rebond ≥ 1 ATR) : **56 %**
- Zones d'offre testées : 33, respectées : **64 %**

## Pourquoi l'agent n'a pas pris position (bougies examinées)

- H1 en range : 102
- structure M15 indécise non alignée avec H1 baissière : 56
- structure M15 indécise non alignée avec H1 haussière : 50
- pas de pullback sur l'EMA20 : 36
- structure M15 HH/HL non alignée avec H1 baissière : 21
- pas de clôture du bon côté de l'EMA20 : 18
- structure M15 LH/LL non alignée avec H1 haussière : 12
- bougie de rejet trop faible : 8
- prix trop loin de l'EMA20 : 5

### Détail des trades — ratio 1.0:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 07/12 21h00 | VENTE | A | 0.01 | 7234.8 | 7247.8 | 7221.7 | take-profit | +1.00 | +1.16 |
| 16/12 20h00 | VENTE | A | 0.01 | 6972.2 | 6989.3 | 6955.2 | take-profit | +1.00 | +1.54 |

### Détail des trades — ratio 1.5:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 07/12 21h00 | VENTE | A | 0.01 | 7234.8 | 7247.8 | 7215.2 | take-profit | +1.50 | +1.77 |
| 16/12 20h00 | VENTE | A | 0.01 | 6972.2 | 6989.3 | 6946.7 | stop-loss | -1.00 | -1.65 |

### Détail des trades — ratio 2.0:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 07/12 21h00 | VENTE | A | 0.01 | 7234.8 | 7247.8 | 7208.7 | clôture forcée (fin de séance) | +0.77 | +0.88 |
| 16/12 20h00 | VENTE | A | 0.01 | 6972.2 | 6989.3 | 6938.2 | stop-loss | -1.00 | -1.65 |
