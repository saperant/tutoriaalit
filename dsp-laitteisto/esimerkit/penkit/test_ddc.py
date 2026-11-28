"""Alasmuunninketjun cocotb-testi: koko ketjun ulostulo (I ja Q)
verrataan bittitarkkaan malliin. Testisignaalissa on haluttu asema,
naapurikanava, laskostuva häiritsijä ja kohinaa; tasot mitataan RTL:n
ulostulosta."""

from __future__ import annotations

from typing import Any

import cocotb
import numpy as np
from cocotb.triggers import RisingEdge

from malli import ddc as m
from malli import kertoimet as k
from malli.kiintea import alue
from virta import Ajuri, Vastaanottaja, aloita, generaattori, raportti, vertaa

DESIMOINTI = k.CIC_DESIMOINTI * k.KANAVA_DESIMOINTI


async def aja(
    dut: Any, nimi: str, x: list[int], taajuussana: int
) -> list[tuple[int, ...]]:
    """Syöttää x:n satunnaisin tauoin ja vastapaineella ja vertaa
    jokaisen (I, Q)-parin malliin."""
    dut.taajuussana.value = taajuussana
    await aloita(dut)
    rng = generaattori(nimi)
    odotettu = m.ddc(x, taajuussana)
    cocotb.start_soon(Ajuri(dut, ["s_data"], rng).laheta([(v,) for v in x]))
    saatu = await Vastaanottaja(dut, ["m_i", "m_q"], rng).keraa(
        len(odotettu), raja=8 * len(x) + 400
    )
    vertaa(nimi, saatu, odotettu)
    return saatu


# @alku asema
def taso(spektri: Any, lokero: int) -> float:
    return float(20 * np.log10(abs(spektri[lokero]) + 1e-12))


@cocotb.test()
async def asema(dut: Any) -> None:
    """Viritys halutulle asemalle: kantoaalto päätyy nollataajuudelle
    ja sivukaistat sen viereen; häiritsijät vaimenevat."""
    x = m.testisignaali(2 * m.JAKSO)
    saatu = await aja(dut, "asema", x, m.TAAJUUSSANA)
    # Jälkimmäinen jakso: suotimet ovat asettuneet. Lokero b vastaa
    # taajuutta b fs / JAKSO, koska ikkunassa on JAKSO / 16 näytettä.
    n = m.JAKSO // DESIMOINTI
    u = np.array([complex(i, q) for i, q in saatu[n:]]) / (1 << 15)
    s = np.fft.fft(u) / n
    raportti(
        f"  kantoaalto {taso(s, 0):.1f} dBFS, sivukaistat "
        f"{taso(s, m.MODULOIVA):.1f} ja {taso(s, -m.MODULOIVA):.1f} dBFS"
    )
    viereinen = (m.VIEREINEN - m.KANTOAALTO) % n
    laskostuva = (m.LASKOSTUVA - m.KANTOAALTO) % n
    raportti(
        f"  naapurikanavan jäännös {taso(s, viereinen):.0f} dBFS, "
        f"laskostunut häiritsijä {taso(s, laskostuva):.0f} dBFS"
    )
    # @loppu asema


# @alku nopeus
@cocotb.test()
async def taysi_nopeus(dut: Any) -> None:
    """Näyte joka kellojaksolla eikä vastapainetta ulostulossa: ketjun
    on otettava jokainen näyte vastaan odottamatta."""
    x = m.testisignaali(m.JAKSO, siemen=2)
    odotettu = m.ddc(x, m.TAAJUUSSANA)
    dut.taajuussana.value = m.TAAJUUSSANA
    await aloita(dut)
    dut.m_ready.value = 1
    while not dut.s_ready.value:  # oskillaattorin liukuhihna täyttyy
        await RisingEdge(dut.clk)
    saatu: list[tuple[int, int]] = []
    odotukset = 0
    for nayte in [*x, *([0] * 64)]:  # lopun nollat tyhjentävät ketjun
        dut.s_valid.value = 1
        dut.s_data.value = nayte & ((1 << k.DATA_BITIT) - 1)
        await RisingEdge(dut.clk)
        odotukset += not dut.s_ready.value
        if dut.m_valid.value:
            saatu.append(
                (dut.m_i.value.to_signed(), dut.m_q.value.to_signed())
            )
    vertaa(
        "täysi nopeus",
        saatu[: len(odotettu)],
        odotettu,
        f"{len(x)} jaksoa, odotusjaksoja {odotukset}",
    )
    assert odotukset == 0
    # @loppu nopeus


@cocotb.test()
async def satunnainen(dut: Any) -> None:
    """Täyden alueen satunnaiset näytteet ja satunnainen taajuussana:
    sekoittimen pyöristys ja suotimen saturaatio tulevat käyttöön."""
    rng = generaattori("ddc-data")
    pienin, suurin = alue(k.DATA_BITIT)
    x = [rng.randint(pienin, suurin) for _ in range(3200)]
    await aja(dut, "satunnainen", x, rng.getrandbits(k.NCO_VAIHE))
