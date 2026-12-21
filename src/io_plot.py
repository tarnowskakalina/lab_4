"""
Wczytywanie danych i wizualizacja - OSOBA A.
"""

import pandas as pd
import matplotlib

matplotlib.use("Agg")  # zapis do pliku bez okna graficznego
import matplotlib.pyplot as plt  # noqa: E402


def wczytaj_dane(sciezka):
    """Wczytuje dane z pliku CSV i zwraca ramke danych (pandas.DataFrame)."""
    return pd.read_csv(sciezka)


def rysuj_wykres(df, plik_wyjsciowy):
    """Rysuje przebieg HR w czasie i zapisuje wykres do pliku PNG."""
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(df["czas (s)"], df["HR (bpm)"], linewidth=1.2, label="HR (bpm)")
    ax.set_xlabel("Czas [s]")
    ax.set_ylabel("Tętno HR [bpm]")
    ax.set_title("Przebieg tętna (HR) w czasie")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(plik_wyjsciowy, dpi=150)
    plt.close(fig)
    return plik_wyjsciowy
