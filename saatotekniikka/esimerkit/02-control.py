"""Sama säätöpiiri python-control-kirjastolla."""

import sys
from pathlib import Path

import control as ct

sys.path.insert(0, str(Path(__file__).resolve().parent / "03-saatopiiri"))
from saatopiiri import napateksti  # noqa: E402

# @alku control
uuni = ct.tf([2.0], [2000.0, 120.0, 1.0])
pi = ct.tf([200.0, 2.0], [100.0, 0.0])          # 2 (1 + 1/(100 s))

t = ct.feedback(uuni * pi, 1)                   # asetusarvosta lähtöön
gs = ct.feedback(uuni, pi)                      # kuormitushäiriöstä lähtöön
print("T(0)  =", round(float(ct.dcgain(t)), 3))
print("GS(0) =", round(float(ct.dcgain(gs)), 3))
print("navat:", napateksti(ct.poles(t), 4))

tiedot = ct.step_info(t)
print(f"nousuaika {tiedot['RiseTime']:.0f} s,"
      f" ylitys {tiedot['Overshoot']:.1f} %,"
      f" asettumisaika {tiedot['SettlingTime']:.0f} s")
# @loppu control
