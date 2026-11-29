"""Uunin lämpötila kolmella tavalla: ohjaus, P-säätö ja PI-säätö."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "03-saatopiiri"))
from saatopiiri import (  # noqa: E402
    UUNI,
    Ajo,
    Malli,
    Pid,
    Saadin,
    askel,
    simuloi,
)

TAVOITE = 150.0      # haluttu lämpötilan nousu (°C)
DT, KESTO = 0.5, 2400.0


# @alku avoin
class Ohjaus:
    """Avoin ohjaus: teho lasketaan mallista, mittausta ei käytetä."""

    def __init__(self, vahvistus: float) -> None:
        self.vahvistus = vahvistus

    def askel(self, asetus: float, mittaus: float) -> float:
        return asetus / self.vahvistus
# @loppu avoin


# @alku kokeet
def saadin(nimi: str) -> Saadin:
    if nimi == "avoin ohjaus":
        return Ohjaus(UUNI.vahvistus())
    if nimi == "P-säätö":
        return Pid(2.0, dt=DT)
    return Pid(2.0, ti=100.0, dt=DT)


def aja(malli: Malli, nimi: str, ovi: float) -> Ajo:
    """Lämmitys tavoitteeseen; hetkellä 1200 s ovi vie tehoa (%)."""
    return simuloi(malli, saadin(nimi), KESTO, DT, askel(0.0, TAVOITE),
                   hairio=askel(1200.0, -ovi))


NIMET = ("avoin ohjaus", "P-säätö", "PI-säätö")
HEIKOMPI = Malli((1.8,), UUNI.nimittaja, UUNI.viive)   # vahvistus -10 %
OVI_AUKI = {nimi: aja(UUNI, nimi, 10.0) for nimi in NIMET}

print(f"{'':14}{'nimellinen':>11}{'ovi auki':>10}{'heikompi':>10}")
for nimi in NIMET:
    print(f"{nimi:14}{aja(UUNI, nimi, 0.0).lahto[-1]:>11.1f}"
          f"{OVI_AUKI[nimi].lahto[-1]:>10.1f}"
          f"{aja(HEIKOMPI, nimi, 0.0).lahto[-1]:>10.1f}")
# @loppu kokeet
