"""Récupération des bougies M5 et construction des unités M15 et H1."""
import pandas as pd

import config


def fetch_m5(period: str = "60d") -> pd.DataFrame:
    """Bougies 5 min du S&P 500 (Yahoo Finance, 60 jours max en M5)."""
    import yfinance as yf

    df = yf.download(config.SYMBOL, period=period, interval="5m",
                     progress=False, auto_adjust=False)
    if df.empty:
        raise RuntimeError("Aucune donnée reçue de Yahoo Finance")
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df = df[["Open", "High", "Low", "Close"]].dropna()
    df.columns = ["open", "high", "low", "close"]
    if df.index.tz is None:
        df.index = df.index.tz_localize("UTC")
    return df.tz_convert(config.TZ_MARKET)


def eurusd() -> float:
    try:
        import yfinance as yf
        fx = yf.download("EURUSD=X", period="5d", interval="1d", progress=False)
        v = float(fx["Close"].dropna().iloc[-1].squeeze())
        return v if 0.5 < v < 2 else config.EURUSD_FALLBACK
    except Exception:
        return config.EURUSD_FALLBACK


def load_csv(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, index_col=0, parse_dates=True)
    if df.index.tz is None:
        df.index = df.index.tz_localize(config.TZ_MARKET)
    return df.tz_convert(config.TZ_MARKET)


def resample(df: pd.DataFrame, rule: str) -> pd.DataFrame:
    """Regroupe les M5 en M15 ou H1 alignés sur l'ouverture de 9h30."""
    offset = "30min" if rule == "1h" else None
    out = df.resample(rule, offset=offset, label="left", closed="left").agg(
        {"open": "first", "high": "max", "low": "min", "close": "last"}
    ).dropna()
    return out
