"""Tyyppisäännöt: minkä levyinen on lausekkeen tulos.

Säännöt ovat samat kuin C-simulaation otsakkeessa yhteinen/luku.hpp,
joten C-malli ja tuotettu RTL katkaisevat arvot samoissa kohdissa.
"""

from __future__ import annotations

from .puu import BITTI, INT, SUURIN_LEVEYS, KaannosVirhe, Tyyppi

VERTAILUT = {"<", "<=", ">", ">=", "==", "!="}


# @alku pienin
def pienin_tyyppi(pienin: int, suurin: int) -> Tyyppi:
    """Kapein tyyppi, johon jokainen välin [pienin, suurin] arvo mahtuu."""
    if pienin >= 0:
        return Tyyppi(max(1, suurin.bit_length()), False)
    bitit = max((~pienin).bit_length(), suurin.bit_length()) + 1
    return Tyyppi(bitit, True)
# @loppu pienin


def yhteinen(a: Tyyppi, b: Tyyppi) -> Tyyppi:
    """Tyyppi, johon molempien operandien kaikki arvot mahtuvat."""
    etumerkki = a.etumerkki or b.etumerkki
    leveys = max(a.leveys + (etumerkki and not a.etumerkki),
                 b.leveys + (etumerkki and not b.etumerkki))
    return Tyyppi(leveys, etumerkki)


# @alku saannot
def tulostyyppi(laji: str, a: Tyyppi, b: Tyyppi, rivi: int = 0) -> Tyyppi:
    """Binäärioperaation tuloksen tyyppi operandien tyypeistä."""
    if laji in VERTAILUT:
        return BITTI
    if a.c and b.c:                     # C:n sääntö: int (+) int on int
        return a
    if laji in ("<<", ">>"):            # siirto säilyttää vasemman tyypin
        return a
    if laji in ("&", "|", "^"):
        tulos = yhteinen(a, b)
    else:                               # + - *: tulos ei koskaan vuoda
        if laji == "+":
            vali = (a.pienin + b.pienin, a.suurin + b.suurin)
        elif laji == "-":
            vali = (a.pienin - b.suurin, a.suurin - b.pienin)
        else:
            tulot = [x * y for x in (a.pienin, a.suurin)
                     for y in (b.pienin, b.suurin)]
            vali = (min(tulot), max(tulot))
        tulos = pienin_tyyppi(*vali)
    if tulos.leveys > SUURIN_LEVEYS:
        raise KaannosVirhe(rivi, f"tuloksen leveys {tulos.leveys} ylittää "
                           f"{SUURIN_LEVEYS} bittiä: lisää muunnos")
    return tulos
# @loppu saannot


def vastaluku(a: Tyyppi) -> Tyyppi:
    """Unaarisen miinuksen tyyppi: -(-128) = 128 vaatii yhden bitin lisää."""
    return a if a.c else pienin_tyyppi(-a.suurin, -a.pienin)


def bitteja(arvo: int, etumerkki: bool) -> int:
    """Vakion vaatima leveys (etumerkillisenä yksi bitti enemmän)."""
    return pienin_tyyppi(min(arvo, -1) if etumerkki else arvo,
                         max(arvo, 0)).leveys


__all__ = ["BITTI", "INT", "VERTAILUT", "bitteja", "pienin_tyyppi",
           "tulostyyppi", "vastaluku", "yhteinen"]
