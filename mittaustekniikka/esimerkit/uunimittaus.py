"""Luvun 3 ja 4 yhteinen mittaus: uunin lämpötila Pt100-anturilla
nelijohdinkytkennällä.

Mittausmalli ja tulosuureet ovat tässä, jotta sama budjetti voidaan
laskea sekä herkkyyskertoimilla että Monte Carlolla.
"""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
import numpy.typing as npt
from anturit import pt100_lampotila, pt100_vastus
from epavarmuus import Suure, suorakaide

Taulukko = npt.NDArray[np.float64]

VIRTA = 1.000e-3            # A, mittausvirran nimellisarvo
KOHINA = 20e-6              # V, yhden jännitelukeman keskihajonta
ITSELAMPO = 0.03            # °C, arvio anturin itselämpenemisestä


# @alku lukemat
def lukemat(n: int = 20) -> Taulukko:
    """Simuloitu lukemasarja: uuni on 150 °C:ssa ja anturi lämpenee
    mittausvirrasta hieman sitä lämpimämmäksi."""
    rng = np.random.default_rng(42)
    jannite = VIRTA * float(pt100_vastus(150.0 + ITSELAMPO))
    return jannite + rng.normal(0.0, KOHINA, n)
# @loppu lukemat


# @alku malli
def malli(x: Sequence[Taulukko]) -> Taulukko:
    """t = f(U, g, I, d_anturi, d_itse): lämpötila jännitteestä U,
    mittarin suhteellisesta virheestä g, virrasta I sekä anturin
    poikkeamasta ja itselämpenemisestä."""
    jannite, g, virta, d_anturi, d_itse = x
    return pt100_lampotila(jannite * (1.0 + g) / virta) + d_anturi - d_itse
# @loppu malli


# @alku suureet
def suureet(keskiarvo: float, u_keskiarvo: float) -> list[Suure]:
    """Tulosuureet: lukemien keskiarvo (tyyppi A) ja neljä tyypin B
    arviota datalehdistä ja standardista."""
    luokka_a = 0.15 + 0.002 * 150.0        # IEC 60751, luokka A, °C
    return [
        Suure("jännite U [V]", keskiarvo, u_keskiarvo),
        Suure("mittarin virhe g", 0.0, suorakaide(2e-4), "suorakaide"),
        Suure("virta I [A]", VIRTA, suorakaide(5e-4 * VIRTA),
              "suorakaide"),
        Suure("anturin poikkeama [°C]", 0.0, suorakaide(luokka_a),
              "suorakaide"),
        Suure("itselämpö [°C]", ITSELAMPO, suorakaide(0.03),
              "suorakaide"),
    ]
# @loppu suureet


if __name__ == "__main__":
    u = lukemat()
    print(f"lukemia {len(u)}, keskiarvo {1e3 * u.mean():.4f} mV")
    print(f"malli nimellisarvoilla: "
          f"{float(malli([np.array([v]) for v in
                          (u.mean(), 0.0, VIRTA, 0.0, ITSELAMPO)])[0]):.2f}"
          " °C")
