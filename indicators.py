"""Indicateurs : EMA, ATR, pivots (sommets/creux) et structure de marché."""
import numpy as np
import pandas as pd

import config


def ema(s: pd.Series, n: int) -> pd.Series:
    return s.ewm(span=n, adjust=False).mean()


def atr(df: pd.DataFrame, n: int = config.ATR_LEN) -> pd.Series:
    pc = df["close"].shift(1)
    tr = pd.concat([df["high"] - df["low"],
                    (df["high"] - pc).abs(),
                    (df["low"] - pc).abs()], axis=1).max(axis=1)
    return tr.rolling(n, min_periods=1).mean()


def add_basics(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["ema20"] = ema(df["close"], config.EMA_FAST)
    df["ema60"] = ema(df["close"], config.EMA_SLOW)
    df["atr"] = atr(df)
    return df


def h1_trend(h1: pd.DataFrame) -> pd.Series:
    """Tendance H1 : haussière / baissière / range."""
    slope = h1["ema20"] - h1["ema20"].shift(3)
    up = (h1["close"] > h1["ema20"]) & (h1["ema20"] > h1["ema60"]) & (slope > 0)
    down = (h1["close"] < h1["ema20"]) & (h1["ema20"] < h1["ema60"]) & (slope < 0)
    return pd.Series(np.where(up, "haussière", np.where(down, "baissière", "range")),
                     index=h1.index)


def structure(df: pd.DataFrame, k: int = config.SWING_K) -> pd.Series:
    """Structure à partir des 2 derniers pivots CONFIRMÉS (pas de lecture du futur).

    HH/HL = sommets et creux montants ; LH/LL = descendants ; sinon indécise.
    """
    h, l = df["high"].values, df["low"].values
    n = len(df)
    out = ["indécise"] * n
    highs, lows = [], []
    for i in range(n):
        j = i - k  # le pivot en j n'est connu qu'à la bougie i
        if j - k >= 0:
            win = slice(j - k, j + k + 1)
            if h[j] == h[win].max():
                highs.append(h[j])
            if l[j] == l[win].min():
                lows.append(l[j])
        if len(highs) >= 2 and len(lows) >= 2:
            if highs[-1] > highs[-2] and lows[-1] > lows[-2]:
                out[i] = "HH/HL"
            elif highs[-1] < highs[-2] and lows[-1] < lows[-2]:
                out[i] = "LH/LL"
    return pd.Series(out, index=df.index)
