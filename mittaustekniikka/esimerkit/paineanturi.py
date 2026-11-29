"""Luvun 8 kalibroitava laite: paineanturi, jonka nimellinen lähtö on
0,5–4,5 V alueella 0–10 bar.

Funktio `todellinen` on simulaation "luonto": anturiyksilön oikea käytös,
jota kalibroija ei tunne. Ajettuna suoraan moduuli tulostaa yksilön
poikkeaman nimellisestä.
"""

from __future__ import annotations

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]


# @alku anturi
def nimellinen_paine(jannite: npt.ArrayLike) -> Taulukko:
    """Datalehden muunnos: 0,5 V = 0 bar, 4,5 V = 10 bar."""
    return (np.asarray(jannite, dtype=np.float64) - 0.5) / 0.4


def todellinen(paine: npt.ArrayLike) -> Taulukko:
    """Tämän anturiyksilön lähtöjännite: nollassa 40 mV ylimääräistä,
    herkkyys 1,5 % liian suuri ja käyrä hieman kupera."""
    p = np.asarray(paine, dtype=np.float64)
    return np.asarray(0.54 + 0.406 * p - 0.0008 * p * (10.0 - p))
# @loppu anturi


if __name__ == "__main__":
    for p in (0.0, 5.0, 10.0):
        u = float(todellinen(p))
        print(f"{p:5.1f} bar: {u:.3f} V -> nimellisellä muunnoksella"
              f" {float(nimellinen_paine(u)):6.3f} bar")
