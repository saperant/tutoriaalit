"""Nyquistin kriteeri: kierrokset pisteen -1 ympäri."""

import math
from collections.abc import Callable

import numpy as np
import numpy.typing as npt

Kompleksit = npt.NDArray[np.complex128]
Taulukko = npt.NDArray[np.float64]


# @alku kierrokset
def kierrokset(silmukka: Callable[[Taulukko], Kompleksit]) -> int:
    """Montako kertaa L(jw) kiertää pisteen -1 myötäpäivään.

    Taajuus käy läpi koko imaginaariakselin. Reaalikertoimisella
    silmukalla negatiiviset taajuudet ovat positiivisten peilikuva,
    joten kulman muutos lasketaan välillä 0...ääretön ja kaksinkertaistetaan.
    """
    w = np.geomspace(1e-5, 1e5, 400_001)
    kulma = np.unwrap(np.angle(1.0 + silmukka(w)))
    return round(-2.0 * float(kulma[-1] - kulma[0]) / (2.0 * math.pi))
# @loppu kierrokset


# @alku tapaukset
def uuni(kp: float) -> Callable[[Taulukko], Kompleksit]:
    """Stabiili prosessi: uuni viiveineen ja P-säädin."""
    def silmukka(w: Taulukko) -> Kompleksit:
        s = 1j * w
        return np.asarray(kp * 2.0 * np.exp(-5.0 * s)
                          / ((100.0 * s + 1.0) * (20.0 * s + 1.0)),
                          dtype=np.complex128)
    return silmukka


def epastabiili(k: float) -> Callable[[Taulukko], Kompleksit]:
    """Epästabiili prosessi 1 / ((s - 1)(0,1 s + 1)(0,05 s + 1))."""
    def silmukka(w: Taulukko) -> Kompleksit:
        return np.asarray(k / np.polyval(NIMITTAJA, 1j * w),
                          dtype=np.complex128)
    return silmukka


NIMITTAJA = np.polymul(np.polymul([1.0, -1.0], [0.1, 1.0]), [0.05, 1.0])

print("uuni (P = 0 epästabiilia napaa)")
for kp in (5.0, 20.0):
    n = kierrokset(uuni(kp))
    print(f"  Kp = {kp:4.1f}: N = {n:+d}, Z = N + P = {n}")
print("epästabiili prosessi (P = 1)")
for k in (0.5, 5.0, 50.0):
    n = kierrokset(epastabiili(k))
    polynomi = NIMITTAJA.copy()
    polynomi[-1] += k
    oikealla = int(np.sum(np.roots(polynomi).real > 0.0))
    print(f"  K = {k:4.1f}: N = {n:+d}, Z = N + P = {n + 1},"
          f" napoja oikealla {oikealla}")
# @loppu tapaukset
