"""Yhteinen virhelähde: kaksi vastusta mitataan samalla mittarilla.

Mittarin kalibrointivirhe (0,1 %) on molemmissa lukemissa sama, lukeman
kohina (0,01 %) on riippumaton. Summassa yhteinen virhe kertautuu,
suhteessa se kumoutuu. Jos lukemia käsitellään riippumattomina, kumpikin
epävarmuus menee väärin.
"""

import math
from collections.abc import Sequence

import numpy as np
import numpy.typing as npt
from epavarmuus import Suure, monte_carlo, yhdista

Taulukko = npt.NDArray[np.float64]
R1, R2 = 10_000.0, 4_700.0
U_KAL, U_LUK = 1e-3, 1e-4       # suhteelliset standardiepävarmuudet


def summa(x: Sequence[Taulukko]) -> Taulukko:
    return x[2] * (x[0] + x[1])


def suhde(x: Sequence[Taulukko]) -> Taulukko:
    return x[2] * x[1] / (x[2] * (x[0] + x[1]))


# @alku yhteinen
# Oikein: yhteinen kalibrointikerroin k on oma tulosuureensa.
oikein = [Suure("R1", R1, U_LUK * R1), Suure("R2", R2, U_LUK * R2),
          Suure("k", 1.0, U_KAL)]
# Väärin: kalibrointivirhe on leivottu kumpaankin lukemaan erikseen.
u_rel = math.hypot(U_KAL, U_LUK)
vaarin = [Suure("R1", R1, u_rel * R1), Suure("R2", R2, u_rel * R2),
          Suure("k", 1.0, 0.0)]

for nimi, malli in (("summa R1 + R2 [ohm]", summa),
                    ("suhde R2 / (R1 + R2)", suhde)):
    y, u_oikein, _ = yhdista(malli, oikein)
    u_vaarin = yhdista(malli, vaarin)[1]
    mc = monte_carlo(malli, oikein, 400_000, siemen=11)
    print(f"{nimi}: {y:.6g}")
    print(f"  riippumattomina {u_vaarin:.3g}, yhteinen k {u_oikein:.3g},"
          f" Monte Carlo {float(np.std(mc)):.3g}")
# @loppu yhteinen
