"""Tutoriaalin aineistot: kaksi kaarta ja käsin kirjoitetut numerot."""

import numpy as np
import numpy.typing as npt
from sklearn.datasets import load_digits

Taulukko = npt.NDArray[np.float64]
Indeksit = npt.NDArray[np.intp]


# @alku kaaret
def kaaret(n: int, kohina: float,
           rng: np.random.Generator) -> tuple[Taulukko, Indeksit]:
    """Kaksi lomittaista puolikaarta, kaksi luokkaa. Luokkia ei voi
    erottaa suoralla."""
    kulma = rng.uniform(0.0, np.pi, n)
    luokka = (np.arange(n) % 2).astype(np.intp)
    x = np.where(luokka == 0, np.cos(kulma), 1.0 - np.cos(kulma))
    y = np.where(luokka == 0, np.sin(kulma), 0.5 - np.sin(kulma))
    pisteet = np.column_stack([x, y]) + rng.normal(0.0, kohina, (n, 2))
    return pisteet, luokka
# @loppu kaaret


# @alku numerot
def numerot() -> tuple[Taulukko, Indeksit]:
    """scikit-learnin mukana tuleva numeroaineisto: 1797 kuvaa, 8 x 8
    pikseliä, kymmenen luokkaa. Pikselit skaalataan välille 0–1."""
    data = load_digits()
    x = np.asarray(data.data, dtype=np.float64) / 16.0
    return x, np.asarray(data.target, dtype=np.intp)


def jaa(n: int, osuus: float,
        rng: np.random.Generator) -> tuple[Indeksit, Indeksit]:
    """Satunnainen jako opetus- ja testijoukkoon."""
    jarjestys = rng.permutation(n)
    raja = int(osuus * n)
    return jarjestys[:raja], jarjestys[raja:]
# @loppu numerot


# @alku kohinaiset
def kohinaiset_numerot(n: int = 300, vaaria: float = 0.25
                       ) -> tuple[Taulukko, Indeksit, Taulukko, Indeksit,
                                  Taulukko, Indeksit]:
    """Pieni opetusjoukko, jonka luokista osa on väärin, sekä puhtaat
    validointi- ja testijoukot. Palauttaa (x, y) kullekin."""
    x, y = numerot()
    rng = np.random.default_rng(0)
    jarjestys = rng.permutation(len(y))
    opetus = jarjestys[:n]
    validointi = jarjestys[n:n + 600]
    testi = jarjestys[n + 600:]
    y_opetus = y[opetus].copy()
    vaihdettavat = rng.random(n) < vaaria
    y_opetus[vaihdettavat] = rng.integers(0, 10, int(vaihdettavat.sum()))
    return (x[opetus], y_opetus, x[validointi], y[validointi],
            x[testi], y[testi])
# @loppu kohinaiset
