"""Anturien ominaiskäyrät: platinavastus Pt100, NTC-termistori,
termopari ja venymäliuska.

Kaavat ovat anturien standardimallit. Ajettuna suoraan moduuli tulostaa
muutaman tarkistuspisteen.
"""

from __future__ import annotations

import math

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]

# @alku pt100
# Platinavastuksen Callendar–Van Dusen -kertoimet (IEC 60751).
PT_A = 3.9083e-3      # 1/°C
PT_B = -5.775e-7      # 1/°C^2
PT_C = -4.183e-12     # 1/°C^4, vain alle 0 °C


def pt100_vastus(t: npt.ArrayLike, r0: float = 100.0) -> Taulukko:
    """Platinavastuksen resistanssi lämpötilassa t [°C]."""
    t = np.asarray(t, dtype=np.float64)
    kylma = np.where(t < 0.0, PT_C * (t - 100.0) * t**3, 0.0)
    return np.asarray(r0 * (1.0 + PT_A * t + PT_B * t**2 + kylma))


def pt100_lampotila(r: npt.ArrayLike, r0: float = 100.0) -> Taulukko:
    """Lämpötila resistanssista. Nollan yläpuolella toisen asteen yhtälön
    ratkaisu on tarkka; pakkasella sitä korjataan Newtonin menetelmällä."""
    r = np.asarray(r, dtype=np.float64)
    t = (-PT_A + np.sqrt(PT_A**2 - 4.0 * PT_B * (1.0 - r / r0))) \
        / (2.0 * PT_B)
    for _ in range(5):
        derivaatta = r0 * (PT_A + 2.0 * PT_B * t + np.where(
            t < 0.0, PT_C * (4.0 * t**3 - 300.0 * t**2), 0.0))
        t = t - (pt100_vastus(t, r0) - r) / derivaatta
    return np.asarray(t)
# @loppu pt100


# @alku ntc
T0 = 273.15           # 0 °C kelvineinä


def ntc_vastus(t: npt.ArrayLike, r25: float = 10e3,
               beeta: float = 3950.0) -> Taulukko:
    """NTC-termistorin resistanssi beeta-mallilla, t celsiusasteina."""
    kelvin = np.asarray(t, dtype=np.float64) + T0
    return np.asarray(r25 * np.exp(beeta * (1.0 / kelvin - 1.0 / 298.15)))


def ntc_lampotila(r: npt.ArrayLike, r25: float = 10e3,
                  beeta: float = 3950.0) -> Taulukko:
    """Beeta-mallin käänteisfunktio: lämpötila [°C] resistanssista."""
    r = np.asarray(r, dtype=np.float64)
    return np.asarray(1.0 / (1.0 / 298.15 + np.log(r / r25) / beeta) - T0)
# @loppu ntc


# @alku steinhart
def steinhart_hart(r: npt.ArrayLike, a: float, b: float,
                   c: float) -> Taulukko:
    """Steinhartin ja Hartin yhtälö: 1/T = a + b ln R + c (ln R)^3."""
    ln_r = np.log(np.asarray(r, dtype=np.float64))
    return np.asarray(1.0 / (a + b * ln_r + c * ln_r**3) - T0)
# @loppu steinhart


# @alku termopari
SEEBECK_K = 41e-6     # V/°C, K-tyypin likiarvo huoneenlämmön lähellä


def termopari_jannite(t_kuuma: float, t_kylma: float) -> float:
    """Termoparin jännite lineaarisella mallilla: vain lämpötilaero."""
    return SEEBECK_K * (t_kuuma - t_kylma)


def termopari_lampotila(jannite: float, t_kylma: float) -> float:
    """Kylmäliitoksen kompensointi: ero jännitteestä, taso anturista."""
    return t_kylma + jannite / SEEBECK_K
# @loppu termopari


# @alku liuska
def liuskan_muutos(venyma: float, kerroin: float = 2.0) -> float:
    """Venymäliuskan suhteellinen resistanssin muutos dR/R."""
    return kerroin * venyma
# @loppu liuska


if __name__ == "__main__":
    for t in (-50.0, 0.0, 100.0, 200.0):
        r = float(pt100_vastus(t))
        print(f"Pt100 {t:6.1f} °C: {r:7.3f} ohm ->"
              f" {float(pt100_lampotila(r)) + 0.0:7.2f} °C")
    for t in (0.0, 25.0, 85.0):
        r = float(ntc_vastus(t))
        print(f"NTC   {t:6.1f} °C: {r:7.0f} ohm ->"
              f" {float(ntc_lampotila(r)):7.2f} °C")
    u = termopari_jannite(300.0, 25.0)
    print(f"termopari 300 °C, kylmäliitos 25 °C: {1e3 * u:.2f} mV ->"
          f" {termopari_lampotila(u, 25.0):.1f} °C")
    print(f"liuska 1000 ustr: dR/R = {1e6 * liuskan_muutos(1e-3):.0f} ppm,"
          f" 350 ohm muuttuu {350 * liuskan_muutos(1e-3):.2f} ohm")
    assert math.isclose(float(pt100_vastus(100.0)), 138.5055, abs_tol=1e-3)
