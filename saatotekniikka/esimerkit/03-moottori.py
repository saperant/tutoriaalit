"""Tasavirtamoottorin malli fysikaalisista parametreista."""

import numpy as np
from scipy import signal

# @alku moottori
R, L = 1.0, 0.5e-3        # käämin resistanssi (ohm) ja induktanssi (H)
KT = KE = 0.05            # momenttivakio (N m/A) ja jännitevakio (V s/rad)
J = 1.0e-4                # roottorin ja kuorman hitausmomentti (kg m^2)

# Tila x = (virta, kulmanopeus), tulo jännite, lähtö kulmanopeus:
#   L di/dt = u - R i - KE w,   J dw/dt = KT i
A = np.array([[-R / L, -KE / L], [KT / J, 0.0]])
B = np.array([[1.0 / L], [0.0]])
C = np.array([[0.0, 1.0]])
osoittaja, nimittaja = signal.ss2tf(A, B, C, np.zeros((1, 1)))
print(f"vahvistus {osoittaja[0, -1] / nimittaja[-1]:.1f}"
      " rad/s volttia kohti")
print("nimittäjä:",
      ", ".join(f"{x:.3g}" for x in nimittaja / nimittaja[-1]))
# @loppu moottori

# @alku aikavakiot
navat = np.sort(np.linalg.eigvals(A).real)
tau_e, tau_m = L / R, R * J / (KT * KE)
print(f"navat {navat[0]:.0f} ja {navat[1]:.1f} 1/s")
print(f"sähköinen aikavakio  L/R         = {1e3 * tau_e:.1f} ms"
      f" -> napa {-1.0 / tau_e:.0f} 1/s")
print(f"mekaaninen aikavakio R J/(KT KE) = {1e3 * tau_m:.0f} ms"
      f" -> napa {-1.0 / tau_m:.0f} 1/s")
# @loppu aikavakiot
