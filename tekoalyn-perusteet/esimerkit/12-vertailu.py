"""Sama ongelma kolmella tavalla: n kuningatarta."""

import random
import sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "kirjasto"))
from csp import (  # noqa: E402
    Mittarit,
    kuningattaret,
    pienimmat_ristiriidat,
    pienin_alue,
    ratkaise,
)
from logiikka import Lauseke, dpll, lauseke, tasan  # noqa: E402


# @alku sat
def kuningattaret_sat(n: int) -> list[Lauseke]:
    """Sama ongelma propositiologiikan lausekkeina: muuttuja q_r_s on tosi,
    kun ruudussa (r, s) on kuningatar."""
    def q(r: int, s: int) -> str:
        return f"q_{r}_{s}"

    lausekkeet: list[Lauseke] = []
    for s in range(n):                       # joka sarakkeessa tasan yksi
        lausekkeet += tasan(1, [q(r, s) for r in range(n)])
    ruudut = [(r, s) for r in range(n) for s in range(n)]
    for (r1, s1), (r2, s2) in combinations(ruudut, 2):
        if s1 != s2 and (r1 == r2 or abs(r1 - r2) == abs(s1 - s2)):
            lausekkeet.append(lauseke("-" + q(r1, s1), "-" + q(r2, s2)))
    return lausekkeet
# @loppu sat


if __name__ == "__main__":
    # @alku vertailu
    print(f"{'n':>3s} {'peruutus':>9s} {'FC + MRV':>9s} {'paikallinen':>12s}"
          f" {'lausekkeita':>13s} {'DPLL':>9s}")
    for n in (3, 4, 6, 8, 10):
        perus, viisas = Mittarit(), Mittarit()
        ratkaise(kuningattaret(n), perus)
        tulos = ratkaise(kuningattaret(n), viisas, valitse=pienin_alue,
                         paattely="eteenpain")
        paikallinen, askelia = pienimmat_ristiriidat(
            kuningattaret(n), random.Random(12), askelia=2000)
        lausekkeet = kuningattaret_sat(n)
        malli = dpll(lausekkeet)
        assert (tulos is None) == (malli is None)
        print(f"{n:3d} {perus.sijoituksia:9d} {viisas.sijoituksia:9d}"
              f" {askelia if paikallinen else 'ei löydä':>12}"
              f" {len(lausekkeet):13d}"
              f" {'ratkeaa' if malli else 'ei ratkea':>9s}")
    # @loppu vertailu

    # @alku iso
    print()
    for n in (20, 40):
        viisas = Mittarit()
        ratkaise(kuningattaret(n), viisas, valitse=pienin_alue,
                 paattely="eteenpain")
        _, askelia = pienimmat_ristiriidat(
            kuningattaret(n), random.Random(12), askelia=2000)
        print(f"n = {n}: FC + MRV {viisas.sijoituksia} sijoitusta,"
              f" paikallinen haku {askelia} askelta")
    # @loppu iso
