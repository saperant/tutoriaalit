"""Suljetun silmukan navat vahvistuksen funktiona (juuriura)."""

import math
import sys
from pathlib import Path

import numpy as np
import numpy.typing as npt

sys.path.insert(0, str(Path(__file__).resolve().parent / "03-saatopiiri"))
from saatopiiri import MOOTTORI_ASEMA  # noqa: E402


# @alku navat
def navat(kp: float) -> npt.NDArray[np.complex128]:
    """Asemasäädön navat P-säätimellä: nimittäjä(s) + Kp * 20 = 0."""
    polynomi = np.array(MOOTTORI_ASEMA.nimittaja)
    polynomi[-1] += kp * MOOTTORI_ASEMA.osoittaja[0]
    return np.sort_complex(
        np.asarray(np.roots(polynomi), dtype=np.complex128))


VAHVISTUKSET = (0.1, 0.3, 1.0, 3.0, 10.0, 100.0, 150.0)
for kp in VAHVISTUKSET:
    hitain = max(navat(kp), key=lambda z: (round(z.real, 6), z.imag))
    vaimennus = -hitain.real / abs(hitain)
    ylitys = (100.0 * math.exp(-math.pi * vaimennus
                               / math.sqrt(1.0 - vaimennus**2))
              if 0.0 < vaimennus < 1.0 else 0.0)
    if abs(vaimennus) < 1e-6:
        tila = "stabiilisuuden rajalla"
    elif vaimennus < 0.0:
        tila = "epästabiili"
    else:
        tila = f"ylitys {ylitys:3.0f} %"
    print(f"Kp = {kp:5.1f}: hallitseva napa"
          f" {round(hitain.real, 1) + 0.0:6.1f} {hitain.imag:+6.1f}j,"
          f" vaimennussuhde {round(vaimennus, 2) + 0.0:5.2f}, {tila}")
# @loppu navat
