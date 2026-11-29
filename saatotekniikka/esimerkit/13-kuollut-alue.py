"""Kuollut alue toimilaitteessa: pysyvä virhe ja hidas korjaus."""

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent / "03-saatopiiri"))
from saatopiiri import (  # noqa: E402
    MOOTTORI_ASEMA,
    Pid,
    Saadin,
    askel,
    simuloi,
)

DT, KESTO, RAJA = 2e-4, 6.0, 0.5      # moottori ei liiku alle 0,5 V:lla


# @alku kuollut
class KuollutAlue:
    """Säädin ja toimilaite, joka ei reagoi pieniin ohjauksiin."""

    def __init__(self, saadin: Saadin, kompensointi: float = 0.0) -> None:
        self.saadin, self.kompensointi = saadin, kompensointi

    def askel(self, asetus: float, mittaus: float) -> float:
        u = self.saadin.askel(asetus, mittaus)
        if u != 0.0:
            # Kompensointi: hypätään kuolleen alueen yli.
            u += math.copysign(self.kompensointi, u)
        if abs(u) <= RAJA:
            return 0.0
        return u - math.copysign(RAJA, u)
# @loppu kuollut


SAATIMET = {
    "P": KuollutAlue(Pid(1.0, dt=DT)),
    "P ja kompensointi": KuollutAlue(Pid(1.0, dt=DT), 0.9 * RAJA),
    "PI": KuollutAlue(Pid(1.0, 0.3, dt=DT)),
}
AJOT = {nimi: simuloi(MOOTTORI_ASEMA, saadin, KESTO, DT, askel(0.0, 0.2))
        for nimi, saadin in SAATIMET.items()}
for nimi, ajo in AJOT.items():
    virhe = 1e3 * (0.2 - ajo.lahto)
    ulkona = np.nonzero(np.abs(virhe) > 10.0)[0]
    aika = (f"{DT * (ulkona[-1] + 1):.2f} s" if ulkona[-1] + 1 < len(virhe)
            else "ei koskaan")
    print(f"{nimi:19} virhe lopussa {abs(virhe[-1]):4.0f} mrad,"
          f" alle 10 mrad: {aika}")
