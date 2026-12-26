# Entraînement SPX500 — simulation 2 semaines

Période : 11/12/2026 → 24/12/2026 · Capital de départ : 100 € simulés · Risque : 2 % du capital restant par trade · 1 trade à la fois · Mode test : pas de limite journalière

> Simulation uniquement. Aucun ordre réel n'est passé.

## Résultat par ratio

| Ratio gain:risque | Trades | Gagnants | Réussite | Résultat | Capital final |
|---|---|---|---|---|---|
| 1.0:1 | 2 | 2 | 100 % | +3.21 € | 103.21 € |
| 1.5:1 | 2 | 2 | 100 % | +4.90 € | 104.90 € |
| 2.0:1 | 2 | 1 | 50 % | +1.00 € | 101.00 € |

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

**16/12 19h30 — VENTE (note B, score 83.7)** : -1.92 €, sortie stop-loss après 80 min, meilleur moment +1.66 R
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

- Zones détectées (M15) : **65**
- Zones de demande testées : 24, respectées (rebond ≥ 1 ATR) : **54 %**
- Zones d'offre testées : 32, respectées : **59 %**

## Pourquoi l'agent n'a pas pris position (bougies examinées)

- pas de pullback sur l'EMA20 : 114
- H1 en range : 102
- pas de clôture du bon côté de l'EMA20 : 38
- structure M15 LH/LL non alignée avec H1 haussière : 22
- bougie de rejet trop faible : 12
- structure M15 indécise et M15 du mauvais côté de l'EMA20 : 9
- prix trop loin de l'EMA20 : 4
- structure M15 HH/HL non alignée avec H1 baissière : 3
- [1.0] stop trop large pour 0,01 lot avec ce risque : 3
- [1.5] stop trop large pour 0,01 lot avec ce risque : 3

### Détail des trades — ratio 1.0:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 16/12 19h30 | VENTE | B | 0.01 | 6981.8 | 7001.6 | 6961.9 | take-profit | +1.00 | +1.81 |
| 23/12 20h20 | ACHAT | A | 0.02 | 7391.2 | 7383.2 | 7399.3 | take-profit | +1.00 | +1.40 |

### Détail des trades — ratio 1.5:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 16/12 19h30 | VENTE | B | 0.01 | 6981.8 | 7001.6 | 6951.9 | take-profit | +1.50 | +2.74 |
| 23/12 20h20 | ACHAT | A | 0.02 | 7391.2 | 7383.2 | 7403.4 | take-profit | +1.50 | +2.16 |

### Détail des trades — ratio 2.0:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 16/12 19h30 | VENTE | B | 0.01 | 6981.8 | 7001.6 | 6942.0 | stop-loss | -1.00 | -1.92 |
| 23/12 20h20 | ACHAT | A | 0.02 | 7391.2 | 7383.2 | 7407.4 | take-profit | +2.00 | +2.92 |


## 2e famille testée à part : Opening Range Breakout 9h30-9h45 NY

> Portefeuilles séparés, backtest uniquement : aucune alerte tant que
> l'ORB n'a pas prouvé un résultat positif hors réglage (voir VALIDATION.md).

Réglages : stop = mid, dernière entrée 11:00 NY, filtre H1 = non

| Ratio gain:risque | Trades | Gagnants | Réussite | Résultat | Capital final |
|---|---|---|---|---|---|
| 1.0:1 | 2 | 0 | 0 % | -3.08 € | 96.92 € |
| 1.5:1 | 2 | 0 | 0 % | -3.08 € | 96.92 € |
| 2.0:1 | 2 | 0 | 0 % | -3.08 € | 96.92 € |

### Détail des trades — ratio 1.0:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 11/12 19h00 | VENTE | B | 0.01 | 7038.5 | 7058.5 | 7018.5 | stop-loss | -1.00 | -1.93 |
| 22/12 18h55 | VENTE | B | 0.01 | 7367.5 | 7379.1 | 7355.9 | stop-loss | -1.00 | -1.15 |
| 24/12 19h05 | ACHAT | B | 0.01 | 7487.2 | 7471.4 | 7503.1 | en cours | – | – |

### Détail des trades — ratio 1.5:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 11/12 19h00 | VENTE | B | 0.01 | 7038.5 | 7058.5 | 7008.5 | stop-loss | -1.00 | -1.93 |
| 22/12 18h55 | VENTE | B | 0.01 | 7367.5 | 7379.1 | 7350.1 | stop-loss | -1.00 | -1.15 |
| 24/12 19h05 | ACHAT | B | 0.01 | 7487.2 | 7471.4 | 7511.1 | en cours | – | – |

### Détail des trades — ratio 2.0:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 11/12 19h00 | VENTE | B | 0.01 | 7038.5 | 7058.5 | 6998.5 | stop-loss | -1.00 | -1.93 |
| 22/12 18h55 | VENTE | B | 0.01 | 7367.5 | 7379.1 | 7344.2 | stop-loss | -1.00 | -1.15 |
| 24/12 19h05 | ACHAT | B | 0.01 | 7487.2 | 7471.4 | 7519.0 | en cours | – | – |

Raisons de refus ORB :

- ORB : cassure du jour déjà passée : 118
- ORB : pas de cassure : 23
- [1.0] stop trop large pour 0,01 lot avec ce risque : 5
- [1.5] stop trop large pour 0,01 lot avec ce risque : 5
- [2.0] stop trop large pour 0,01 lot avec ce risque : 5
- ORB : stop trop large : 1
