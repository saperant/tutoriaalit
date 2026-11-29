"""Epävarmuusbudjetti: uunin lämpötila Pt100-anturilla."""

import math

from epavarmuus import ilmoita, tulosta_budjetti, yhdista
from uunimittaus import lukemat, malli, suureet

# @alku budjetti
u = lukemat(20)
n = len(u)
u_a = float(u.std(ddof=1)) / math.sqrt(n)
tulot = suureet(float(u.mean()), u_a)

t, u_c, osuudet = yhdista(malli, tulot)
tulosta_budjetti(tulot, osuudet, "°C")
print(f"tulos: t = {ilmoita(t, 2.0 * u_c, '°C')}, k = 2")
# @loppu budjetti

# @alku vapausasteet
# Welchin ja Satterthwaiten kaava: vain lukemasarjalla on äärellinen
# määrä vapausasteita (n - 1), tyypin B arvioilla ääretön.
nu_eff = u_c**4 / (osuudet[0]**4 / (n - 1))
print(f"teholliset vapausasteet: {nu_eff:.2g}")
# @loppu vapausasteet
