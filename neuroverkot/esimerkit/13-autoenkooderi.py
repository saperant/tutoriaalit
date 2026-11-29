"""Autoenkooderi: verkko oppii pakkaamaan kuvan kahteen lukuun ja
purkamaan sen takaisin. Luokkia ei käytetä opetuksessa.

Vertailukohta on pääkomponenttianalyysi (PCA), joka on paras
mahdollinen lineaarinen pakkaus."""

import sys
from pathlib import Path

import numpy as np
import numpy.typing as npt

sys.path.insert(0, str(Path(__file__).resolve().parent / "04-pienverkko"))
from aineistot import jaa, numerot  # noqa: E402
from pienverkko import (  # noqa: E402
    Adam,
    Tensori,
    Verkko,
    erat,
    neliovirhe,
)

Taulukko = npt.NDArray[np.float64]
Indeksit = npt.NDArray[np.intp]


# @alku malli
class Autoenkooderi:
    """Kooderi 64 -> 32 -> 2 ja dekooderi 2 -> 32 -> 64."""

    def __init__(self, rng: np.random.Generator) -> None:
        self.kooderi = Verkko([64, 32, 2], rng, "tanh")
        self.dekooderi = Verkko([2, 32, 64], rng, "tanh")

    def koodi(self, x: Tensori | Taulukko) -> Tensori:
        return self.kooderi(x)

    def __call__(self, x: Tensori | Taulukko) -> Tensori:
        return self.dekooderi(self.koodi(x))

    def parametrit(self) -> list[Tensori]:
        return self.kooderi.parametrit() + self.dekooderi.parametrit()
# @loppu malli


# @alku pca
def pca(x_opetus: Taulukko, x: Taulukko, k: int
        ) -> tuple[Taulukko, Taulukko]:
    """Koodi (k pääkomponenttia) ja siitä palautettu kuva."""
    keski = x_opetus.mean(axis=0)
    _, _, vt = np.linalg.svd(x_opetus - keski, full_matrices=False)
    koodi = (x - keski) @ vt[:k].T
    return koodi, koodi @ vt[:k] + keski
# @loppu pca


# @alku arvio
def keskipisteluokitin(koodi_opetus: Taulukko, y_opetus: Indeksit,
                       koodi: Taulukko, y: Indeksit) -> float:
    """Kuinka hyvin luokat erottuvat koodissa: jokainen piste saa sen
    luokan, jonka opetuspisteiden keskipiste on lähimpänä."""
    keskipisteet = np.stack([koodi_opetus[y_opetus == c].mean(axis=0)
                             for c in range(10)])
    etaisyydet = np.linalg.norm(koodi[:, None, :] - keskipisteet, axis=2)
    return float(np.mean(etaisyydet.argmin(axis=1) == y))
# @loppu arvio


def opeta(x: Taulukko, epookit: int = 150) -> Autoenkooderi:
    malli = Autoenkooderi(np.random.default_rng(1))
    optimoija = Adam(malli.parametrit(), askel=0.003)
    rng = np.random.default_rng(2)
    for _ in range(epookit):
        for i in erat(len(x), 32, rng):
            optimoija.nollaa()
            neliovirhe(malli(x[i]), x[i]).taaksepain()   # kohde = syöte
            optimoija.paivita()
    return malli


def aineisto() -> tuple[Taulukko, Indeksit, Taulukko, Indeksit]:
    x, y = numerot()
    opetus, testi = jaa(len(y), 0.75, np.random.default_rng(0))
    return x[opetus], y[opetus], x[testi], y[testi]


def main() -> None:
    x, y, x_testi, y_testi = aineisto()
    malli = opeta(x)
    print("pakkaus kahteen lukuun  virhe (testi)  luokat erottuvat")
    koodi_o, _ = pca(x, x, 2)
    koodi_t, palautettu = pca(x, x_testi, 2)
    pca_virhe = float(np.mean((palautettu - x_testi) ** 2))
    pca_tarkkuus = keskipisteluokitin(koodi_o, y, koodi_t, y_testi)
    print(f"PCA                     {pca_virhe:>13.3f}"
          f"  {pca_tarkkuus:>16.2f}")
    virhe = float(neliovirhe(malli(x_testi), x_testi).arvo)
    tarkkuus = keskipisteluokitin(malli.koodi(x).arvo, y,
                                  malli.koodi(x_testi).arvo, y_testi)
    print(f"autoenkooderi           {virhe:>13.3f}  {tarkkuus:>16.2f}")


if __name__ == "__main__":
    main()
