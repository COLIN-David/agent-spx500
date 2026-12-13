# Entraînement SPX500 — simulation 2 semaines

Période : 30/11/2026 → 11/12/2026 · Capital de départ : 100 € simulés · Risque : 2 % du capital restant par trade · 1 trade à la fois · Mode test : pas de limite journalière

> Simulation uniquement. Aucun ordre réel n'est passé.

## Résultat par ratio

| Ratio gain:risque | Trades | Gagnants | Réussite | Résultat | Capital final |
|---|---|---|---|---|---|
| 1.0:1 | 2 | 2 | 100 % | +2.61 € | 102.62 € |
| 1.5:1 | 2 | 2 | 100 % | +3.99 € | 103.98 € |
| 2.0:1 | 2 | 2 | 100 % | +3.86 € | 103.86 € |

## Taux de réussite par catégorie de setup

| Catégorie | Ratio | Trades | Réussite | Réussite prudente | R moyen | Alerte |
|---|---|---|---|---|---|---|
| ACHAT-A | 1.0:1 | 1 | 100 % | 27 % | +1.00 | — |
| ACHAT-A | 1.5:1 | 1 | 100 % | 27 % | +1.50 | — |
| ACHAT-A | 2.0:1 | 1 | 100 % | 27 % | +2.00 | — |
| HORS-ZONE | 1.0:1 | 2 | 100 % | 43 % | +1.00 | — |
| HORS-ZONE | 1.5:1 | 2 | 100 % | 43 % | +1.50 | — |
| HORS-ZONE | 2.0:1 | 2 | 100 % | 43 % | +1.39 | — |
| TOUS | 1.0:1 | 2 | 100 % | 43 % | +1.00 | — |
| TOUS | 1.5:1 | 2 | 100 % | 43 % | +1.50 | — |
| TOUS | 2.0:1 | 2 | 100 % | 43 % | +1.39 | — |
| VENTE-A | 1.0:1 | 1 | 100 % | 27 % | +1.00 | — |
| VENTE-A | 1.5:1 | 1 | 100 % | 27 % | +1.50 | — |
| VENTE-A | 2.0:1 | 1 | 100 % | 27 % | +0.77 | — |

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

Étude sur **49 séances** :

- Amplitude moyenne des 30 premières minutes : **41.3 pts** (46 % de l'amplitude de la journée, 100.2 pts)
- Le sens des 30 premières minutes donne le sens de la journée dans **61 %** des cas
- Gaps d'ouverture ≥ 0,1 % : 45, comblés dans la journée : **44.0 %**
- Première cassure du range des 30 min tenue jusqu'à la clôture : **47.0 %** (47 cas)

## Zones d'offre et de demande

- Zones détectées (M15) : **63**
- Zones de demande testées : 24, respectées (rebond ≥ 1 ATR) : **54 %**
- Zones d'offre testées : 32, respectées : **59 %**

## Pourquoi l'agent n'a pas pris position (bougies examinées)

- H1 en range : 114
- structure M15 indécise non alignée avec H1 baissière : 60
- structure M15 indécise non alignée avec H1 haussière : 58
- structure M15 HH/HL non alignée avec H1 baissière : 24
- pas de pullback sur l'EMA20 : 19
- pas de clôture du bon côté de l'EMA20 : 16
- bougie de rejet trop faible : 6
- prix trop loin de l'EMA20 : 5
- structure M15 LH/LL non alignée avec H1 haussière : 4
- [1.0] stop trop large pour 0,01 lot avec ce risque : 2

### Détail des trades — ratio 1.0:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 30/11 20h10 | ACHAT | A | 0.01 | 7340.5 | 7324.1 | 7356.9 | take-profit | +1.00 | +1.46 |
| 07/12 21h00 | VENTE | A | 0.01 | 7234.8 | 7247.8 | 7221.7 | take-profit | +1.00 | +1.15 |

### Détail des trades — ratio 1.5:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 30/11 20h10 | ACHAT | A | 0.01 | 7340.5 | 7324.1 | 7365.0 | take-profit | +1.50 | +2.23 |
| 07/12 21h00 | VENTE | A | 0.01 | 7234.8 | 7247.8 | 7215.2 | take-profit | +1.50 | +1.76 |

### Détail des trades — ratio 2.0:1

| Heure Réunion | Sens | Note | Lots | Entrée | SL | TP | Sortie | R | € |
|---|---|---|---|---|---|---|---|---|---|
| 30/11 20h10 | ACHAT | A | 0.01 | 7340.5 | 7324.1 | 7373.2 | take-profit | +2.00 | +2.99 |
| 07/12 21h00 | VENTE | A | 0.01 | 7234.8 | 7247.8 | 7208.7 | clôture forcée (fin de séance) | +0.77 | +0.87 |
