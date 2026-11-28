"""FFT:n cocotb-testi: jokainen kehys verrataan bittitarkkaan malliin.
Lisäksi mitataan kehyksen kesto kellojaksoina ja tulos verrataan
liukuluku-FFT:hen."""

from __future__ import annotations

import math
from typing import Any

import cocotb
import numpy as np
from cocotb.triggers import RisingEdge

from malli import kertoimet as k
from malli.fft import fft, jaksot
from malli.kiintea import alue
from virta import Ajuri, Vastaanottaja, aloita, generaattori, raportti, vertaa

N = k.FFT_N
Kehys = list[tuple[int, int]]


async def aja(dut: Any, nimi: str, kehykset: list[Kehys]) -> list[Kehys]:
    """Syöttää kehykset peräkkäin satunnaisin tauoin ja vastapaineella
    ja vertaa jokaisen lokeron malliin."""
    await aloita(dut)
    rng = generaattori(nimi)
    naytteet = [nayte for kehys in kehykset for nayte in kehys]
    odotettu = [lokero for kehys in kehykset for lokero in fft(kehys)]
    cocotb.start_soon(Ajuri(dut, ["s_re", "s_im"], rng).laheta(naytteet))
    saatu = await Vastaanottaja(dut, ["m_re", "m_im"], rng).keraa(
        len(odotettu), raja=40 * len(naytteet) + 2000
    )
    vertaa(nimi, saatu, odotettu)
    parit = [(re, im) for re, im in saatu]
    return [parit[i : i + N] for i in range(0, len(parit), N)]


def sqnr(saatu: Kehys, x: Kehys) -> float:
    """Signaali-kohinasuhde liukuluku-FFT:hen nähden (DFT / N)."""
    tarkka = np.fft.fft(np.array([complex(*v) for v in x])) / N
    virhe = np.array([complex(*v) for v in saatu]) - tarkka
    teho, kohina = (
        float(np.sum(abs(tarkka) ** 2)),
        float(np.sum(abs(virhe) ** 2)),
    )
    return 10 * math.log10(teho / kohina)


# @alku suunnatut
@cocotb.test()
async def perustapaukset(dut: Any) -> None:
    """Impulssi, tasavirta ja lokeroon osuva kosini: tulos tunnetaan."""
    _, suurin = alue(k.FFT_BITIT)
    impulssi = [(suurin, 0)] + [(0, 0)] * (N - 1)
    tasa = [(suurin, 0)] * N
    kosini = [
        (round(0.9 * suurin * math.cos(2 * math.pi * 5 * n / N)), 0)
        for n in range(N)
    ]
    saatu = await aja(dut, "perustapaukset", [impulssi, tasa, kosini])
    raportti(
        f"  impulssi: lokerot {min(saatu[0])[0]}..{max(saatu[0])[0]}; "
        f"tasavirta: lokero 0 = {saatu[1][0][0]}"
    )
    raportti(
        f"  kosini: lokerot 5 ja {N - 5} = {saatu[2][5][0]} ja "
        f"{saatu[2][N - 5][0]}"
    )
    # @loppu suunnatut


# @alku satunnaiset
@cocotb.test()
async def satunnaiset(dut: Any) -> None:
    """Kahdeksan kehystä satunnaista kompleksista dataa. Amplitudi on
    rajattu niin, ettei itseisarvo ylitä yhtä: saturaatiota ei tarvita."""
    rng = generaattori("fft-data")
    raja = int(0.7 * (1 << (k.FFT_BITIT - 1)))
    kehykset = [
        [
            (rng.randint(-raja, raja), rng.randint(-raja, raja))
            for _ in range(N)
        ]
        for _ in range(8)
    ]
    saatu = await aja(dut, "satunnaiset", kehykset)
    arvot = [sqnr(s, x) for s, x in zip(saatu, kehykset, strict=True)]
    raportti(
        "  SQNR liukuluku-FFT:hen nähden "
        f"{min(arvot):.1f}..{max(arvot):.1f} dB"
    )


@cocotb.test()
async def taysi_alue(dut: Any) -> None:
    """Täyden alueen data. Kompleksinen kanttiaalto kerää yhteen
    lokeroon enemmän kuin sanaan mahtuu, jolloin perhosen saturaatio
    rajaa tuloksen; toinen kehys on satunnainen."""
    rng = generaattori("fft-taysi")
    pienin, suurin = alue(k.FFT_BITIT)

    def taso(v: float) -> int:
        return suurin if v >= 0 else pienin

    kulmat = [2 * math.pi * (n + 0.5) / 8 for n in range(N)]
    kantti = [(taso(math.cos(a)), taso(math.sin(a))) for a in kulmat]
    satunnainen = [
        (rng.randint(pienin, suurin), rng.randint(pienin, suurin))
        for _ in range(N)
    ]
    saatu = await aja(dut, "täysi alue", [kantti, satunnainen])
    tarkka = np.fft.fft(np.array([complex(*v) for v in kantti]))[8] / N
    assert tarkka.real > suurin and saatu[0][8][0] == suurin
    raportti(
        f"  kanttiaalto: lokero 8 = {saatu[0][8]}, tarkka reaaliosa "
        f"{tarkka.real:.0f} (saturoitu)"
    )
    # @loppu satunnaiset


# @alku kesto
@cocotb.test()
async def kesto(dut: Any) -> None:
    """Kehyksen kesto, kun näytteitä tulee joka jaksolla ja tulos
    luetaan heti: jaksot ensimmäisestä näytteestä viimeiseen lokeroon."""
    await aloita(dut)
    dut.m_ready.value = 1
    dut.s_valid.value = 1
    dut.s_re.value = 1000
    dut.s_im.value = 0
    lataus = laskenta = purku = 0
    while purku < N:
        await RisingEdge(dut.clk)
        if dut.s_ready.value and purku == 0 and laskenta == 0:
            lataus += 1
        elif dut.m_valid.value:
            purku += 1
        else:
            laskenta += 1
    odotettu = jaksot(N)
    raportti(
        f"kesto: lataus {lataus} + laskenta {laskenta} + purku {purku} = "
        f"{lataus + laskenta + purku} jaksoa kehystä kohden"
    )
    assert (lataus, laskenta, purku) == odotettu
    # @loppu kesto
