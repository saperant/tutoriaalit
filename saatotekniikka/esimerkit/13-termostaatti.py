"""Kaksipistesäätö hystereesillä ja relekoe virityksen apuna."""

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent / "03-saatopiiri"))
from saatopiiri import UUNI, Ajo, Taulukko, simuloi  # noqa: E402

DT, KESTO = 0.25, 3000.0


# @alku rele
class Rele:
    """Kaksipistesäädin: teho ylös alarajalla ja alas ylärajalla."""

    def __init__(self, hystereesi: float, alhaalla: float,
                 ylhaalla: float) -> None:
        self.h, self.tasot = hystereesi, (alhaalla, ylhaalla)
        self.paalla = True

    def askel(self, asetus: float, mittaus: float) -> float:
        if mittaus > asetus + self.h:
            self.paalla = False
        elif mittaus < asetus - self.h:
            self.paalla = True
        return self.tasot[self.paalla]
# @loppu rele


def jakso(t: Taulukko, y: Taulukko) -> float:
    """Värähtelyn jakso nousevista keskiarvon ylityksistä."""
    yli = y > float(np.mean(y))
    nousut = t[1:][yli[1:] & ~yli[:-1]]
    return float(np.mean(np.diff(nousut)))


def koe(rele: Rele) -> tuple[Ajo, float, float]:
    """Ajo sekä värähtelyn vaihteluväli ja jakso kokeen lopussa."""
    ajo = simuloi(UUNI, rele, KESTO, DT, lambda _: 150.0)
    loppu = slice(round(1500.0 / DT), None)
    return (ajo, float(np.ptp(ajo.lahto[loppu])),
            jakso(ajo.t[loppu], ajo.lahto[loppu]))


# @alku termostaatti
AJOT = {}
for h in (0.5, 2.0, 5.0):
    AJOT[h], vaihtelu, kesto = koe(Rele(h, 0.0, 100.0))
    print(f"hystereesi ±{h:.1f} °C: lämpötila vaihtelee {vaihtelu:4.1f} °C,"
          f" jakso {kesto:3.0f} s, {3600.0 / kesto:3.0f} jaksoa tunnissa")
# @loppu termostaatti

# @alku relekoe
# Relekoe: teho vaihtelee 75 ± 10 % ilman hystereesiä. Värähtelyn
# amplitudi a ja jakso antavat arvion kriittisestä vahvistuksesta.
_, vaihtelu, tu = koe(Rele(0.0, 65.0, 85.0))
ku = 4.0 * 10.0 / (math.pi * vaihtelu / 2.0)
print(f"relekoe: Ku = {ku:.1f}, Tu = {tu:.0f} s")
# @loppu relekoe
