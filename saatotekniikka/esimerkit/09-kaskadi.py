"""Kaskadisäätö: sisempi piiri hoitaa häiriön ennen kuin se näkyy."""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent / "03-saatopiiri"))
from saatopiiri import Ajo, Malli, Pid, Prosessi, iae  # noqa: E402

DT, KESTO, HAIRIO = 0.25, 1600.0, 800.0
# Uuni kahdessa osassa: teho (%) -> vastuksen lämpötila -> ilman lämpötila.
VASTUS = Malli((4.0,), (20.0, 1.0))
ILMA = Malli((0.5,), (100.0, 1.0), viive=5.0)


# @alku kaskadi
def koe(kaskadi: bool) -> Ajo:
    """Asetusarvo +10 °C; hetkellä 800 s verkkojännite vie 10 % tehosta."""
    vastus, ilma = Prosessi(VASTUS, DT), Prosessi(ILMA, DT)
    if kaskadi:
        ulompi, sisempi = Pid(6.0, 100.0, dt=DT), Pid(2.0, 20.0, dt=DT)
    else:
        ulompi = Pid(1.3, 106.0, dt=DT)
    n = round(KESTO / DT)
    t, y, u = DT * np.arange(n), np.zeros(n), np.zeros(n)
    vastuksen_lampo = ilman_lampo = 0.0
    for k in range(n):
        y[k] = ilman_lampo
        u[k] = ulompi.askel(10.0, ilman_lampo)
        if kaskadi:
            # Ulompi säädin antaa sisemmälle vastuksen lämpötilan asetuksen.
            u[k] = sisempi.askel(float(u[k]), vastuksen_lampo)
        hairio = -10.0 if t[k] >= HAIRIO else 0.0
        vastuksen_lampo = vastus.askel(float(u[k]) + hairio)
        ilman_lampo = ilma.askel(vastuksen_lampo)
    return Ajo(np.asarray(t, dtype=np.float64), np.full(n, 10.0), y, u)
# @loppu kaskadi


AJOT = {"yksi PI-säädin": koe(False), "kaskadi": koe(True)}
print(f"{'':16}{'ylitys':>8}{'suurin poikkeama':>18}"
      f"{'virheen integraali':>20}")
k0 = round(HAIRIO / DT)
for nimi, ajo in AJOT.items():
    print(f"{nimi:16}{max(0.0, 10.0 * (max(ajo.lahto[:k0]) - 10.0)):>6.0f} %"
          f"{np.max(np.abs(ajo.lahto[k0:] - 10.0)):>15.2f} °C"
          f"{iae(ajo, HAIRIO):>17.0f} °Cs")
