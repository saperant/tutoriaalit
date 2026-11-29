"""Harha, toistettavuus ja erottelukyky ovat eri asioita.

Neljä kuvitteellista lämpömittaria mittaa samaa 25,000 °C:n kylpyä.
Jokaisella on oma harhansa, kohinansa ja näyttönsä askel.
"""

import numpy as np

TOSI = 25.000
# nimi, harha [°C], kohinan keskihajonta [°C], näytön askel [°C]
MITTARIT = [("A: hyvä", 0.00, 0.02, 0.01),
            ("B: harhainen", 0.40, 0.02, 0.01),
            ("C: kohiseva", 0.00, 0.30, 0.01),
            ("D: karkea näyttö", 0.03, 0.02, 0.5)]

rng = np.random.default_rng(7)
# @alku mittarit
print(f"{'mittari':<18}{'keskiarvo':>10}{'harha':>8}{'hajonta':>9}"
      f"{'eri lukemia':>13}")
for nimi, harha, kohina, askel in MITTARIT:
    raaka = TOSI + harha + rng.normal(0.0, kohina, 50)
    lukemat = np.round(raaka / askel) * askel       # näyttö pyöristää
    print(f"{nimi:<18}{lukemat.mean():>10.3f}"
          f"{lukemat.mean() - TOSI:>+8.3f}{lukemat.std(ddof=1):>9.3f}"
          f"{len(np.unique(lukemat)):>13}")
# @loppu mittarit
