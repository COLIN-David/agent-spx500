"""Moteur commun au backtest et au suivi en direct."""
from collections import Counter

import config
from simulate import Portfolio
from strategy import evaluate


def run(df, dates, capitals=None, eurusd=config.EURUSD_FALLBACK, evaluator=evaluate):
    """Parcourt les bougies des séances `dates` et simule un portefeuille par ratio.

    `evaluator` : famille de setups (strategy.evaluate = EMA, orb.evaluate = ORB).
    Retourne (portefeuilles, signaux, compteur des raisons de refus).
    """
    capitals = capitals or {}
    pfs = {r: Portfolio(r, capitals.get(str(r), config.CAPITAL_INITIAL), eurusd) for r in config.RATIOS}
    refus = Counter()
    signals = []
    dates = set(dates)
    for i in range(len(df)):
        if df.index[i].date() not in dates:
            continue
        sig, why = evaluator(df, i)
        if sig is None:
            if why != "hors fenêtre":
                refus[why] += 1
            continue
        signals.append(sig)
        for pf in pfs.values():
            risk, why2 = pf.can_trade(sig)
            if risk is None:
                refus[f"[{pf.ratio}] {why2}"] += 1
                continue
            if pf.take(df, sig, risk) is None:
                refus[f"[{pf.ratio}] stop trop large pour 0,01 lot avec ce risque"] += 1
    return pfs, signals, refus
