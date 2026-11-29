"""Lukittu vahvistin: tunnetulla taajuudella moduloitu signaali kaivetaan
kohinan ja hurinan alta kertomalla referenssillä ja keskiarvoistamalla."""

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]
FS = 20_000.0            # Hz
F_REF = 1_000.0          # Hz, herätteen ja referenssin taajuus
AMPLITUDI = 1e-3         # V, mitattava signaali
VAIHE = 0.6              # rad, signaalin tuntematon vaihesiirto


# @alku signaali
def mittaa(kesto: float, rng: np.random.Generator) -> Taulukko:
    """Signaali 1 mV, kohinaa 20 mV, hurinaa 50 mV ja ryömivä nolla."""
    t = np.arange(round(kesto * FS)) / FS
    return np.asarray(
        AMPLITUDI * np.sin(2 * np.pi * F_REF * t + VAIHE)
        + rng.normal(0.0, 20e-3, t.size)
        + 50e-3 * np.sin(2 * np.pi * 50.0 * t + 1.0)
        + 5e-3 * t)
# @loppu signaali


# @alku lukitus
def lukitse(x: Taulukko) -> tuple[float, float]:
    """Kertoo signaalin referenssin sini- ja kosinikomponentilla.
    Keskiarvot antavat amplitudin ja vaiheen."""
    t = np.arange(x.size) / FS
    i = 2.0 * np.mean(x * np.sin(2 * np.pi * F_REF * t))
    q = 2.0 * np.mean(x * np.cos(2 * np.pi * F_REF * t))
    return float(np.hypot(i, q)), float(np.arctan2(q, i))
# @loppu lukitus


# @alku ajo
rng = np.random.default_rng(5)
x = mittaa(1.0, rng)
print(f"signaali 1,000 mV; tehollisarvo ilman lukitusta"
      f" {1e3 * x.std():.1f} mV")
print(f"{'integrointi':>12}{'amplitudi':>12}{'vaihe':>9}"
      f"{'odotettu hajonta':>19}")
for kesto in (0.1, 1.0, 10.0, 100.0):
    amplitudi, vaihe = lukitse(mittaa(kesto, rng))
    hajonta = 20e-3 * np.sqrt(2.0 / (kesto * FS))
    print(f"{kesto:>10.1f} s{1e3 * amplitudi:>9.3f} mV{vaihe:>9.2f}"
          f"{1e3 * hajonta:>16.3f} mV")
# @loppu ajo
