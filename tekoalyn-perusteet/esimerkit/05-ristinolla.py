"""Minimax ja alfa–beeta-karsinta: ristinollan koko pelipuu."""

import sys
from collections.abc import Sequence
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "kirjasto"))
from pelit import (  # noqa: E402
    Laskuri,
    Ristinolla,
    RistinollaTila,
    alfabeeta,
    minimax,
    paras_siirto,
    pelaa,
)

peli = Ristinolla()


# @alku jarjestys
def keskusta_ensin(_tila: RistinollaTila,
                   siirrot: Sequence[int]) -> Sequence[int]:
    """Keskiruutu, sitten kulmat, viimeiseksi reunat."""
    return sorted(siirrot, key=lambda i: (i != 4, i % 2 == 1))
# @loppu jarjestys


# @alku puu
laskuri = Laskuri()
arvo = minimax(peli, peli.alku(), laskuri)
print(f"minimax:              arvo {arvo:+.0f}, solmuja {laskuri.solmuja}")

laskuri = Laskuri()
arvo = alfabeeta(peli, peli.alku(), laskuri)
print(f"alfa–beeta:           arvo {arvo:+.0f}, solmuja {laskuri.solmuja}")

laskuri = Laskuri()
arvo = alfabeeta(peli, peli.alku(), laskuri, jarjesta=keskusta_ensin)
print(f"alfa–beeta, järjestys: arvo {arvo:+.0f}, solmuja {laskuri.solmuja}")
# @loppu puu


# @alku ottelu
def tietokone(tila: RistinollaTila) -> int:
    return paras_siirto(peli, tila, syvyys=9, jarjesta=keskusta_ensin)


def ensimmainen_vapaa(tila: RistinollaTila) -> int:
    return peli.siirrot(tila)[0]


print("haku vastaan haku:", pelaa(peli, {1: tietokone, -1: tietokone}))
print("haku vastaan ensimmäinen vapaa ruutu:",
      pelaa(peli, {1: tietokone, -1: ensimmainen_vapaa}))
print("ensimmäinen vapaa ruutu vastaan haku:",
      pelaa(peli, {1: ensimmainen_vapaa, -1: tietokone}))
# @loppu ottelu
