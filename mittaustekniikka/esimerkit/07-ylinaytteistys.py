"""Ylinäytteistys ja keskiarvoistus: mitä kohina tekee kvantisoinnille."""

import math

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]
BITIT = 12
REF = 3.3
LSB = REF / 2**BITIT


# @alku muunnin
def muunna(jannite: Taulukko, kohina_lsb: float, harha_lsb: float,
           rng: np.random.Generator) -> Taulukko:
    """Ihanteellinen 12-bittinen muunnin, jonka tuloon lisätään kohina
    ja vakioharha. Palauttaa koodit jännitteiksi muutettuina."""
    tulo = jannite + LSB * (harha_lsb + rng.normal(0.0, 1.0, jannite.shape)
                            * kohina_lsb)
    return np.asarray(np.clip(np.round(tulo / LSB), 0, 2**BITIT - 1) * LSB)
# @loppu muunnin


# @alku keskiarvo
def keskiarvon_virhe(kohina_lsb: float, harha_lsb: float, n: int) -> float:
    """Keskiarvon tehollinen virhe LSB:inä 2000 eri tasajännitteellä."""
    rng = np.random.default_rng(7)
    tasot = 1.0 + LSB * np.linspace(0.0, 5.0, 2000, endpoint=False)
    naytteet = np.repeat(tasot[:, None], n, axis=1)
    keskiarvot = muunna(naytteet, kohina_lsb, harha_lsb, rng).mean(axis=1)
    return float(np.sqrt(np.mean((keskiarvot - tasot) ** 2)) / LSB)


print("keskiarvon tehollinen virhe [LSB]")
print(f"{'kohina':>10}{'harha':>7}" + "".join(
    f"{'N=' + str(n):>9}" for n in (1, 16, 256, 4096)))
for kohina, harha in ((0.0, 0.0), (0.5, 0.0), (2.0, 0.0), (2.0, 1.5)):
    print(f"{kohina:>6.1f} LSB{harha:>7.1f}" + "".join(
        f"{keskiarvon_virhe(kohina, harha, n):>9.3f}"
        for n in (1, 16, 256, 4096)))
# @loppu keskiarvo


# @alku enob
def enob(kohina_lsb: float, keskiarvo: int) -> float:
    """Teholliset bitit siniaallosta: ENOB = (SINAD - 1,76 dB) / 6,02."""
    rng = np.random.default_rng(11)
    n = 4096
    jaksot = 127                       # jaksoja ikkunassa, pariton
    vaihe = 2 * np.pi * jaksot * np.arange(n) / n
    sini = REF / 2 + 0.49 * REF * np.sin(vaihe)
    naytteet = np.repeat(sini[:, None], keskiarvo, axis=1)
    mitattu = muunna(naytteet, kohina_lsb, 0.0, rng).mean(axis=1)
    spektri = np.abs(np.fft.rfft(mitattu - mitattu.mean())) ** 2
    signaali = spektri[jaksot]
    muu = spektri[1:].sum() - signaali
    sinad = 10 * math.log10(signaali / muu)
    return (sinad - 1.76) / 6.02


print("teholliset bitit (ENOB)")
for kohina, keskiarvo in ((0.0, 1), (1.0, 1), (1.0, 16), (1.0, 256),
                          (4.0, 1), (4.0, 16)):
    print(f"  kohina {kohina:.0f} LSB, keskiarvo {keskiarvo:>3} näytteestä:"
          f" {enob(kohina, keskiarvo):5.1f} bittiä")
# @loppu enob
