"""Likimääräinen päättely: hylkäysotanta ja uskottavuuspainotus."""

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "kirjasto"))
from bayes import (  # noqa: E402
    hylkaysotanta,
    kysy,
    painotettu_otanta,
    palvelinverkko,
)

verkko = palvelinverkko()
HAVAINNOT = {"halytys": True, "lokivirhe": True}
KOOT = (100, 1000, 10_000, 100_000)


# @alku vertailu
def vertaile() -> list[tuple[int, float, int, float]]:
    """Rivit (n, hylkäysarvio, kelvanneet, painotettu arvio)."""
    rng = random.Random(9)
    rivit = []
    for n in KOOT:
        hylkays, kelpaa = hylkaysotanta(verkko, "levyvika", HAVAINNOT, n, rng)
        painotettu = painotettu_otanta(verkko, "levyvika", HAVAINNOT, n, rng)
        rivit.append((n, hylkays, kelpaa, painotettu))
    return rivit
# @loppu vertailu


# @alku hajonta
def keskivirhe(menetelma: str, n: int, toistoja: int = 40) -> float:
    """Arvion keskimääräinen itseisvirhe toistojen yli."""
    tarkka = kysy(verkko, "levyvika", HAVAINNOT)
    rng = random.Random(n)
    virheet = []
    for _ in range(toistoja):
        if menetelma == "hylkäys":
            arvio, kelpaa = hylkaysotanta(verkko, "levyvika", HAVAINNOT,
                                          n, rng)
            if kelpaa == 0:
                arvio = 0.5              # ei näytteitä: arvataan
        else:
            arvio = painotettu_otanta(verkko, "levyvika", HAVAINNOT, n, rng)
        virheet.append(abs(arvio - tarkka))
    return sum(virheet) / len(virheet)
# @loppu hajonta


if __name__ == "__main__":
    tarkka = kysy(verkko, "levyvika", HAVAINNOT)
    print(f"tarkka P(levyvika | hälytys, lokivirhe) = {tarkka:.4f}")
    print(f"{'näytteitä':>10s} {'hylkäys':>9s} {'kelpasi':>8s}"
          f" {'painotettu':>11s}")
    for n, hylkays, kelpaa, painotettu in vertaile():
        print(f"{n:10d} {hylkays:9.4f} {kelpaa:8d} {painotettu:11.4f}")
    print("\nkeskimääräinen virhe 40 toistossa")
    print(f"{'näytteitä':>10s} {'hylkäys':>9s} {'painotettu':>11s}")
    for n in (100, 1000, 10_000):
        print(f"{n:10d} {keskivirhe('hylkäys', n):9.4f}"
              f" {keskivirhe('painotettu', n):11.4f}")
