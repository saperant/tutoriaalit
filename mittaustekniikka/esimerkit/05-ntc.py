"""NTC-termistori: suuri herkkyys, jyrkkä epälineaarisuus ja
jännitteenjaon linearisoiva vaikutus."""

import numpy as np
import numpy.typing as npt
from anturit import ntc_vastus

Taulukko = npt.NDArray[np.float64]

# @alku herkkyys
print(f"{'t [°C]':>7}{'R [ohm]':>10}{'herkkyys':>11}")
for t in (0.0, 25.0, 50.0, 100.0):
    r = float(ntc_vastus(t))
    muutos = float(ntc_vastus(t + 0.5) - ntc_vastus(t - 0.5)) / r
    print(f"{t:>7.0f}{r:>10.0f}{100 * muutos:>9.1f} %/°C")
# @loppu herkkyys


# @alku jakaja
def jakaja(t: Taulukko, sarja: float) -> Taulukko:
    """Jännitteenjaon lähtö suhteessa syöttöön: termistori maata vasten
    ja sarjavastus syöttöön."""
    r = ntc_vastus(t)
    return np.asarray(r / (r + sarja))


alue = np.linspace(0.0, 50.0, 101)
print(f"{'sarjavastus':>12}{'epälineaarisuus':>17}{'herkkyys 25 °C':>16}")
for sarja in (1e3, 10e3, 100e3):
    u = jakaja(alue, sarja)
    suora = np.polyval(np.polyfit(alue, u, 1), alue)      # paras suora
    poikkeama = float(np.max(np.abs(u - suora)) / (u.max() - u.min()))
    kulma = float(jakaja(np.array([25.5]), sarja)[0]
                  - jakaja(np.array([24.5]), sarja)[0])
    print(f"{sarja:>8.0f} ohm{100 * poikkeama:>15.1f} %"
          f"{100 * abs(kulma):>12.2f} %/°C")
# @loppu jakaja
