"""Alasmuunninketjun suunnitelma lukuina: kanavasuotimen kertoimet,
taajuussuunnitelma, vahvistus- ja leveysbudjetti sekä tasot ketjun
jokaisen vaiheen jälkeen bittitarkasta mallista mitattuina.

Käyttö: python3 analyysit/ddc.py
"""

from __future__ import annotations

import cmath
import math
import sys

import numpy as np
from scipy import signal

from analyysit.cic import kompensaattori, vaste
from malli import ddc as m
from malli import kertoimet as k
from malli.kiintea import kvantisoi

R = k.CIC_DESIMOINTI
N = k.CIC_ASTEET


# @alku kanava
def kanavasuodin() -> list[int]:
    """Kanavasuodin CIC:n ulostulon näytetaajuudella fs1: päästökaista
    0,125 fs1:ään, estokaista 0,375 fs1:stä (se laskostuu kahdella
    desimoitaessa päästökaistalle). Konvoluutio kompensaattorin kanssa
    yhdistää kaksi suodinta yhdeksi; kertoimet skaalataan niin, että
    tasavirtavahvistus on 2."""
    h = signal.remez(13, [0, 0.125, 0.375, 0.5], [1, 0], weight=[1, 10], fs=1)
    h = np.convolve(h, kompensaattori(N, R, f0=0.125))
    h = 2 * h / h.sum()
    return [kvantisoi(float(v), k.KANAVA_MURTO, k.KERROIN_BITIT) for v in h]
    # @loppu kanava


def kanavan_vaste(f1: float) -> float:
    """|H| taajuudella f1 (fs1:n osina), tasavirtavahvistus 1."""
    z = cmath.exp(-2j * math.pi * f1)
    return abs(sum(c * z**i for i, c in enumerate(k.KANAVA))) / sum(k.KANAVA)


def db(a: float) -> float:
    return 20 * math.log10(max(a, 1e-9))


# @alku suunnitelma
def reitti(siirtyma: float) -> tuple[float, float, float, float]:
    """Mihin sekoituksen jälkeinen taajuus (fs:n osina) päätyy: CIC:n
    vaimennus, taajuus desimoinnin jälkeen (fs1:n osina, laskostettuna
    välille -0,5..0,5), kanavasuotimen vaimennus ja summa desibeleinä."""
    cic_db = db(vaste(abs(siirtyma), N, R))
    f1 = (siirtyma * R + 0.5) % 1.0 - 0.5
    kanava_db = db(kanavan_vaste(abs(f1)))
    return cic_db, f1, kanava_db, cic_db + kanava_db
    # @loppu suunnitelma


def tasot(signaali: np.ndarray, lokerot: list[int]) -> list[float]:
    """Lokeroiden tasot dBFS, kun täyden asteikon amplitudi on 1."""
    s = np.fft.fft(signaali) / len(signaali)
    return [db(abs(s[b % len(signaali)])) for b in lokerot]


def main() -> int:
    q = kanavasuodin()
    print(f"kanavasuodin: {len(q)} kerrointa Q2.{k.KANAVA_MURTO}:")
    print("  " + " ".join(str(c) for c in q[: len(q) // 2 + 1]) + " ...")
    print(
        f"  summa {sum(q)} = {sum(q) / (1 << k.KANAVA_MURTO):.4f}, "
        f"itseisarvojen summa {sum(abs(c) for c in q)}"
    )
    if q != k.KANAVA:
        print("VIRHE: kertoimet poikkeavat malli/kertoimet.py:n luvuista")
        return 1
    pk = [
        db(kanavan_vaste(i / 800) * vaste(i / 800 / R, N, R))
        for i in range(101)
    ]
    ek = max(db(kanavan_vaste(0.375 + i / 800)) for i in range(101))
    print(
        f"  päästökaista CIC:n kanssa {min(pk):+.2f}..{max(pk):+.2f} dB, "
        f"estokaista enintään {ek:.0f} dB"
    )
    print()

    # @alku taulukko
    f0 = m.KANTOAALTO / m.JAKSO
    print(f"taajuussuunnitelma, oskillaattori {f0:.4f} fs (fs1 = fs / {R}):")
    print("signaali        sekoitettuna    CIC   laskostuu  kanava  yhteensä")
    for nimi, f in (
        ("kaistan reuna", 0.125 / R),
        ("naapurikanava", (m.VIEREINEN - m.KANTOAALTO) / m.JAKSO),
        ("laskostuva", (m.LASKOSTUVA - m.KANTOAALTO) / m.JAKSO),
        ("peilikuva", -2 * f0),
    ):
        cic_db, f1, kanava_db, yht = reitti(f)
        yht = round(yht, 1) + 0.0  # ei tulosteta -0.0:aa
        print(
            f"{nimi:15} {f:+8.4f} fs {cic_db:+6.1f} {f1:+7.3f} fs1 "
            f"{kanava_db:+6.1f} {yht:+7.1f} dB"
        )
    # @loppu taulukko
    print()

    sisainen = (
        k.DDC_ULOS + k.KERROIN_BITIT + math.ceil(math.log2(len(k.KANAVA)))
    )
    print("leveydet ja vahvistus:")
    print("vaihe         sisään  sisäinen  ulos  vahvistus")
    print(
        f"sekoitin       {k.DATA_BITIT:5} {2 * k.DATA_BITIT:9} "
        f"{k.DATA_BITIT:5}   -6.0 dB (puolet summataajuudelle)"
    )
    print(
        f"CIC            {k.CIC_SISAAN:5} {k.CIC_SISAINEN:9} {k.CIC_ULOS:5}"
        f"    0.0 dB (kasvu {R**N} = 2**9)"
    )
    print(
        f"kanavasuodin   {k.DDC_ULOS:5} {sisainen:9} {k.DDC_ULOS:5}"
        f"   +{db(sum(k.KANAVA) / (1 << k.KANAVA_MURTO)):.1f} dB"
        " (kertoimien summa 2)"
    )
    print()

    # @alku mittaus
    # Tasot mallin välituloksista. Jälkimmäinen jakso on asettunut.
    x = m.testisignaali(2 * m.JAKSO)
    v = m.vaiheet(x, m.TAAJUUSSANA)
    kanto, vier, lask = m.KANTOAALTO, m.VIEREINEN, m.LASKOSTUVA
    huippu = 1 << (k.DATA_BITIT - 1)

    def osa(parit: list[tuple[int, int]], skaala: int) -> np.ndarray:
        puoli = parit[len(parit) // 2 :]
        return np.array([complex(i, q) for i, q in puoli]) / skaala

    print("tasot vaiheittain (dBFS):   kantoaalto  naapuri  laskostuva")
    tulo = np.array(x[m.JAKSO :]) / huippu  # reaalinen: 2 |X[k]|
    alussa = [t + 6.02 for t in tasot(tulo, [kanto, vier, lask])]
    rivit = [("sisääntulo", alussa)]
    erot = [0, vier - kanto, lask - kanto]
    rivit += [
        ("sekoitin", tasot(osa(v.sekoitettu, huippu), erot)),
        ("CIC", tasot(osa(v.cic, 1 << 15), erot)),
        ("kanavasuodin", tasot(osa(v.ulos, 1 << 15), erot)),
    ]
    for nimi, t in rivit:
        print(f"  {nimi:24} {t[0]:9.1f} {t[1]:8.1f} {t[2]:11.1f}")
    # @loppu mittaus
    print()

    kertoimia = len(k.KANAVA)
    vali = R * k.KANAVA_DESIMOINTI
    print(
        f"kanavasuodin: {kertoimia} tuloa ulostuloa kohden, ulostulo joka "
        f"{vali}. jakso"
    )
    print(
        "kertojia: sekoitin 2 + kanavasuotimet 2 x 1 = 4 "
        f"(rinnakkaisina 2 + 2 x {math.ceil(kertoimia / 2)} = "
        f"{2 + 2 * math.ceil(kertoimia / 2)})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
