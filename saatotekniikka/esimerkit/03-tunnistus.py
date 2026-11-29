"""Prosessimallin tunnistus kohinaisesta askelkokeesta."""

import sys
from pathlib import Path

import numpy as np
from scipy import optimize

sys.path.insert(0, str(Path(__file__).resolve().parent / "03-saatopiiri"))
from saatopiiri import UUNI, Prosessi, Taulukko  # noqa: E402

# @alku koe
# Askelkoe: lämmitysteho nostetaan 0 -> 20 % ja lämpötila tallennetaan
# kahden sekunnin välein. Anturin kohinan keskihajonta on 0,3 °C.
DT, KESTO, TEHO = 2.0, 800.0, 20.0
uuni = Prosessi(UUNI, DT)
T: Taulukko = np.asarray(DT * np.arange(1, round(KESTO / DT) + 1),
                         dtype=np.float64)
PUHDAS = np.array([uuni.askel(TEHO) for _ in T])
MITATTU = PUHDAS + np.random.default_rng(1).normal(0.0, 0.3, len(T))
# @loppu koe


# @alku kaksi
def kahden_pisteen_malli(t: Taulukko, y: Taulukko,
                         teho: float) -> tuple[float, float, float]:
    """Vahvistus, aikavakio ja viive 28,3 %:n ja 63,2 %:n hetkistä."""
    loppu = float(np.mean(y[-25:]))
    tasoitettu = np.convolve(y, np.ones(5) / 5.0, mode="same")
    t28 = float(t[np.argmax(tasoitettu >= 0.283 * loppu)])
    t63 = float(t[np.argmax(tasoitettu >= 0.632 * loppu)])
    aikavakio = 1.5 * (t63 - t28)
    return loppu / teho, aikavakio, t63 - aikavakio
# @loppu kaksi


# @alku sovitus
def malli(t: Taulukko, k: float, aikavakio: float, viive: float) -> Taulukko:
    """Ensimmäisen kertaluvun viiveellisen mallin askelvaste."""
    kulunut = np.maximum(t - viive, 0.0)
    tulos: Taulukko = k * TEHO * (1.0 - np.exp(-kulunut / aikavakio))
    return tulos


alku = kahden_pisteen_malli(T, MITATTU, TEHO)
SOVITUS, _ = optimize.curve_fit(malli, T, MITATTU, p0=alku)
# @loppu sovitus

for nimi, (k, aikavakio, viive) in (("kaksi pistettä", alku),
                                    ("pienin neliösumma", SOVITUS)):
    virhe = float(np.sqrt(np.mean(
        (malli(T, k, aikavakio, viive) - PUHDAS) ** 2)))
    print(f"{nimi:18} K = {k:.2f} °C/%, T = {aikavakio:5.1f} s,"
          f" L = {viive:4.1f} s, virhe {virhe:.2f} °C")
