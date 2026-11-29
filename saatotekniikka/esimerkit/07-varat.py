"""Vahvistus- ja vaihevara, herkkyyshuippu ja viivevara."""

import math
import sys
from collections.abc import Callable
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent / "03-saatopiiri"))
from saatopiiri import (  # noqa: E402
    UUNI,
    Kompleksit,
    Malli,
    Pid,
    Taulukko,
    askel,
    pid_vaste,
    simuloi,
    tunnusluvut,
    varat,
)

KP, TI = 1.3, 106.0      # luvun 5 lambda-viritys
Silmukka = Callable[[Taulukko], Kompleksit]


# @alku varat
def silmukka(kerroin: float) -> Silmukka:
    return lambda w: UUNI.vaste(w) * pid_vaste(kerroin * KP, TI, 0.0, w)


print(f"{'vahvistus':>10}{'vahv.vara':>11}{'vaihevara':>11}{'w_c':>8}"
      f"{'Ms':>6}{'ylitys':>8}")
for kerroin in (1.0, 2.0, 4.0, 6.0):
    v = varat(silmukka(kerroin), 1e-4, 10.0)
    ajo = simuloi(UUNI, Pid(kerroin * KP, TI, dt=0.25), 3000.0, 0.25,
                  askel(0.0))
    print(f"{kerroin:>8.0f} x{v.vahvistusvara:>11.2f}{v.vaihevara:>9.0f}°"
          f"{v.w_c:>8.3f}{v.ms:>6.1f}{tunnusluvut(ajo).ylitys:>6.0f} %")
# @loppu varat

# @alku viivevara
v = varat(silmukka(1.0), 1e-4, 10.0)
viivevara = math.radians(v.vaihevara) / v.w_c
print(f"viivevara {viivevara:.0f} s")
for lisa in (30.0, 60.0):
    hidas = Malli(UUNI.osoittaja, UUNI.nimittaja, UUNI.viive + lisa)
    ajo = simuloi(hidas, Pid(KP, TI, dt=0.25), 6000.0, 0.25, askel(0.0))
    alku, loppu = np.ptp(ajo.lahto[4000:12000]), np.ptp(ajo.lahto[16000:])
    print(f"  lisäviive {lisa:.0f} s: värähtely"
          f" {'vaimenee' if loppu < alku else 'kasvaa'}")
# @loppu viivevara
