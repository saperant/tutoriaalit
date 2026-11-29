"""Stabiilisuusvarat python-control-kirjastolla."""

import control as ct
import numpy as np

# @alku control
# Uuni ja PI-säädin. Viive korvataan Padén approksimaatiolla, koska
# siirtofunktio-olio on rationaalinen.
viive = ct.tf(*ct.pade(5.0, 5))
uuni = ct.tf([2.0], [2000.0, 120.0, 1.0]) * viive
pi = 1.3 * ct.tf([106.0, 1.0], [106.0, 0.0])
silmukka = uuni * pi

gm, pm, w_180, w_c = ct.margin(silmukka)
print(f"vahvistusvara {gm:.2f} (taajuudella {w_180:.3f} rad/s)")
print(f"vaihevara {pm:.0f}° (taajuudella {w_c:.3f} rad/s)")

herkkyys = ct.feedback(1, silmukka)
w = np.geomspace(1e-4, 10.0, 20000)
print(f"Ms = {np.max(np.abs(herkkyys(1j * w))):.2f}")
print("suljetun silmukan hitain napa:",
      f"{max(ct.poles(ct.feedback(silmukka, 1)).real):.4f}")
# @loppu control
