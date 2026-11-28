"""Päätöspuu: Gini-epäpuhtaus ja paras jako rekursiivisesti."""

from dataclasses import dataclass

import numpy as np
import numpy.typing as npt
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier

Taulukko = npt.NDArray[np.float64]
Luokat = npt.NDArray[np.intp]


# @alku gini
def gini(luokat: Luokat) -> float:
    """Todennäköisyys, että kaksi joukosta arvottua näytettä ovat eri
    luokkaa: 0 puhtaalle joukolle."""
    osuudet = np.bincount(luokat) / len(luokat)
    return float(1 - np.sum(osuudet ** 2))


def paras_jako(x: Taulukko, luokat: Luokat) -> tuple[int, float, float]:
    """Käy läpi jokaisen piirteen jokaisen kynnyksen ja palauttaa jaon,
    jonka jälkeen osien painotettu epäpuhtaus on pienin."""
    paras = (0, 0.0, gini(luokat))
    for j in range(x.shape[1]):
        arvot = np.unique(x[:, j])
        for kynnys in (arvot[:-1] + arvot[1:]) / 2:
            vasen = x[:, j] <= kynnys
            epapuhtaus = (vasen.sum() * gini(luokat[vasen])
                          + (~vasen).sum() * gini(luokat[~vasen])) / len(x)
            if epapuhtaus < paras[2] - 1e-12:
                paras = (j, float(kynnys), float(epapuhtaus))
    return paras
# @loppu gini


# @alku puu
@dataclass
class Solmu:
    luokka: int                      # lehden ennuste (enemmistöluokka)
    piirre: int = -1                 # -1: solmu on lehti
    kynnys: float = 0.0
    vasen: "Solmu | None" = None
    oikea: "Solmu | None" = None


def kasvata(x: Taulukko, luokat: Luokat, syvyys: int) -> Solmu:
    solmu = Solmu(int(np.bincount(luokat).argmax()))
    if syvyys == 0 or gini(luokat) == 0.0:
        return solmu
    piirre, kynnys, epapuhtaus = paras_jako(x, luokat)
    if epapuhtaus >= gini(luokat):
        return solmu
    vasen = x[:, piirre] <= kynnys
    solmu.piirre, solmu.kynnys = piirre, kynnys
    solmu.vasen = kasvata(x[vasen], luokat[vasen], syvyys - 1)
    solmu.oikea = kasvata(x[~vasen], luokat[~vasen], syvyys - 1)
    return solmu


def ennusta(solmu: Solmu, rivi: Taulukko) -> int:
    while solmu.vasen is not None and solmu.oikea is not None:
        solmu = (solmu.vasen if rivi[solmu.piirre] <= solmu.kynnys
                 else solmu.oikea)
    return solmu.luokka
# @loppu puu


def tulosta(solmu: Solmu, nimet: list[str], lajit: list[str],
            sisennys: str = "", haara: str = "") -> None:
    if solmu.vasen is None or solmu.oikea is None:
        print(f"{sisennys}{haara}-> {lajit[solmu.luokka]}")
        return
    print(f"{sisennys}{haara}{nimet[solmu.piirre]} <= {solmu.kynnys:.2f}?")
    tulosta(solmu.vasen, nimet, lajit, sisennys + "  ", "kyllä: ")
    tulosta(solmu.oikea, nimet, lajit, sisennys + "  ", "ei:    ")


def main() -> None:
    iiris = load_iris()
    x = np.asarray(iiris.data, dtype=np.float64)
    luokat = np.asarray(iiris.target, dtype=np.intp)
    jarjestys = np.random.default_rng(2).permutation(len(x))
    opetus, testi = jarjestys[:100], jarjestys[100:]
    nimet = ["verholehden pituus", "verholehden leveys",
             "terälehden pituus", "terälehden leveys"]
    # @alku ajo
    puu = kasvata(x[opetus], luokat[opetus], syvyys=2)
    tulosta(puu, nimet, [str(n) for n in iiris.target_names])
    ennuste = np.array([ennusta(puu, rivi) for rivi in x[testi]])
    oikein = float(np.mean(ennuste == luokat[testi]))
    print(f"testijoukon osuvuus {oikein:.2f}")
    # @loppu ajo
    # @alku kirjasto
    malli = DecisionTreeClassifier(max_depth=2, random_state=0)
    malli.fit(x[opetus], luokat[opetus])
    samat = int(np.sum(malli.predict(x[testi]) == ennuste))
    print(f"scikit-learn, syvyys 2: sama ennuste {samat}/{len(testi)}"
          " kukalle")
    # @loppu kirjasto


if __name__ == "__main__":
    main()
