"""
Własne testy jednostkowe - OSOBA B (tests/test_analysis_b.py).
"""

import math
import pandas as pd

from src.analysis import srednie_hr, maks_hr


def test_statystyki_dane_typowe():
    """Dla HR [60, 90, 120] oczekujemy średniej 90 i maksimum 120."""
    df = pd.DataFrame({"czas (s)": [0, 1, 2], "HR (bpm)": [60, 90, 120]})

    assert srednie_hr(df) == 90.0
    assert maks_hr(df) == 120.0


def test_statystyki_pomijaja_braki_nan():
    """Brakujące wartości HR (NaN) powinny być pomijane, nie traktowane jako 0."""
    df = pd.DataFrame({"czas (s)": [0, 1, 2, 3], "HR (bpm)": [60, float("nan"), 120, float("nan")]})

    assert srednie_hr(df) == 90.0
    assert maks_hr(df) == 120.0


def test_statystyki_pusta_ramka():
    """Przypadek brzegowy: pusta ramka z poprawnymi kolumnami zwraca NaN."""
    df = pd.DataFrame(columns=["czas (s)", "HR (bpm)"])

    assert math.isnan(srednie_hr(df))
    assert math.isnan(maks_hr(df))


def test_statystyki_same_braki_nan():
    """Przypadek brzegowy: kolumna z samymi NaN zwraca NaN."""
    df = pd.DataFrame({"czas (s)": [0, 1, 2], "HR (bpm)": [float("nan"), float("nan"), float("nan")]})

    assert math.isnan(srednie_hr(df))
    assert math.isnan(maks_hr(df))
