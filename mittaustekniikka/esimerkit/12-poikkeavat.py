"""Mittaussarjan siivous: poikkeavat havainnot ja ryömintä."""

import numpy as np
import numpy.typing as npt
from scipy import stats

Taulukko = npt.NDArray[np.float64]


# @alku sarja
def mittaussarja() -> tuple[Taulukko, Taulukko]:
    """Kymmenen minuutin sarja: kohina 0,05 °C, ryömintä 0,02 °C/min ja
    kolme häiriöpiikkiä."""
    rng = np.random.default_rng(12)
    t = np.arange(0.0, 600.0, 3.0)
    x = 150.0 + 0.02 / 60.0 * t + rng.normal(0.0, 0.05, t.size)
    x[[23, 87, 151]] += (2.5, -1.8, 4.0)
    return t, x
# @loppu sarja


# @alku robusti
t, x = mittaussarja()
mediaani = float(np.median(x))
mad = float(np.median(np.abs(x - mediaani)))
robusti = 1.4826 * mad            # vastaa keskihajontaa normaalijakaumalla
print(f"keskiarvo {x.mean():.3f} °C, keskihajonta {x.std(ddof=1):.3f} °C")
print(f"mediaani  {mediaani:.3f} °C, robusti hajonta {robusti:.3f} °C")

poikkeava = np.abs(x - mediaani) > 5.0 * robusti
print(f"poikkeavia {int(poikkeava.sum())} kpl, ajanhetket"
      f" {', '.join(f'{v:.0f} s' for v in t[poikkeava])}")
# @loppu robusti

# @alku ryominta
hyvat_t, hyvat_x = t[~poikkeava], x[~poikkeava]
sovite = stats.linregress(hyvat_t, hyvat_x)
print(f"ryömintä {60 * sovite.slope:.4f} ± {60 * 2 * sovite.stderr:.4f}"
      " °C/min (k = 2)")
jaannos = hyvat_x - (sovite.intercept + sovite.slope * hyvat_t)
print(f"hajonta ryöminnän poiston jälkeen {jaannos.std(ddof=2):.3f} °C,"
      f" ennen {hyvat_x.std(ddof=1):.3f} °C")
# @loppu ryominta
