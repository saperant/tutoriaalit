"""Bittitarkan mallin omat testit. Malli on RTL:n referenssi, joten sen
on oltava itse oikein: verrataan liukulukulaskentaan ja tunnettuihin
ominaisuuksiin. Ajo: pytest testit/
"""

from __future__ import annotations

import math
import random

import numpy as np
import pytest

from malli import ddc as d
from malli import fft as f
from malli import kertoimet as k
from malli.cordic import ROTAATIO, VEKTORI, cordic, nco
from malli.kiintea import alue, kierra, kvantisoi, pyorista, saturoi, ulostulo
from malli.suotimet import biquad, cic, desimoi, fir


# @alku perus
@pytest.mark.parametrize(
    ("arvo", "odotettu"),
    [(5, 1), (6, 2), (-5, -1), (-6, -1), (-7, -2), (2, 1), (-2, 0)],
)
def test_pyoristys_puolikkaat_ylos(arvo: int, odotettu: int) -> None:
    """Siirto 2: arvo/4 pyöristettynä lähimpään, puolikkaat ylöspäin."""
    assert pyorista(arvo, 2) == odotettu


def test_saturaatio_ja_kierto() -> None:
    assert saturoi(2048, 12) == 2047
    assert saturoi(-3000, 12) == -2048
    assert kierra(2048, 12) == -2048
    assert kierra(-2049, 12) == 2047


def test_ulostulo_rajat() -> None:
    """Q2.26 -> Q1.11: täysi positiivinen ylitys saturoituu."""
    assert ulostulo(1 << 26, 15, 12) == 2047
    assert ulostulo(-(1 << 26), 15, 12) == -2048
    assert ulostulo(1 << 26, 15, 12, saturaatio=False) == -2048
    # @loppu perus


# @alku fir
def test_fir_vastaa_liukulukua() -> None:
    """Ilman saturaatiota virhe on enintään puoli LSB:tä."""
    rng = random.Random(3)
    x = [rng.randint(-1500, 1500) for _ in range(2000)]
    y = fir(x, k.FIR, k.KERROIN_MURTO, k.DATA_BITIT)
    tarkka = np.convolve(x, np.array(k.FIR) / (1 << k.KERROIN_MURTO))
    assert np.max(np.abs(np.array(y) - tarkka[: len(x)])) <= 0.5


def test_desimointi_valitsee_joka_neljannen() -> None:
    rng = random.Random(4)
    x = [rng.randint(-2048, 2047) for _ in range(400)]
    suora = fir(x, k.POLYFAASI, k.KERROIN_MURTO, k.DATA_BITIT)
    assert (
        desimoi(x, k.POLYFAASI, 4, k.KERROIN_MURTO, k.DATA_BITIT)
        == (suora[0::4])
    )
    # @loppu fir


# @alku kuollut
def test_biquad_kuollut_alue() -> None:
    """Askelvaste asettuu lähelle sisääntulon tasoa (DC-vahvistus 1).
    Takaisinkytkentä pyöristää joka näytteellä, joten tasapainoon jää
    virhe, jonka raja on 0.5 / (1 + a1 + a2) LSB."""
    *_, a1, a2 = k.SOS[0]
    raja = 0.5 * (1 << k.IIR_MURTO) / ((1 << k.IIR_MURTO) + a1 + a2)
    y = biquad([10000] * 400, k.SOS[0], k.IIR_MURTO, k.IIR_BITIT)
    assert 0 < abs(y[-1] - 10000) <= raja
    # @loppu kuollut


# @alku cic
def test_cic_kierto_ei_muuta_tulosta() -> None:
    rng = random.Random(5)
    x = [rng.randint(-2048, 2047) for _ in range(2000)]
    args = (k.CIC_ASTEET, k.CIC_DESIMOINTI, k.CIC_SISAINEN, k.CIC_ULOS)
    assert cic(x, *args, kierto=True) == cic(x, *args, kierto=False)


def test_cic_dc_vahvistus() -> None:
    """Vahvistus R**N = 512 eli 9 bittiä; ulostulosta pudotetaan 5."""
    y = cic(
        [1000] * 200,
        k.CIC_ASTEET,
        k.CIC_DESIMOINTI,
        k.CIC_SISAINEN,
        k.CIC_ULOS,
    )
    assert y[-1] == 1000 * 512 >> 5
    # @loppu cic


# @alku cordic
def test_cordic_rotaatio() -> None:
    x0 = round((1 << 15) / k.cordic_vahvistus())
    for asteet in range(-180, 180, 7):
        z = round(asteet / 360 * (1 << 16))
        x, y, _ = cordic(ROTAATIO, x0, 0, z)
        t = math.radians(asteet)
        assert abs(x / (1 << 17) - math.cos(t)) < 2e-4
        assert abs(y / (1 << 17) - math.sin(t)) < 2e-4


def test_cordic_vektori_antaa_atan2() -> None:
    for x, y in [(1000, 2000), (-30000, 5), (-7, -20000), (32767, -32768)]:
        _, yo, z = cordic(VEKTORI, x, y, 0)
        kulma = math.atan2(y, x) / (2 * math.pi) * (1 << k.CORDIC_ZW)
        ero = (z - kulma + (1 << 17)) % (1 << 18) - (1 << 17)
        assert abs(ero) < 20
        assert abs(yo) < 64  # vektori päätyy x-akselille
        # @loppu cordic


def test_nco_taulukko_ja_jakso() -> None:
    taulukko = k.nco_taulukko()
    assert taulukko == sorted(taulukko)  # kasvava neljännes
    assert max(taulukko) <= alue(k.NCO_BITIT)[1]
    y = nco(1 << (k.NCO_VAIHE - 4), 32)  # jakso 16 näytettä
    assert y[:16] == y[16:]
    assert y[:8] == [-v for v in y[8:16]]


def test_kvantisointi() -> None:
    assert kvantisoi(0.5, 15, 16) == 16384
    assert kvantisoi(1.0, 15, 16) == 32767  # +1 ei mahdu Q1.15:een
    assert kvantisoi(-1.0, 15, 16) == -32768


# @alku ketju
def test_kosini_on_neljanneksen_edella() -> None:
    """Vaiheakun alkuarvo 2**(P-2) siirtää siniä neljännesjakson."""
    sana = 1 << (k.NCO_VAIHE - 6)  # jakso 64 näytettä
    sini = nco(sana, 80)
    kosini = nco(sana, 64, alku=1 << (k.NCO_VAIHE - 2))
    assert kosini == sini[16:]


def test_ddc_siirtaa_kantoaallon_nollataajuudelle() -> None:
    """Puhdas kantoaalto oskillaattorin taajuudella tuottaa vakion:
    amplitudi säilyy (sekoitin -6 dB, kanavasuodin +6 dB) ja kulma on
    kantoaallon vaihe."""
    huippu = (1 << (k.DATA_BITIT - 1)) - 1
    w = 2 * math.pi * d.KANTOAALTO / d.JAKSO
    x = [round(0.5 * huippu * math.cos(w * n + 0.7)) for n in range(1024)]
    ulos = d.ddc(x, d.TAAJUUSSANA)
    assert len(ulos) == 1024 // 16
    for i, q in ulos[8:]:  # suotimien asettumisen jälkeen
        z = complex(i, q) / (1 << (k.DDC_ULOS - 1))
        assert abs(z) == pytest.approx(0.5, abs=0.002)
        assert math.atan2(z.imag, z.real) == pytest.approx(0.7, abs=0.01)


def test_ddc_palauttaa_verhokayran() -> None:
    """Testisignaalin AM-verhokäyrä saadaan ulostulon itseisarvosta.
    Viive on 61,5 sisääntulon näytettä: kanavasuodin 7 x 8, CIC 10,5,
    integraattorien rekisterit 2, ja CIC antaa näytteen jaksonsa
    viimeisellä näytteellä (-7)."""
    v = d.vaiheet(d.testisignaali(2 * d.JAKSO), d.TAAJUUSSANA)
    viive = 7 * 8 + 10.5 + 2 - 7
    for m, (i, q) in enumerate(v.ulos[256:], start=256):
        t = 16 * m - viive
        verho = 0.2 * (1 + 0.5 * math.cos(2 * math.pi * 4 * t / d.JAKSO))
        assert math.hypot(i, q) / (1 << 15) == pytest.approx(verho, abs=0.004)


def test_ddc_on_vaiheidensa_yhdistelma() -> None:
    x = d.testisignaali(512)
    v = d.vaiheet(x, d.TAAJUUSSANA)
    assert (len(v.sekoitettu), len(v.cic), len(v.ulos)) == (512, 64, 32)
    assert d.ddc(x, d.TAAJUUSSANA) == v.ulos
    # @loppu ketju


# @alku fft
def kehys(n: int, bitit: int, siemen: int) -> list[tuple[int, int]]:
    rng = random.Random(siemen)
    ala, yla = alue(bitit)
    return [(rng.randint(ala, yla), rng.randint(ala, yla)) for _ in range(n)]


def test_bittikaanto() -> None:
    assert [f.kaanna_bitit(i, 3) for i in range(8)] == [
        0,
        4,
        2,
        6,
        1,
        5,
        3,
        7,
    ]
    assert all(
        f.kaanna_bitit(f.kaanna_bitit(i, 6), 6) == i for i in range(64)
    )


@pytest.mark.parametrize("n", [8, 64, 256])
def test_fft_vastaa_liukulukua(n: int) -> None:
    """Puolittava FFT on DFT / n; virhe on muutama LSB lokeroa kohden."""
    x = kehys(n, k.FFT_BITIT, n)
    oikea = np.fft.fft([complex(re, im) for re, im in x]) / n
    saatu = np.array([complex(re, im) for re, im in f.fft(x)])
    assert np.max(np.abs(saatu - oikea)) < 2 + n.bit_length() / 2


def test_fft_kasvava_leveys_ei_skaalaa() -> None:
    """Bitti lisää joka vaiheessa: impulssi antaa tasaisen spektrin
    täydellä amplitudilla eikä mikään vuoda yli."""
    huippu = (1 << (k.FFT_BITIT - 1)) - 1
    x = [(huippu, 0)] + [(0, 0)] * 63
    assert f.fft(x, skaalaus="kasvu") == [(huippu, 0)] * 64
    vakio = [(huippu, 0)] * 64
    # Kerroin 1,0 ei mahdu Q1.15:een (32767 / 32768), joten jokainen
    # vaihe vaimentaa hieman: kuuden vaiheen jälkeen noin 0,01 %.
    re, im = f.fft(vakio, skaalaus="kasvu")[0]
    assert im == 0
    assert re == pytest.approx(64 * huippu, rel=1e-4)
    assert re < 64 * huippu
    assert f.fft(vakio, skaalaus="puolitus")[0] == (huippu, 0)


def test_fft_ilman_skaalausta_vuotaa_yli() -> None:
    huippu = (1 << (k.FFT_BITIT - 1)) - 1
    vakio = [(huippu, 0)] * 64
    assert f.fft(vakio, skaalaus="ei")[0] != (huippu, 0)


def test_fft_jaksot() -> None:
    assert f.jaksot(64) == (64, 6 * 68 + 1, 64)
    assert sum(f.jaksot(1024)) == 12329
    # @loppu fft
