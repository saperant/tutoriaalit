"""Tyypin A arviointi: toistettujen lukemien keskiarvo ja sen hajonta."""

import math

from scipy import stats
from uunimittaus import lukemat

# @alku tyyppi_a
u = lukemat(20)
n = len(u)
keskiarvo = float(u.mean())
s = float(u.std(ddof=1))            # yhden lukeman keskihajonta
u_a = s / math.sqrt(n)              # keskiarvon standardiepävarmuus
print(f"lukemia {n}")
print(f"keskiarvo        {1e3 * keskiarvo:.4f} mV")
print(f"keskihajonta s   {1e6 * s:.1f} uV")
print(f"u(keskiarvo)     {1e6 * u_a:.1f} uV  (s / sqrt(n))")
# @loppu tyyppi_a

# @alku studentin_t
# Pienellä otoksella hajonta on itsekin epävarma: 95 %:n väli saadaan
# Studentin t-jakaumasta vapausasteilla n - 1.
for lukumaara in (3, 5, 10, 20, 100):
    t95 = float(stats.t.ppf(0.975, lukumaara - 1))
    print(f"n = {lukumaara:>3}: kattavuuskerroin 95 %:lle {t95:.2f}")
# @loppu studentin_t
