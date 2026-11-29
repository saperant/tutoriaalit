"""LQR: vahvistus painokertoimista Riccatin yhtälöllä."""

import sys
from pathlib import Path

import numpy as np
from scipy import linalg

sys.path.insert(0, str(Path(__file__).resolve().parent / "10-heiluri"))
from heiluri import (  # noqa: E402
    A,
    B,
    Taulukko,
    asettumisaika,
    simuloi,
    tilasaadin,
)


# @alku lqr
def lqr(q: Taulukko, r: float) -> Taulukko:
    """Minimoi integraalin x^T Q x + r F^2: K = B^T P / r."""
    b = B.reshape(4, 1)
    p = linalg.solve_continuous_are(A, b, q, np.array([[r]]))
    return np.asarray(B @ p / r, dtype=np.float64)
# @loppu lqr


# @alku koe
# Painot: aseman virhe (1/m^2) ja kulman virhe (1/rad^2); voiman paino r.
Q = np.diag([10.0, 0.0, 100.0, 0.0])
ALKU = np.array([0.0, 0.0, 0.2, 0.0])
AJOT = {}
print(f"{'r':>5}   {'K (asema, nopeus, kulma, kulmanopeus)':38}"
      f"{'hitain napa':>12}{'voima':>8}{'asettuu':>9}")
for r in (10.0, 1.0, 0.1, 0.01):
    k = lqr(Q, r)
    navat = np.linalg.eigvals(A - np.outer(B, k))
    t, tilat, voimat = simuloi(tilasaadin(k), ALKU, 8.0)
    AJOT[r] = (t, tilat, voimat)
    print(f"{r:5.2f}   " + "".join(f"{x:9.2f}" for x in k)
          + f"{max(navat.real):>14.2f}{np.max(np.abs(voimat)):>6.1f} N"
          f"{asettumisaika(t, tilat):>7.1f} s")
# @loppu koe
