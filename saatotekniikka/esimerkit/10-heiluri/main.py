"""Tilasäätö: ohjattavuus ja napojen sijoittelu käänteiselle heilurille."""

import sys
from pathlib import Path

import numpy as np
from heiluri import A, B, Taulukko, asettumisaika, simuloi, tilasaadin

sys.path.insert(0, str(Path(__file__).resolve().parent.parent
                       / "03-saatopiiri"))
from saatopiiri import napateksti  # noqa: E402

# @alku ohjattavuus
print("avoimen järjestelmän navat:", napateksti(np.linalg.eigvals(A)))
OHJATTAVUUS = np.column_stack(
    [np.linalg.matrix_power(A, k) @ B for k in range(4)])
print("ohjattavuusmatriisin aste:", np.linalg.matrix_rank(OHJATTAVUUS))
# @loppu ohjattavuus


# @alku ackermann
def sijoita(navat: list[complex]) -> Taulukko:
    """Ackermannin kaava: vahvistus K, jolla A - B K:n navat ovat halutut."""
    kertoimet = np.poly(navat).real
    polynomi = sum(c * np.linalg.matrix_power(A, 4 - k)
                   for k, c in enumerate(kertoimet))
    viimeinen = np.array([0.0, 0.0, 0.0, 1.0])
    return np.asarray(viimeinen @ np.linalg.solve(OHJATTAVUUS, polynomi),
                      dtype=np.float64)
# @loppu ackermann


# @alku koe
NAVAT = {"hidas": [-2 + 2j, -2 - 2j, -6, -7],
         "nopea": [-4 + 4j, -4 - 4j, -12, -14]}
ALKU = np.array([0.0, 0.0, 0.2, 0.0])       # heiluri 0,2 rad vinossa
AJOT = {}
for nimi, navat in NAVAT.items():
    k = sijoita(navat)
    suljettu = np.linalg.eigvals(A - np.outer(B, k))
    t, tilat, voimat = simuloi(tilasaadin(k), ALKU, 5.0)
    AJOT[nimi] = (t, tilat, voimat)
    print(f"{nimi}: K = [" + ", ".join(f"{x:.2f}" for x in k) + "]")
    print("  navat:", napateksti(suljettu, 1))
    print(f"  suurin voima {np.max(np.abs(voimat)):.1f} N,"
          f" vaunun suurin siirtymä {np.max(np.abs(tilat[:, 0])):.2f} m,"
          f" asettuu {asettumisaika(t, tilat):.1f} s")
# @loppu koe
