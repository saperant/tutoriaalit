"""Tilasäätö ja integraali: pysyvä häiriö ja aseman asetusarvo."""

import sys
from pathlib import Path

import numpy as np
from scipy import linalg

sys.path.insert(0, str(Path(__file__).resolve().parent / "10-heiluri"))
from heiluri import A, B, Ohjain, Taulukko, simuloi  # noqa: E402

DT = 0.002

# @alku laajennus
# Lisätila z on asemavirheen integraali: z' = x - asetus.
A_LAAJA = np.zeros((5, 5))
A_LAAJA[:4, :4] = A
A_LAAJA[4, 0] = 1.0
B_LAAJA = np.append(B, 0.0).reshape(5, 1)
Q = np.diag([10.0, 0.0, 100.0, 0.0, 50.0])
P = linalg.solve_continuous_are(A_LAAJA, B_LAAJA, Q, np.array([[0.1]]))
K_LAAJA: Taulukko = (B_LAAJA.T @ P / 0.1)[0]
# @loppu laajennus

P4 = linalg.solve_continuous_are(A, B.reshape(4, 1), Q[:4, :4],
                                 np.array([[0.1]]))
K_TILA: Taulukko = B @ P4 / 0.1


# @alku ohjaimet
def tilasaato(asetus: float) -> Ohjain:
    siirto = np.array([asetus, 0.0, 0.0, 0.0])
    return lambda _, x: float(-K_TILA @ (x - siirto))


class Integroiva:
    """Tilasäätö, jossa asemavirheen integraali on viides tila."""

    def __init__(self, asetus: float) -> None:
        self.asetus, self.z = asetus, 0.0

    def __call__(self, t: float, x: Taulukko) -> float:
        self.z += (x[0] - self.asetus) * DT
        siirto = np.array([self.asetus, 0.0, 0.0, 0.0])
        return float(-K_LAAJA[:4] @ (x - siirto) - K_LAAJA[4] * self.z)
# @loppu ohjaimet


# Vaunu siirretään 0,5 m, ja sitä vetää koko ajan 1 N:n vakiovoima
# (esimerkiksi kalteva rata tai kaapelin veto).
AJOT = {"tilasäätö": simuloi(tilasaato(0.5), np.zeros(4), 10.0, DT, 1.0),
        "tilasäätö ja integraali": simuloi(Integroiva(0.5), np.zeros(4),
                                           10.0, DT, 1.0)}
print("K (integraalin kanssa) = ["
      + ", ".join(f"{x:.2f}" for x in K_LAAJA) + "]")
for nimi, (_, tilat, voimat) in AJOT.items():
    print(f"{nimi:24} asema lopussa {tilat[-1, 0]:.3f} m,"
          f" kulma {abs(tilat[-1, 2]):.3f} rad, voima {voimat[-1]:+.2f} N")
