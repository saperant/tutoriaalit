"""Pt100: ominaiskäyrä, herkkyys ja lineaarisen likiarvon virhe."""

import numpy as np
from anturit import PT_A, pt100_lampotila, pt100_vastus

# @alku kayra
print(f"{'t [°C]':>7}{'R [ohm]':>10}{'dR/dt':>8}{'lineaarinen':>13}"
      f"{'virhe [°C]':>12}")
for t in (-50.0, 0.0, 50.0, 100.0, 200.0, 400.0):
    r = float(pt100_vastus(t))
    herkkyys = float(pt100_vastus(t + 0.5) - pt100_vastus(t - 0.5))
    # Lineaarinen likiarvo R = R0 (1 + A t) käännettynä lämpötilaksi.
    lineaarinen = (r / 100.0 - 1.0) / PT_A
    print(f"{t:>7.0f}{r:>10.2f}{herkkyys:>8.3f}{lineaarinen:>13.2f}"
          f"{lineaarinen - t:>+12.2f}")
# @loppu kayra

# @alku toleranssi
# Standardin toleranssiluokat: sallittu poikkeama kasvaa lämpötilan mukana.
for t in (0.0, 100.0, 300.0):
    luokka_a = 0.15 + 0.002 * abs(t)
    luokka_b = 0.30 + 0.005 * abs(t)
    r = float(pt100_vastus(t))
    ohmeina = float(pt100_vastus(t + luokka_b)) - r
    print(f"{t:>5.0f} °C: luokka A ±{luokka_a:.2f} °C,"
          f" luokka B ±{luokka_b:.2f} °C (±{ohmeina:.2f} ohm)")
# @loppu toleranssi

alue = np.linspace(-50.0, 400.0, 451)
takaisin = pt100_lampotila(pt100_vastus(alue))
assert float(np.max(np.abs(takaisin - alue))) < 1e-6
