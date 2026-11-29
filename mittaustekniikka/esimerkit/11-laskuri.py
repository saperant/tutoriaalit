"""Taajuuden mittaus laskurilla: porttiaika ja yhden pulssin epävarmuus."""

import math

import numpy as np

KELLO = 10e6             # Hz, laskurin oma kellotaajuus


# @alku suora
def suora_laskenta(f: float, portti: float, vaihe: float) -> float:
    """Lasketaan signaalin nousevat reunat porttiajan sisällä. Vaihe
    0...1 kertoo, missä kohtaa jaksoa portti aukeaa."""
    reunoja = math.floor(f * portti + vaihe)
    return reunoja / portti


f = 1234.567
vaiheet = np.linspace(0.0, 1.0, 50, endpoint=False)
for portti in (0.1, 1.0, 10.0):
    lukemat = sorted({suora_laskenta(f, portti, float(v)) for v in vaiheet})
    print(f"portti {portti:>4.1f} s: lukemat "
          + " tai ".join(f"{x:.1f}" for x in lukemat)
          + f" Hz, erottelu {1 / portti:g} Hz")
# @loppu suora


# @alku kaanteinen
def kaanteinen_laskenta(f: float, portti: float, vaihe: float) -> float:
    """Mitataan kokonaisen jaksomäärän kesto laskurin kellolla: nyt
    yhden pulssin epävarmuus koskee kellopulsseja, ei signaalia."""
    jaksoja = max(1, math.floor(f * portti))
    kellopulsseja = math.floor(jaksoja / f * KELLO + vaihe)
    return jaksoja * KELLO / kellopulsseja


print(f"{'taajuus':>13}{'suora, 1 s':>14}{'käänteinen, 1 s':>18}")
for f in (10.47, 1234.567, 999_983.4):
    suurin_suora = max(abs(suora_laskenta(f, 1.0, float(v)) / f - 1)
                       for v in vaiheet)
    suurin_kaant = max(abs(kaanteinen_laskenta(f, 1.0, float(v)) / f - 1)
                       for v in vaiheet)
    print(f"{f:>10.3f} Hz{1e6 * suurin_suora:>10.1f} ppm"
          f"{1e6 * suurin_kaant:>14.3f} ppm")
print(f"käänteisen laskennan raja 1 / (kello * portti) ="
      f" {1e6 / (KELLO * 1.0):.1f} ppm")
# @loppu kaanteinen

# @alku aikakanta
print("aikakannan virhe siirtyy tulokseen sellaisenaan:")
for nimi, ppm in (("tavallinen kide", 20.0), ("lämpökompensoitu (TCXO)", 1.0),
                  ("uunikide (OCXO)", 0.01)):
    print(f"  {nimi:<26}{ppm:>6g} ppm -> 10 MHz:n mittauksessa"
          f" {ppm * 10:g} Hz")
# @loppu aikakanta
