"""Pysyvä virhe: prosessin ja säätimen integraattorit ratkaisevat."""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "03-saatopiiri"))
from saatopiiri import (  # noqa: E402
    MOOTTORI_ASEMA,
    UUNI,
    Malli,
    Pid,
    Signaali,
    askel,
    simuloi,
)


# @alku virhe
def loppuvirhe(malli: Malli, kp: float, ti: float, kesto: float, dt: float,
               asetus: Signaali, hairio: Signaali | None = None) -> str:
    """Erosuure kokeen lopussa tai tieto siitä, että se yhä kasvaa."""
    ajo = simuloi(malli, Pid(kp, ti, dt=dt), kesto, dt, asetus, hairio)
    virhe = ajo.asetus - ajo.lahto
    lopussa, aiemmin = float(virhe[-1]), float(virhe[-len(virhe) // 10])
    if abs(lopussa - aiemmin) > 0.01 * abs(lopussa) + 1e-6:
        return "kasvaa"
    return f"{round(lopussa, 3) + 0.0:.3f}"


def rivi(nimi: str, malli: Malli, kp: float, ti: float, kesto: float,
         dt: float) -> None:
    nolla = askel(0.0, 0.0)
    print(f"{nimi:22}"
          f"{loppuvirhe(malli, kp, ti, kesto, dt, askel(0.0)):>8}"
          f"{loppuvirhe(malli, kp, ti, kesto, dt, lambda t: t):>8}"
          f"{loppuvirhe(malli, kp, ti, kesto, dt, nolla, askel(0.0)):>8}")


print(f"{'':22}{'askel':>8}{'ramppi':>8}{'häiriö':>8}")
rivi("uuni, P", UUNI, 2.0, math.inf, 6000.0, 0.5)
rivi("uuni, PI", UUNI, 2.0, 100.0, 6000.0, 0.5)
rivi("moottorin asema, P", MOOTTORI_ASEMA, 1.0, math.inf, 4.0, 2e-4)
rivi("moottorin asema, PI", MOOTTORI_ASEMA, 1.0, 0.3, 4.0, 2e-4)
# @loppu virhe
