"""
Analiza danych - OSOBA B (src/analysis.py).
"""

import pandas as pd


def srednie_hr(df):
    """Zwraca srednia wartosc tetna z kolumny 'HR (bpm)'.

    Dla pustej ramki lub kolumny zawierajacej wylacznie braki zwraca float('nan').
    """
    if df.empty or "HR (bpm)" not in df.columns:
        return float("nan")
    wartosci = pd.to_numeric(df["HR (bpm)"], errors="coerce").dropna()
    if wartosci.empty:
        return float("nan")
    return float(wartosci.mean())


def maks_hr(df):
    """Zwraca maksymalna wartosc tetna z kolumny 'HR (bpm)'.

    Dla pustej ramki lub kolumny zawierajacej wylacznie braki zwraca float('nan').
    """
    if df.empty or "HR (bpm)" not in df.columns:
        return float("nan")
    wartosci = pd.to_numeric(df["HR (bpm)"], errors="coerce").dropna()
    if wartosci.empty:
        return float("nan")
    return float(wartosci.max())

