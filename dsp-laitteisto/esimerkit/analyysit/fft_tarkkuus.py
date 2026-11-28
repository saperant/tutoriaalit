"""Kiinteän pilkun FFT:n skaalaus, tarkkuus ja rakenteiden resurssit.

Käyttö: python3 analyysit/fft_tarkkuus.py
"""

from __future__ import annotations

import math
import random

import numpy as np

from malli import kertoimet as k
from malli.fft import Skaalaus, fft, jaksot
from malli.kiintea import kvantisoi

Kehys = list[tuple[int, int]]


def kompleksi(x: Kehys) -> np.ndarray:
    return np.array([complex(re, im) for re, im in x])


# @alku sqnr
def sqnr(x: Kehys, bitit: int, skaalaus: Skaalaus) -> float:
    """Signaali-kohinasuhde liukuluku-FFT:hen nähden. Vertailukohta
    lasketaan samoista kvantisoiduista näytteistä, joten ero on
    laskennan virhettä, ei sisääntulon kvantisointia."""
    saatu = kompleksi(fft(x, bitit, skaalaus=skaalaus))
    tarkka = np.fft.fft(kompleksi(x))
    if skaalaus == "puolitus":
        tarkka = tarkka / len(x)
    virhe = saatu - tarkka
    return 10 * math.log10(
        float(np.sum(abs(tarkka) ** 2)) / float(np.sum(abs(virhe) ** 2))
    )
    # @loppu sqnr


def kohina(n: int, bitit: int, rng: random.Random) -> Kehys:
    """Satunnainen kompleksinen kehys, amplitudi 0,7 täydestä."""
    raja = int(0.7 * (1 << (bitit - 1)))
    return [
        (rng.randint(-raja, raja), rng.randint(-raja, raja)) for _ in range(n)
    ]


def kosini(n: int, lokero: float, amplitudi: float, bitit: int) -> Kehys:
    return [
        (
            kvantisoi(
                amplitudi * math.cos(2 * math.pi * lokero * i / n),
                bitit - 1,
                bitit,
            ),
            0,
        )
        for i in range(n)
    ]


# @alku ikkuna
def ikkunoi(x: Kehys) -> Kehys:
    """Kertoo kehyksen Hann-ikkunalla ennen muunnosta. Ikkuna on
    Q1.15-taulukko (laitteistossa ROM), ja tulo pyöristetään takaisin
    näytteen leveyteen: yksi kertoja ja n sanan ROM lisää."""
    n = len(x)
    hann = [
        kvantisoi(0.5 - 0.5 * math.cos(2 * math.pi * i / n), 15, 16)
        for i in range(n)
    ]
    return [
        ((re * w + (1 << 14)) >> 15, (im * w + (1 << 14)) >> 15)
        for (re, im), w in zip(x, hann, strict=True)
    ]
    # @loppu ikkuna


def suhde(a: float, b: float) -> float:
    return 20 * math.log10(max(float(a), 0.5) / float(b))


def main() -> None:
    n, bitit = k.FFT_N, k.FFT_BITIT
    vaiheita = n.bit_length() - 1

    # @alku skaalaus
    x = kosini(n, 5, 0.9, bitit)
    print(f"kosini lokerossa 5, amplitudi 0.9, N = {n}, {bitit} bittiä")
    print("(väärä lokero: virhe yli prosentin huipusta):")
    tarkka = np.fft.fft(kompleksi(x))
    for tapa, selite in (
        ("ei", "ei skaalausta"),
        ("puolitus", "puolitus joka vaiheessa"),
        ("kasvu", "bitti lisää joka vaiheessa"),
    ):
        y = fft(x, bitit, skaalaus=tapa)  # type: ignore[arg-type]
        jako = n if tapa == "puolitus" else 1
        # Lokero on väärin, jos virhe on yli prosentin huipusta.
        huippu = abs(tarkka[5]) / jako
        vaarin = sum(
            abs(complex(*a) - b / jako) > 0.01 * huippu
            for a, b in zip(y, tarkka, strict=True)
        )
        leveys = bitit + vaiheita if tapa == "kasvu" else bitit
        print(
            f"  {selite:27} lokero 5 = {y[5][0]:7}, {leveys} bittiä, "
            f"vääriä {vaarin}"
        )
    # @loppu skaalaus
    print()

    print("SQNR (dB) satunnaiselle kompleksiselle kehykselle:")
    print("bittejä   N = 64             N = 1024")
    print("          puolitus  kasvu    puolitus  kasvu")
    for b in (8, 10, 12, 14, 16, 18, 20):
        rivi = f"{b:7}  "
        for pituus in (64, 1024):
            kehys = kohina(pituus, b, random.Random(1))
            rivi += (
                f"{sqnr(kehys, b, 'puolitus'):9.1f}"
                f"{sqnr(kehys, b, 'kasvu'):7.1f}   "
            )
        print(rivi.rstrip())
    print()

    # Lokeroiden väliin osuva kosini: vuoto 14,5 lokeron päässä.
    x = kosini(n, 5.5, 0.9, bitit)
    print("kosini lokeroiden 5 ja 6 välissä, vuoto lokeroon 20:")
    for nimi, kehys in (("suorakaide", x), ("Hann", ikkunoi(x))):
        kiintea = abs(kompleksi(fft(kehys, bitit)))
        liuku = abs(np.fft.fft(kompleksi(kehys))) / n
        print(
            f"  {nimi:10} kiinteä {suhde(kiintea[20], kiintea[5]):6.1f} dB, "
            f"liukuluku {suhde(liuku[20], liuku[5]):6.1f} dB"
        )
    print()

    # @alku rakenteet
    print(
        "rakenteet:      N  kertojia  muistia  jaksoja/kehys  näytteitä/jakso"
    )
    for pituus in (64, 1024, 4096):
        v = pituus.bit_length() - 1
        kesto = sum(jaksot(pituus))
        print(
            f"iteratiivinen {pituus:5} {4:8} {pituus:8} {kesto:13} "
            f"{pituus / kesto:11.3f}"
        )
        print(
            f"liukuhihna    {pituus:5} {4 * (v - 2):8} {pituus - 1:8} "
            f"{pituus:13} {1.0:11.3f}"
        )
    # @loppu rakenteet


if __name__ == "__main__":
    main()
