"""Digitaalisen alasmuunninketjun (DDC) bittitarkka malli.

Ketju kootaan muiden lukujen lohkoista: kaksi oskillaattoria (kosini
ja sini), sekoitin, kaksi CIC-desimaattoria ja kaksi desimoivaa
kanavasuodinta. Jokainen vaihe on sama funktio, johon lohkon oma
RTL-testi vertaa, joten ketjun malli on vaiheiden yhdistelmä.
"""

from __future__ import annotations

import math
import random
from collections.abc import Sequence
from dataclasses import dataclass

from malli import kertoimet as k
from malli.cordic import nco
from malli.kiintea import saturoi, ulostulo
from malli.suotimet import cic, desimoi


# @alku sekoitin
def sekoitin(
    x: Sequence[int], taajuussana: int
) -> tuple[list[int], list[int]]:
    """Kertoo näytteet kompleksisella oskillaattorilla exp(-j w n):
    I = x cos, Q = -x sin. Tulo Q2.22 pyöristetään takaisin Q1.11:een."""
    n = len(x)
    kosini = nco(taajuussana, n, alku=1 << (k.NCO_VAIHE - 2))
    sini = nco(taajuussana, n)
    siirto = k.NCO_BITIT - 1
    i = [
        ulostulo(a * c, siirto, k.DATA_BITIT)
        for a, c in zip(x, kosini, strict=True)
    ]
    q = [
        ulostulo(-a * s, siirto, k.DATA_BITIT)
        for a, s in zip(x, sini, strict=True)
    ]
    return i, q
    # @loppu sekoitin


# @alku ketju
@dataclass(frozen=True)
class Vaiheet:
    """Ketjun välitulokset: jokainen on lista (I, Q)-pareja omalla
    näytetaajuudellaan."""

    sekoitettu: list[tuple[int, int]]  # fs, Q1.11
    cic: list[tuple[int, int]]  # fs / 8, Q1.15
    ulos: list[tuple[int, int]]  # fs / 16, Q1.15


def haara(x: Sequence[int]) -> tuple[list[int], list[int]]:
    """Yksi haara (I tai Q) sekoittimen jälkeen: CIC ja kanavasuodin."""
    c = cic(x, k.CIC_ASTEET, k.CIC_DESIMOINTI, k.CIC_SISAINEN, k.CIC_ULOS)
    y = desimoi(c, k.KANAVA, k.KANAVA_DESIMOINTI, k.KANAVA_MURTO, k.DDC_ULOS)
    return c, y


def vaiheet(x: Sequence[int], taajuussana: int) -> Vaiheet:
    i, q = sekoitin(x, taajuussana)
    ci, yi = haara(i)
    cq, yq = haara(q)
    return Vaiheet(
        list(zip(i, q, strict=True)),
        list(zip(ci, cq, strict=True)),
        list(zip(yi, yq, strict=True)),
    )


def ddc(x: Sequence[int], taajuussana: int) -> list[tuple[int, int]]:
    """Koko ketju: reaaliset näytteet sisään, (I, Q) ulos 16 kertaa
    pienemmällä näytetaajuudella."""
    return vaiheet(x, taajuussana).ulos
    # @loppu ketju


# @alku signaali
JAKSO = 4096  # testisignaalin taajuudet ovat fs / JAKSO:n monikertoja
KANTOAALTO = 832  # 13/64 fs: haluttu asema
MODULOIVA = 4  # fs / 1024: amplitudimodulaation taajuus
VIEREINEN = KANTOAALTO + 225  # naapurikanava, 0,055 fs ylempänä
LASKOSTUVA = KANTOAALTO + 512 + 49  # fs / 8:n päässä + 0,012 fs
TAAJUUSSANA = KANTOAALTO * (1 << k.NCO_VAIHE) // JAKSO


def testisignaali(n: int, siemen: int = 1) -> list[int]:
    """Antennisignaali Q1.11: haluttu AM-lähete (kantoaalto 0,2,
    modulaatiosyvyys 0,5), voimakas naapurikanava (0,4), häiritsijä
    CIC:n laskostuvalla kaistalla (0,15) ja kohinaa (hajonta 0,002)."""
    rng = random.Random(siemen)
    huippu = (1 << (k.DATA_BITIT - 1)) - 1
    w = 2 * math.pi / JAKSO
    x = []
    for i in range(n):
        verho = 0.2 * (1 + 0.5 * math.cos(w * MODULOIVA * i))
        v = verho * math.cos(w * KANTOAALTO * i + 0.7)
        v += 0.4 * math.cos(w * VIEREINEN * i + 1.9)
        v += 0.15 * math.cos(w * LASKOSTUVA * i + 0.3)
        v += rng.gauss(0.0, 0.002)
        x.append(saturoi(math.floor(v * huippu + 0.5), k.DATA_BITIT))
    return x
    # @loppu signaali
