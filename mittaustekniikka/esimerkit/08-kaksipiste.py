"""Yhden ja kahden pisteen kalibrointi."""

import numpy as np
from paineanturi import nimellinen_paine, todellinen

PISTEET = np.array([0.0, 2.5, 5.0, 7.5, 10.0])      # bar, vertailupaineet
jannite = todellinen(PISTEET)

# @alku kalibroinnit
# Ei kalibrointia: datalehden muunnos sellaisenaan.
raaka = nimellinen_paine(jannite)

# Yksi piste (nollapaine): poistaa nollavirheen, herkkyys jää.
nolla = float(nimellinen_paine(todellinen(0.0)))
yksi = raaka - nolla

# Kaksi pistettä (0 ja 10 bar): suora kulkee molempien kautta.
u0, u10 = float(todellinen(0.0)), float(todellinen(10.0))
kaksi = 10.0 * (jannite - u0) / (u10 - u0)
# @loppu kalibroinnit

print(f"{'paine':>9}{'ei kalibrointia':>18}{'yksi piste':>13}"
      f"{'kaksi pistettä':>17}")
for p, a, b, c in zip(PISTEET, raaka, yksi, kaksi, strict=True):
    print(f"{p:>5.1f} bar{a - p:>+14.3f} bar{b - p + 0.0:>+9.3f} bar"
          f"{c - p + 0.0:>+13.3f} bar")
