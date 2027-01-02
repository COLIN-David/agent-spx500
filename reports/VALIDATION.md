# Validation des réglages

Un changement n'est gardé que s'il améliore AUSSI la période de validation,
jamais utilisée pour le régler. Simulation uniquement.

## Réglage : 17/12 → 31/12 (10 séances)

| Variante | Ratio | Trades | Réussite | Total R | R moyen | Résultat |
|---|---|---|---|---|---|---|
| référence (sans assouplissement M15) | 1.0:1 | 1 | 100 % | +1.00 | +1.00 | +1.41 € |
| référence (sans assouplissement M15) | 1.5:1 | 1 | 100 % | +1.50 | +1.50 | +2.18 € |
| référence (sans assouplissement M15) | 2.0:1 | 1 | 100 % | +2.00 | +2.00 | +2.94 € |
| actuel | 1.0:1 | 2 | 100 % | +2.00 | +1.00 | +2.47 € |
| actuel | 1.5:1 | 2 | 100 % | +3.00 | +1.50 | +3.79 € |
| actuel | 2.0:1 | 2 | 100 % | +4.00 | +2.00 | +5.11 € |
| test : H1 repli toléré (0,5 ATR) | 1.0:1 | 2 | 100 % | +2.00 | +1.00 | +2.47 € |
| test : H1 repli toléré (0,5 ATR) | 1.5:1 | 2 | 100 % | +3.00 | +1.50 | +3.79 € |
| test : H1 repli toléré (0,5 ATR) | 2.0:1 | 2 | 100 % | +4.00 | +2.00 | +5.11 € |
| ORB 9h30-9h45 (brut) | 1.0:1 | 5 | 60 % | +0.58 | +0.12 | +0.32 € |
| ORB 9h30-9h45 (brut) | 1.5:1 | 5 | 60 % | +1.58 | +0.32 | +1.41 € |
| ORB 9h30-9h45 (brut) | 2.0:1 | 5 | 60 % | +2.58 | +0.52 | +2.49 € |
| ORB + filtre tendance H1 | 1.0:1 | 5 | 60 % | +0.58 | +0.12 | +0.32 € |
| ORB + filtre tendance H1 | 1.5:1 | 5 | 60 % | +1.58 | +0.32 | +1.41 € |
| ORB + filtre tendance H1 | 2.0:1 | 5 | 60 % | +2.58 | +0.52 | +2.49 € |

## Validation (hors réglage) : 26/10 → 16/12 (37 séances)

| Variante | Ratio | Trades | Réussite | Total R | R moyen | Résultat |
|---|---|---|---|---|---|---|
| référence (sans assouplissement M15) | 1.0:1 | 6 | 83 % | +4.00 | +0.67 | +5.69 € |
| référence (sans assouplissement M15) | 1.5:1 | 6 | 50 % | +1.50 | +0.25 | +0.74 € |
| référence (sans assouplissement M15) | 2.0:1 | 6 | 50 % | +1.77 | +0.29 | +1.34 € |
| actuel | 1.0:1 | 10 | 80 % | +6.00 | +0.60 | +9.58 € |
| actuel | 1.5:1 | 10 | 70 % | +6.44 | +0.64 | +9.70 € |
| actuel | 2.0:1 | 10 | 60 % | +5.21 | +0.52 | +7.39 € |
| test : H1 repli toléré (0,5 ATR) | 1.0:1 | 10 | 80 % | +6.00 | +0.60 | +9.58 € |
| test : H1 repli toléré (0,5 ATR) | 1.5:1 | 10 | 70 % | +6.44 | +0.64 | +9.70 € |
| test : H1 repli toléré (0,5 ATR) | 2.0:1 | 10 | 60 % | +5.21 | +0.52 | +7.39 € |
| ORB 9h30-9h45 (brut) | 1.0:1 | 15 | 53 % | +1.00 | +0.07 | +1.11 € |
| ORB 9h30-9h45 (brut) | 1.5:1 | 17 | 53 % | +4.61 | +0.27 | +6.68 € |
| ORB 9h30-9h45 (brut) | 2.0:1 | 17 | 53 % | +6.84 | +0.40 | +10.02 € |
| ORB + filtre tendance H1 | 1.0:1 | 12 | 67 % | +4.00 | +0.33 | +6.09 € |
| ORB + filtre tendance H1 | 1.5:1 | 13 | 62 % | +6.11 | +0.47 | +9.03 € |
| ORB + filtre tendance H1 | 2.0:1 | 13 | 62 % | +7.84 | +0.60 | +11.84 € |
