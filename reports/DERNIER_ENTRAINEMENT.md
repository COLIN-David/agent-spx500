# Entraînement SPX500 — simulation 2 semaines

Période : 17/12/2026 → 31/12/2026 · Capital de départ : 100 € simulés · Risque : 2 % du capital restant par trade · 1 trade à la fois · Mode test : pas de limite journalière

> Simulation uniquement. Aucun ordre réel n'est passé.

## Résultat par ratio

| Ratio gain:risque | Trades | Gagnants | Réussite | Résultat | Capital final |
|---|---|---|---|---|---|
| 1.0:1 | 2 | 2 | 100 % | +2.43 € | 102.44 € |
| 1.5:1 | 2 | 2 | 100 % | +3.74 € | 103.74 € |
| 2.0:1 | 2 | 2 | 100 % | +5.04 € | 105.04 € |

## Taux de réussite par catégorie de setup

| Catégorie | Ratio | Trades | Réussite | Réussite prudente | R moyen | Alerte |
|---|---|---|---|---|---|---|
| ACHAT-A | 1.0:1 | 1 | 100 % | 27 % | +1.00 | — |
| ACHAT-A | 1.5:1 | 1 | 100 % | 27 % | +1.50 | — |
| ACHAT-A | 2.0:1 | 1 | 100 % | 27 % | +2.00 | — |
| HORS-ZONE | 1.0:1 | 2 | 100 % | 43 % | +1.00 | — |
| HORS-ZONE | 1.5:1 | 2 | 100 % | 43 % | +1.50 | — |
| HORS-ZONE | 2.0:1 | 2 | 100 % | 43 % | +2.00 | — |
| M15-INDECISE | 1.0:1 | 1 | 100 % | 27 % | +1.00 | — |
| M15-INDECISE | 1.5:1 | 1 | 100 % | 27 % | +1.50 | — |
| M15-INDECISE | 2.0:1 | 1 | 100 % | 27 % | +2.00 | — |
| TOUS | 1.0:1 | 2 | 100 % | 43 % | +1.00 | — |
| TOUS | 1.5:1 | 2 | 100 % | 43 % | +1.50 | — |
| TOUS | 2.0:1 | 2 | 100 % | 43 % | +2.00 | — |
| VENTE-B | 1.0:1 | 1 | 100 % | 27 % | +1.00 | — |
| VENTE-B | 1.5:1 | 1 | 100 % | 27 % | +1.50 | — |
| VENTE-B | 2.0:1 | 1 | 100 % | 27 % | +2.00 | — |

## Causes de pertes les plus fréquentes

- aucune

## Analyse de chaque perte

### Ratio 1.0:1

Aucune perte.

### Ratio 1.5:1

Aucune perte.

### Ratio 2.0:1

Aucune perte.

## Étude des ouvertures de New York

Étude sur **50 séances** :

- Amplitude moyenne des 30 premières minutes : **45.1 pts** (48 % de l'amplitude de la journée, 107.1 pts)
- Le sens des 30 premières minutes donne le sens de la journée dans **60 %** des cas
- Gaps d'ouverture ≥ 0,1 % : 45, comblés dans la journée : **42.0 %**
- Première cassure du range des 30 min tenue jusqu'à la clôture : **54.0 %** (48 cas)

## Zones d'offre et de demande

- Zones détectées (M15) : **66**
- Zones de demande testées : 22, respectées (rebond ≥ 1 ATR) : **50 %**
- Zones d'offre testées : 33, respectées : **58 %**

## Pourquoi l'agent n'a pas pris position (bougies examinées)

- pas de pullback sur l'EMA20 : 116
- H1 en range : 111
- structure M15 LH/LL non alignée avec H1 haussière : 22
- pas de clôture du bon côté de l'EMA20 : 22
- structure M15 indécise et M15 du mauvais côté de l'EMA20 : 15
- structure M15 indécise et tendance H1 pas assez nette : 10
- bougie de rejet trop faible : 8
- [1.0] stop trop large pour 0,01 lot avec ce risque : 3
- [1.5] stop trop large pour 0,01 lot avec ce risque : 3
- [2.0] stop trop large pour 0,01 lot avec ce risque : 3

### Détail des trades — ratio 1.0:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 23/12 20h20 | ACHAT | A | 0.02 | 7391.0 | 7383.2 | 7398.8 | take-profit | +1.00 | +1.37 |
| 31/12 19h15 | VENTE | B | 0.01 | 7352.5 | 7364.3 | 7340.7 | take-profit | +1.00 | +1.06 |

### Détail des trades — ratio 1.5:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 23/12 20h20 | ACHAT | A | 0.02 | 7391.0 | 7383.2 | 7402.8 | take-profit | +1.50 | +2.12 |
| 31/12 19h15 | VENTE | B | 0.01 | 7352.5 | 7364.3 | 7334.8 | take-profit | +1.50 | +1.62 |

### Détail des trades — ratio 2.0:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 23/12 20h20 | ACHAT | A | 0.02 | 7391.0 | 7383.2 | 7406.7 | take-profit | +2.00 | +2.86 |
| 31/12 19h15 | VENTE | B | 0.01 | 7352.5 | 7364.3 | 7328.9 | take-profit | +2.00 | +2.18 |


## 2e famille testée à part : Opening Range Breakout 9h30-9h45 NY

> Portefeuilles séparés, backtest uniquement : aucune alerte tant que
> l'ORB n'a pas prouvé un résultat positif hors réglage (voir VALIDATION.md).

Réglages : stop = mid, dernière entrée 11:00 NY, filtre H1 = non

| Ratio gain:risque | Trades | Gagnants | Réussite | Résultat | Capital final |
|---|---|---|---|---|---|
| 1.0:1 | 5 | 3 | 60 % | +0.29 € | 100.30 € |
| 1.5:1 | 5 | 3 | 60 % | +1.36 € | 101.36 € |
| 2.0:1 | 5 | 3 | 60 % | +2.43 € | 102.43 € |

### Détail des trades — ratio 1.0:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 22/12 18h55 | VENTE | B | 0.01 | 7367.5 | 7379.1 | 7355.9 | stop-loss | -1.00 | -1.16 |
| 24/12 19h05 | ACHAT | B | 0.01 | 7487.2 | 7471.4 | 7503.1 | clôture forcée (fin de séance) | +0.60 | +0.84 |
| 28/12 19h15 | ACHAT | B | 0.01 | 7468.5 | 7454.2 | 7482.8 | stop-loss | -1.00 | -1.41 |
| 29/12 19h15 | VENTE | B | 0.01 | 7462.0 | 7473.6 | 7450.4 | take-profit | +1.00 | +1.05 |
| 30/12 19h30 | VENTE | B | 0.01 | 7443.2 | 7454.1 | 7432.4 | take-profit | +1.00 | +0.97 |

### Détail des trades — ratio 1.5:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 22/12 18h55 | VENTE | B | 0.01 | 7367.5 | 7379.1 | 7350.1 | stop-loss | -1.00 | -1.16 |
| 24/12 19h05 | ACHAT | B | 0.01 | 7487.2 | 7471.4 | 7511.1 | clôture forcée (fin de séance) | +0.60 | +0.84 |
| 28/12 19h15 | ACHAT | B | 0.01 | 7468.5 | 7454.2 | 7489.9 | stop-loss | -1.00 | -1.41 |
| 29/12 19h15 | VENTE | B | 0.01 | 7462.0 | 7473.6 | 7444.6 | take-profit | +1.50 | +1.60 |
| 30/12 19h30 | VENTE | B | 0.01 | 7443.2 | 7454.1 | 7426.9 | take-profit | +1.50 | +1.49 |

### Détail des trades — ratio 2.0:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 22/12 18h55 | VENTE | B | 0.01 | 7367.5 | 7379.1 | 7344.2 | stop-loss | -1.00 | -1.16 |
| 24/12 19h05 | ACHAT | B | 0.01 | 7487.2 | 7471.4 | 7519.0 | clôture forcée (fin de séance) | +0.60 | +0.84 |
| 28/12 19h15 | ACHAT | B | 0.01 | 7468.5 | 7454.2 | 7497.0 | stop-loss | -1.00 | -1.41 |
| 29/12 19h15 | VENTE | B | 0.01 | 7462.0 | 7473.6 | 7438.8 | take-profit | +2.00 | +2.15 |
| 30/12 19h30 | VENTE | B | 0.01 | 7443.2 | 7454.1 | 7421.5 | take-profit | +2.00 | +2.01 |

Raisons de refus ORB :

- ORB : cassure du jour déjà passée : 95
- ORB : pas de cassure : 46
- [1.0] stop trop large pour 0,01 lot avec ce risque : 3
- [1.5] stop trop large pour 0,01 lot avec ce risque : 3
- [2.0] stop trop large pour 0,01 lot avec ce risque : 3
- ORB : stop trop large : 1
