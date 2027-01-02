"""Paramètres de l'agent SPX500 — tout se règle ici.

Les horaires sont exprimés en heure de New York : le décalage été/hiver
est donc géré automatiquement (ouverture 9h30 NY = 18h30 Réunion en hiver,
17h30 en été).
"""

# --- Marché -----------------------------------------------------------------
SYMBOL = "ES=F"             # Future S&P 500 : c'est le sous-jacent du CFD « SPX500 » de XTrend
TZ_MARKET = "America/New_York"
TZ_USER = "Indian/Reunion"

# --- Capital simulé ---------------------------------------------------------
CAPITAL_INITIAL = 100.0     # € simulés
RISK_PCT = 0.02             # 2 % max du capital disponible par trade
SPREAD_POINTS = 0.6         # spread relevé sur XTrend (7079,6 / 7080,2 le 13/12/2026)

# --- Contrat SPX500 chez XTrend Speed (relevé le 13/12/2026) -----------------
USD_PER_POINT_PER_LOT = 10.0  # 0,01 lot = 0,10 $ par point d'indice
MIN_LOT = 0.01
LOT_STEP = 0.01
EURUSD_FALLBACK = 1.10        # utilisé seulement si le cours EUR/USD n'est pas récupéré

# --- Mode test --------------------------------------------------------------
# True = phase d'entraînement : pas de limite de 3 trades/jour ni de ±2,50 €/jour.
# Seule limite : 2 % du capital restant par trade, un seul trade ouvert à la fois.
TEST_MODE = True

# --- Règles journalières (reprises du projet, actives si TEST_MODE = False) -
DAILY_MAX_GAIN = 2.50       # € : stop trading une fois atteint
DAILY_MAX_LOSS = 2.50       # € : stop trading une fois atteint
MAX_TRADES_PER_DAY = 3
MIN_RISK_EUR = 0.50         # en dessous, le trade n'a pas de sens → refus

# --- Fenêtre de travail (heure de New York) ---------------------------------
SESSION_OPEN = "09:30"
NO_ENTRY_BEFORE = "09:45"   # on laisse passer les 15 premières minutes (bruit d'ouverture)
LAST_ENTRY = "12:15"        # plus d'entrée après (≈ 21h15 Réunion en hiver)
FORCE_CLOSE = "15:55"       # toute position simulée encore ouverte est clôturée

# --- Indicateurs ------------------------------------------------------------
EMA_FAST = 20
EMA_SLOW = 60
ATR_LEN = 14
SWING_K = 2                 # pivot = plus haut/bas sur 2 bougies de chaque côté

# --- Filtres de setup -------------------------------------------------------
MAX_DIST_EMA_ATR = 0.6      # prix trop loin de l'EMA20 M5 → refus
TOUCH_EMA_ATR = 0.15        # tolérance pour considérer que l'EMA20 a été touchée
MIN_WICK_RATIO = 0.40       # mèche de rejet ≥ 40 % de la bougie
SL_BUFFER_ATR = 0.20        # marge sous le dernier creux / au-dessus du dernier sommet
SL_MIN_ATR = 0.50           # stop trop serré → refus
SL_MAX_ATR = 2.50           # stop trop large → refus
SL_LOOKBACK_BARS = 6        # bougies M5 pour trouver le dernier HL / LH

# --- Assouplissements testés (voir CHANGELOG.md) ----------------------------
# Structure M15 « indécise » acceptée (note B max) si la tendance H1 est nette
# (écart EMA20/EMA60 H1 ≥ INDECISE_MIN_H1_STRENGTH ATR) et si la clôture M15
# est du bon côté de son EMA20.
ACCEPT_INDECISE_M15 = True
INDECISE_MIN_H1_STRENGTH = 0.5

# Tendance H1 classée « range » uniquement parce que la clôture H1 est repassée
# sous (sur) son EMA20 pendant le repli. 0 = désactivé (règle d'origine).
# Testé en variante dans reports/VALIDATION.md avant toute activation (note B max).
H1_RANGE_TOL_ATR = 0.0          # testé à 0.5 le 02/01/2027 : aucun trade en plus → laissé à 0
H1_RANGE_MIN_STRENGTH = 0.5     # écart EMA20/EMA60 H1 minimum (en ATR H1)

# --- 2e famille : Opening Range Breakout (orb.py) — backtest seulement --------
# Range = 9h30 → ORB_END (NY). Testé à part (portefeuilles séparés), il n'envoie
# aucune alerte tant qu'il n'a pas prouvé un résultat positif hors réglage.
ORB_END = "09:45"
ORB_LAST_ENTRY = "11:00"    # plus de cassure prise après
ORB_MIN_WIDTH_ATR = 1.0     # range trop étroit (bruit) → refus
ORB_MAX_WIDTH_ATR = 6.0     # range trop large → refus
ORB_SL = "mid"              # "mid" = milieu du range, "opposite" = autre extrémité
ORB_SL_MAX_ATR = 3.0        # stop trop large → refus
ORB_H1_FILTER = False       # True = pas de cassure contre la tendance H1

# --- Ratios gain:risque testés en parallèle ---------------------------------
RATIOS = [1.0, 1.5, 2.0]

# --- Seuils d'alerte ntfy ---------------------------------------------------
# Une alerte n'est envoyée que si ce type de setup a PROUVÉ son taux de réussite.
ALERT_MIN_SAMPLES = 20      # nombre minimum de trades simulés dans la catégorie
ALERT_MIN_WINRATE = 0.75    # 75 % de trades gagnants minimum

# --- Simulation d'entraînement ----------------------------------------------
BACKTEST_SESSIONS = 10      # 2 semaines de bourse

# --- Validation réglage / hors réglage (rapport reports/VALIDATION.md) -------
# Réglage = les BACKTEST_SESSIONS dernières séances (celles lues pour décider).
# Validation = les séances plus anciennes, jamais utilisées pour régler.
VALIDATION_SKIP_FIRST = 3   # séances de chauffe des EMA H1 ignorées
