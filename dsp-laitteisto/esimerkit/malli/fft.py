"""Kiinteän pilkun FFT:n bittitarkka malli: radix-2, paikallaan
laskeva, aikatason desimointi (DIT).

Näytteet kirjoitetaan muistiin bittikäänteiseen järjestykseen, minkä
jälkeen log2(n) vaihetta perhosia tuottaa spektrin luonnollisessa
järjestyksessä. Skaalaustapa valitaan parametrilla:

  "puolitus"  jokainen vaihe jakaa kahdella; leveys pysyy, tulos on
              DFT / n. Tämä on RTL:n (rtl/fft_iter.sv) tapa.
  "kasvu"     leveys kasvaa bitin vaiheessa; tulos on DFT skaalaamatta.
  "ei"        ei skaalausta eikä lisäbittejä: ylivuoto kiertää.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Literal

from malli import kertoimet as k
from malli.kiintea import ulostulo

Skaalaus = Literal["puolitus", "kasvu", "ei"]


# @alku kaanto
def kaanna_bitit(i: int, bitit: int) -> int:
    """Indeksin bitit käänteisessä järjestyksessä: 0b000110 -> 0b011000."""
    tulos = 0
    for _ in range(bitit):
        tulos = (tulos << 1) | (i & 1)
        i >>= 1
    return tulos
    # @loppu kaanto


# @alku perhonen
def perhonen(
    a: tuple[int, int],
    b: tuple[int, int],
    w: tuple[int, int],
    murto: int,
    siirto: int,
    bitit: int,
    saturaatio: bool = True,
) -> tuple[tuple[int, int], tuple[int, int]]:
    """Radix-2-perhonen: a' = a + w b ja b' = a - w b.

    Tulo w b on Q2-muodossa (murto murtobittiä kertoimesta), joten a
    siirretään samaan muotoon ennen summaa. siirto pudottaa kertoimen
    murtobitit ja skaalauksen bitit kerralla; pyöristys ja rajaus ovat
    samat kuin suotimissa (ulostulo)."""
    tr = b[0] * w[0] - b[1] * w[1]
    ti = b[0] * w[1] + b[1] * w[0]
    ar, ai = a[0] << murto, a[1] << murto

    def kavenna(v: int) -> int:
        return ulostulo(v, siirto, bitit, saturaatio=saturaatio)

    return (
        (kavenna(ar + tr), kavenna(ai + ti)),
        (kavenna(ar - tr), kavenna(ai - ti)),
    )
    # @loppu perhonen


# @alku fft
def fft(
    x: Sequence[tuple[int, int]],
    bitit: int = k.FFT_BITIT,
    kerroinbitit: int = k.FFT_KERROIN,
    skaalaus: Skaalaus = "puolitus",
) -> list[tuple[int, int]]:
    """len(x)-pisteinen FFT näytteille (re, im). Pituus on kahden
    potenssi."""
    n = len(x)
    vaiheita = n.bit_length() - 1
    w = k.fft_kertoimet(n, kerroinbitit)
    murto = kerroinbitit - 1
    muisti = [(0, 0)] * n
    for i, nayte in enumerate(x):  # lataus bittikäänteisesti
        muisti[kaanna_bitit(i, vaiheita)] = nayte
    for s in range(vaiheita):
        puoli = 1 << s
        if skaalaus == "puolitus":
            siirto, leveys = murto + 1, bitit
        elif skaalaus == "kasvu":
            siirto, leveys = murto, bitit + s + 1
        else:
            siirto, leveys = murto, bitit
        for alku in range(0, n, 2 * puoli):
            for j in range(puoli):
                ia, ib = alku + j, alku + j + puoli
                muisti[ia], muisti[ib] = perhonen(
                    muisti[ia],
                    muisti[ib],
                    w[j << (vaiheita - 1 - s)],
                    murto,
                    siirto,
                    leveys,
                    saturaatio=skaalaus != "ei",
                )
    return muisti
    # @loppu fft


# @alku jaksot
VIIVE = 4  # perhosen liukuhihna: luku, tulot, summat, kirjoitus


def jaksot(n: int = k.FFT_N) -> tuple[int, int, int]:
    """Iteratiivisen RTL:n kellojaksot kehystä kohden: lataus, laskenta
    ja purku. Perhonen vie kaksi jaksoa (yksi muistin lukuportti), ja
    vaiheiden välissä odotetaan liukuhihnan tyhjeneminen. Laskennan
    viimeinen jakso hakee ensimmäisen lokeron muistista."""
    vaiheita = n.bit_length() - 1
    return n, vaiheita * (n + VIIVE) + 1, n
    # @loppu jaksot
