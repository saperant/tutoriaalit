"""Anturin aikavakio: askelvaste, seurantavirhe ja kaistanleveys."""

import math

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]
TAU = 5.0                # s, suojaputkessa olevan lämpöanturin aikavakio
DT = 0.1                 # s


# @alku anturi
def anturi(tulo: Taulukko, tau: float = TAU) -> Taulukko:
    """Ensimmäisen kertaluvun anturi: lähtö seuraa tuloa aikavakiolla
    tau. Askel lasketaan tarkasti eksponenttifunktiolla."""
    kerroin = 1.0 - math.exp(-DT / tau)
    lahto = np.empty_like(tulo)
    tila = tulo[0]
    for k, x in enumerate(tulo):
        lahto[k] = tila
        tila += kerroin * (x - tila)
    return lahto
# @loppu anturi


# @alku askel
print("askel 20 -> 100 °C, asettuminen:")
for osuus in (0.632, 0.90, 0.99, 0.999):
    aika = -TAU * math.log(1.0 - osuus)
    print(f"  {100 * osuus:5.1f} % muutoksesta: {aika:5.1f} s"
          f" = {aika / TAU:.1f} tau, jäljellä {80 * (1 - osuus):5.2f} °C")
# @loppu askel

# @alku ramppi
t = np.arange(0.0, 120.0, DT)
ramppi = 20.0 + 0.5 * t                        # uuni lämpenee 0,5 °C/s
viive = ramppi - anturi(ramppi)
print(f"ramppi 0,5 °C/s: anturi jää jälkeen {viive[-1]:.2f} °C"
      f" (tau * nopeus = {TAU * 0.5:.2f} °C)")
# @loppu ramppi

# @alku taajuus
print(f"kaistanleveys 1 / (2 pi tau) = {1 / (2 * math.pi * TAU):.3f} Hz")
print(f"{'jakso':>8}{'amplitudi':>12}{'viive':>9}")
for jakso in (300.0, 60.0, 31.4, 10.0, 2.0):
    w = 2 * math.pi / jakso
    suhde = 1.0 / math.sqrt(1.0 + (w * TAU) ** 2)
    print(f"{jakso:>6.1f} s{100 * suhde:>10.1f} %"
          f"{math.atan(w * TAU) / w:>7.1f} s")
# @loppu taajuus

# @alku sovitus
# Aikavakio mitatusta askelvasteesta: ln(1 - y) on suora, kulma -1/tau.
rng = np.random.default_rng(8)
t = np.arange(0.0, 15.0, DT)
askel = np.full_like(t, 100.0)
askel[0] = 20.0
mitattu = anturi(askel) + rng.normal(0.0, 0.2, t.size)
jaljella = (100.0 - mitattu) / 80.0
kulma = np.polyfit(t[jaljella > 0.1], np.log(jaljella[jaljella > 0.1]), 1)[0]
print(f"askelvasteesta sovitettu aikavakio: {-1.0 / kulma:.2f} s")
# @loppu sovitus
