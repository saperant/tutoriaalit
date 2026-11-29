"""Monte Carlo -puuhaku (UCT) neljän suorassa."""

import random
import sys
from collections.abc import Callable
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "kirjasto"))
from pelit import (  # noqa: E402
    NeljanSuora,
    NeljaTila,
    pelaa,
    uct,
    uct_siirto,
)

peli = NeljanSuora()

# @alku asema
# O:lla (-1) on kolme päällekkäin sarakkeessa 2. X:n on pakko tukkia.
asema = peli.alku()
for siirto in (0, 2, 0, 2, 1, 2):
    asema = peli.tee(asema, siirto)

print("kierroksia  käynnit sarakkeittain          sarakkeen 2 osuus")
for kierroksia in (20, 100, 1000, 5000):
    juuri = uct(peli, asema, kierroksia, random.Random(6))
    kaynnit = {lapsi.siirto: lapsi.kaynteja for lapsi in juuri.lapset}
    rivi = " ".join(f"{kaynnit.get(s, 0):5d}" for s in range(5))
    print(f"{kierroksia:10d}  {rivi}  {kaynnit.get(2, 0) / kierroksia:8.0%}")
# @loppu asema

rng = random.Random(6)


def puuhakija(kierroksia: int, c: float = 1.4) -> Callable[[NeljaTila], int]:
    return lambda tila: uct_siirto(peli, tila, kierroksia, rng, c)


def satunnainen(tila: NeljaTila) -> int:
    return rng.choice(peli.siirrot(tila))


# @alku ottelut
def ottelu(a: Callable[[NeljaTila], int], b: Callable[[NeljaTila], int],
           peleja: int) -> str:
    """Puolet peleistä a aloittaa, puolet b. Tulos a:n kannalta."""
    tulokset = [pelaa(peli, {1: a, -1: b}) for _ in range(peleja // 2)]
    tulokset += [-pelaa(peli, {1: b, -1: a}) for _ in range(peleja // 2)]
    return (f"{tulokset.count(1):3d} voittoa {tulokset.count(0):3d} tasan"
            f" {tulokset.count(-1):3d} tappiota")


print("puuhaku vastaan satunnainen pelaaja, 40 peliä:")
for kierroksia in (10, 50, 200):
    print(f"  {kierroksia:5d} kierrosta: "
          + ottelu(puuhakija(kierroksia), satunnainen, 40))
# @loppu ottelut

# @alku tutkiminen
print("tutkimisvakion vaikutus (100 kierrosta, vastassa c = 1,4), 60 peliä:")
for c in (0.0, 1.4, 5.0):
    print(f"  c = {c:3.1f}: " + ottelu(puuhakija(100, c), puuhakija(100), 60))
# @loppu tutkiminen
