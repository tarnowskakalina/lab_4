# Testy dla modul u wczytywania danych i rysowania wykresu - OSOBA A.

import os

import pandas as pd

from src.io_plot import rysuj_wykres, wczytaj_dane


def test_wczytaj_dane_czyści_braki_duplikaty_i_zakres(tmp_path):
    sciezka = tmp_path / "dane.csv"
    sciezka.write_text(
        "czas (s),HR (bpm)\n"
        "0,72\n"
        "1,\n"
        "2,29\n"
        "3,30\n"
        "3,90\n"
        "4,220\n"
        "5,221\n",
        encoding="utf-8",
    )

    df = wczytaj_dane(str(sciezka))

    assert df.to_dict("records") == [
        {"czas (s)": 0.0, "HR (bpm)": 72.0},
        {"czas (s)": 3.0, "HR (bpm)": 30.0},
        {"czas (s)": 4.0, "HR (bpm)": 220.0},
    ]


def test_rysuj_wykres_zapisuje_png_i_zwraca_sciezke(tmp_path):
    df = pd.DataFrame({
        "czas (s)": [0, 1, 2],
        "HR (bpm)": [70, 75, 72],
    })
    sciezka = tmp_path / "wykres.png"

    wynik = rysuj_wykres(df, str(sciezka))

    assert wynik == str(sciezka)
    assert os.path.isfile(sciezka)
    assert os.path.getsize(sciezka) > 0


def test_wczytaj_dane_zwraca_wymagane_kolumny(tmp_path):
    sciezka = tmp_path / "kolumny.csv"
    sciezka.write_text(
        "czas (s),HR (bpm)\n"
        "0,72\n"
        "1,75\n",
        encoding="utf-8",
    )

    df = wczytaj_dane(str(sciezka))

    assert isinstance(df, pd.DataFrame)
    assert df.columns.tolist() == ["czas (s)", "HR (bpm)"]