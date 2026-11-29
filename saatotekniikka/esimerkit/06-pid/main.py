"""Vaihto käsiajolta automaatille seurannan kanssa ja ilman."""

import sys
from pathlib import Path

import numpy as np
import numpy.typing as npt
from pid import Asetukset, Pid

sys.path.insert(0, str(Path(__file__).resolve().parent.parent
                       / "03-saatopiiri"))
from saatopiiri import UUNI, Prosessi  # noqa: E402

DT, KESTO, VAIHTO = 0.5, 1500.0, 900.0
PI = Asetukset(kp=1.3, ti=106.0, u_min=0.0, u_max=100.0)
Taulukko = npt.NDArray[np.float64]


# @alku vaihto
def aja(seuranta: bool) -> tuple[Taulukko, Taulukko]:
    """Käsiajolla 40 %:n teho, sitten automaatille asetusarvoon 80 °C."""
    uuni, saadin = Prosessi(UUNI, DT), Pid(PI, DT)
    n = round(KESTO / DT)
    lampo, teho = np.zeros(n), np.zeros(n)
    mittaus = 0.0
    for k in range(n):
        lampo[k] = mittaus
        if k * DT < VAIHTO:
            teho[k] = 40.0
            if seuranta:
                saadin.askel(80.0, mittaus, kasiohjaus=40.0)
        else:
            teho[k] = saadin.askel(80.0, mittaus)
        mittaus = uuni.askel(float(teho[k]))
    return lampo, teho
# @loppu vaihto


AJOT = {"ilman seurantaa": aja(False), "seuranta": aja(True)}
k0 = round(VAIHTO / DT)
for nimi, (lampo, teho) in AJOT.items():
    print(f"{nimi:16} tehon hyppäys vaihdossa"
          f" {round(teho[k0] - teho[k0 - 1], 1) + 0.0:6.1f} %,"
          f" lämpötilan poikkeama"
          f" {np.max(np.abs(lampo[k0:] - 80.0)):4.1f} °C")
