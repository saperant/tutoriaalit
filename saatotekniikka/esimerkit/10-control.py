"""Tilasäädön laskut python-control-kirjastolla."""

import sys
from pathlib import Path

import control as ct
import numpy as np

HAKEMISTO = Path(__file__).resolve().parent
sys.path.insert(0, str(HAKEMISTO / "10-heiluri"))
sys.path.insert(0, str(HAKEMISTO / "03-saatopiiri"))
from heiluri import A, B  # noqa: E402
from saatopiiri import napateksti  # noqa: E402

# @alku control
b = B.reshape(4, 1)
print("ohjattavuusmatriisin aste:", np.linalg.matrix_rank(ct.ctrb(A, b)))

k_napa = ct.place(A, b, [-2 + 2j, -2 - 2j, -6, -7])
print("place: K = [" + ", ".join(f"{x:.2f}" for x in k_napa[0]) + "]")

k_lqr, _, navat = ct.lqr(A, b, np.diag([10.0, 0.0, 100.0, 0.0]), 0.1)
print("lqr:   K = [" + ", ".join(f"{x:.2f}" for x in k_lqr[0]) + "]")
print("  navat:", napateksti(navat))
# @loppu control
