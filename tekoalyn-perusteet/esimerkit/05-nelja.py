"""Syvyysrajoitettu alfa–beeta ja siirtojärjestyksen vaikutus."""

import random
import sys
from collections.abc import Callable, Sequence
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "kirjasto"))
from pelit import (  # noqa: E402
    Laskuri,
    NeljanSuora,
    NeljaTila,
    alfabeeta,
    nelja_arvio,
    paras_siirto,
    pelaa,
)

peli = NeljanSuora()


def minimax_solmut(tila: NeljaTila, syvyys: int) -> int:
    """Karsimattoman puun koko annettuun syvyyteen asti."""
    if syvyys == 0 or peli.tulos(tila) is not None:
        return 1
    return 1 + sum(minimax_solmut(peli.tee(tila, s), syvyys - 1)
                   for s in peli.siirrot(tila))


# @alku jarjestys
def lupaavin_ensin(tila: NeljaTila, siirrot: Sequence[int]) -> Sequence[int]:
    """Järjestää siirrot arviointifunktion mukaan siirtäjän kannalta."""
    merkki = peli.vuoro(tila)
    return sorted(siirrot,
                  key=lambda s: -merkki * nelja_arvio(peli.tee(tila, s)))


def huonoin_ensin(tila: NeljaTila, siirrot: Sequence[int]) -> Sequence[int]:
    return list(reversed(lupaavin_ensin(tila, siirrot)))
# @loppu jarjestys


# @alku mittaus
print("syvyys  minimax  huonoin ensin  vasemmalta  lupaavin ensin")
for syvyys in (2, 4, 6, 8):
    solmut = []
    for jarjesta in (huonoin_ensin, None, lupaavin_ensin):
        laskuri = Laskuri()
        alfabeeta(peli, peli.alku(), laskuri, syvyys, nelja_arvio, jarjesta)
        solmut.append(laskuri.solmuja)
    print(f"{syvyys:6d} {minimax_solmut(peli.alku(), syvyys):8d}"
          f" {solmut[0]:14d} {solmut[1]:11d} {solmut[2]:15d}")
# @loppu mittaus


# @alku ottelu
def hakija(syvyys: int) -> Callable[[NeljaTila], int]:
    return lambda tila: paras_siirto(peli, tila, syvyys, nelja_arvio,
                                     lupaavin_ensin)


rng = random.Random(1)


def satunnainen(tila: NeljaTila) -> int:
    return rng.choice(peli.siirrot(tila))


print("syvyys  voitot  tasapelit  tappiot  (60 peliä satunnaista vastaan)")
for syvyys in (1, 2, 4):
    tulokset = [pelaa(peli, {1: hakija(syvyys), -1: satunnainen})
                for _ in range(30)]
    tulokset += [-pelaa(peli, {1: satunnainen, -1: hakija(syvyys)})
                 for _ in range(30)]
    print(f"{syvyys:6d} {tulokset.count(1):7d} {tulokset.count(0):10d}"
          f" {tulokset.count(-1):8d}")
# @loppu ottelu
