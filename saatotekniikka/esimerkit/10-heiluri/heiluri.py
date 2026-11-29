"""Käänteinen heiluri vaunun päällä: malli ja simulointi.

Tila on (vaunun asema x, nopeus v, heilurin kulma pystystä theta,
kulmanopeus w) ja ohjaus vaunua työntävä voima F. Heiluri on kevyt
varsi, jonka päässä on pistemassa.
"""

import math
from collections.abc import Callable

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]

VAUNU, MASSA, VARSI, G = 0.5, 0.2, 0.3, 9.81     # kg, kg, m, m/s^2

# @alku lineaarinen
# Linearisointi pystyasennon ympärillä: x' = A x + B F.
A: Taulukko = np.array([
    [0.0, 1.0, 0.0, 0.0],
    [0.0, 0.0, -MASSA * G / VAUNU, 0.0],
    [0.0, 0.0, 0.0, 1.0],
    [0.0, 0.0, (VAUNU + MASSA) * G / (VAUNU * VARSI), 0.0]])
B: Taulukko = np.array([0.0, 1.0 / VAUNU, 0.0, -1.0 / (VAUNU * VARSI)])
# @loppu lineaarinen


# @alku malli
def derivaatta(tila: Taulukko, voima: float) -> Taulukko:
    """Epälineaarinen liikeyhtälö."""
    _, v, theta, w = tila
    sin, cos = math.sin(theta), math.cos(theta)
    kiihtyvyys = ((voima + MASSA * VARSI * w * w * sin
                   - MASSA * G * sin * cos) / (VAUNU + MASSA * sin * sin))
    kulmakiihtyvyys = (G * sin - kiihtyvyys * cos) / VARSI
    return np.array([v, kiihtyvyys, w, kulmakiihtyvyys])


def askel(tila: Taulukko, voima: float, dt: float) -> Taulukko:
    """Yksi RK4-askel, jonka ajan voima pysyy vakiona."""
    k1 = derivaatta(tila, voima)
    k2 = derivaatta(tila + 0.5 * dt * k1, voima)
    k3 = derivaatta(tila + 0.5 * dt * k2, voima)
    k4 = derivaatta(tila + dt * k3, voima)
    return tila + dt / 6.0 * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
# @loppu malli


# @alku simuloi
Ohjain = Callable[[float, Taulukko], float]


def simuloi(ohjain: Ohjain, alkutila: Taulukko, kesto: float,
            dt: float = 0.002, hairio: float = 0.0,
            ) -> tuple[Taulukko, Taulukko, Taulukko]:
    """Palauttaa ajat, tilat ja voimat; häiriö on vakiovoima vaunuun."""
    n = round(kesto / dt)
    t: Taulukko = np.asarray(dt * np.arange(n), dtype=np.float64)
    tilat, voimat = np.zeros((n, 4)), np.zeros(n)
    tila = alkutila.copy()
    for k in range(n):
        tilat[k] = tila
        voimat[k] = ohjain(float(t[k]), tila)
        tila = askel(tila, float(voimat[k]) + hairio, dt)
    return t, tilat, voimat
# @loppu simuloi


def tilasaadin(k: Taulukko) -> Ohjain:
    """Tilatakaisinkytkentä F = -K x."""
    return lambda _, x: float(-k @ x)


def asettumisaika(t: Taulukko, tilat: Taulukko, raja: float = 0.01) -> float:
    """Hetki, jonka jälkeen asema ja kulma pysyvät rajan sisällä."""
    ulkona = np.nonzero((np.abs(tilat[:, 0]) > raja)
                        | (np.abs(tilat[:, 2]) > raja))[0]
    if len(ulkona) == 0:
        return 0.0
    return math.inf if ulkona[-1] + 1 >= len(t) else float(t[ulkona[-1] + 1])
