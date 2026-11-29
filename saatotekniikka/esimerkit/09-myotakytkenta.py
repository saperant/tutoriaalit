"""Myötäkytkentä mitatusta häiriöstä uunin lämpötilasäädössä."""

import sys
from collections import deque
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent / "03-saatopiiri"))
from saatopiiri import (  # noqa: E402
    UUNI,
    UUNI_MALLI,
    Ajo,
    Kompensaattori,
    Malli,
    Pid,
    Prosessi,
    iae,
)

DT, KESTO, AVAUS = 0.5, 1500.0, 300.0
# Raitisilmapellin avaaminen (%) jäähdyttää uunia: vaikutus lämpötilaan.
PELTI = Malli((-1.5,), (60.0, 1.0), viive=30.0)


# @alku myota
def myotakytkenta(tapa: str) -> tuple[Kompensaattori | None, int]:
    """F(s) = -Gd(s) / G(s) mallien avulla: suodin ja viive näytteinä."""
    k = -PELTI.vahvistus() / UUNI_MALLI.vahvistus()
    if tapa == "staattinen":
        return Kompensaattori((k,), (1.0,), DT), 0
    if tapa == "dynaaminen":
        viive = round((PELTI.viive - UUNI_MALLI.viive) / DT)
        return Kompensaattori((k * UUNI_MALLI.nimittaja[0], k),
                              PELTI.nimittaja, DT), viive
    return None, 0
# @loppu myota


# @alku koe
def koe(tapa: str, pellin_vahvistus: float = 1.0) -> Ajo:
    """Pelti avataan 20 % hetkellä 300 s; asetusarvo pysyy nollassa."""
    uuni = Prosessi(UUNI, DT)
    pelti = Prosessi(Malli((pellin_vahvistus * PELTI.osoittaja[0],),
                           PELTI.nimittaja, PELTI.viive), DT)
    saadin = Pid(1.3, 106.0, dt=DT)
    suodin, viive = myotakytkenta(tapa)
    jono = deque([0.0] * viive)
    n = round(KESTO / DT)
    t, y, u = DT * np.arange(n), np.zeros(n), np.zeros(n)
    lampo = 0.0
    for k in range(n):
        y[k] = lampo
        avaus = 20.0 if t[k] >= AVAUS else 0.0
        u[k] = saadin.askel(0.0, lampo)
        if suodin is not None:
            jono.append(suodin.askel(avaus, 0.0))
            u[k] += jono.popleft()
        lampo = uuni.askel(float(u[k])) + pelti.askel(avaus)
    return Ajo(np.asarray(t, dtype=np.float64), np.zeros(n), y, u)
# @loppu koe


AJOT = {"vain PI-säätö": koe("ei"),
        "staattinen myötäkytkentä": koe("staattinen"),
        "dynaaminen myötäkytkentä": koe("dynaaminen"),
        "dynaaminen, malli 30 % pielessä": koe("dynaaminen", 1.3)}
print(f"{'':33}{'suurin poikkeama':>17}{'virheen integraali':>20}")
for nimi, ajo in AJOT.items():
    print(f"{nimi:33}{np.max(np.abs(ajo.lahto)):>14.1f} °C"
          f"{iae(ajo):>17.0f} °Cs")
