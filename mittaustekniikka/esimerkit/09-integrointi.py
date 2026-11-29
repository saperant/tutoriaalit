"""Verkkohurinan vaimennus integroimalla: keskiarvo yli ajan T."""

import math

import numpy as np

FS = 100_000.0           # Hz, simulaation näytetaajuus


# @alku vaimennus
def kaava(f: float, t: float) -> float:
    """Keskiarvoistuksen amplitudivaste taajuudella f: |sin(x) / x|."""
    x = math.pi * f * t
    return abs(math.sin(x) / x)


def simuloitu(f: float, t: float) -> float:
    """Pahin jäännös, kun hurinan vaihe integroinnin alussa vaihtelee."""
    aika = np.arange(round(t * FS)) / FS
    vaiheet = np.linspace(0.0, 2 * np.pi, 180, endpoint=False)
    hurina = np.sin(2 * np.pi * f * aika[None, :] + vaiheet[:, None])
    return float(np.abs(hurina.mean(axis=1)).max())


def desibelit(suhde: float) -> str:
    """Vaimennus desibeleinä; täydellinen nolla rajataan 100 dB:iin."""
    return f"{min(100.0, -20 * math.log10(max(suhde, 1e-5))):>5.0f} dB"


print(f"{'T':>8}{'50 Hz kaava':>13}{'simuloitu':>11}{'50,1 Hz':>10}"
      f"{'60 Hz':>9}")
for t in (0.001, 0.005, 0.010, 0.020, 0.030, 0.100, 0.200):
    print(f"{1e3 * t:>5.0f} ms{desibelit(kaava(50.0, t)):>13}"
          f"{desibelit(simuloitu(50.0, t)):>11}"
          f"{desibelit(kaava(50.1, t)):>10}{desibelit(kaava(60.0, t)):>9}")
# @loppu vaimennus
