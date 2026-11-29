"""Askelpituus ja sen aikataulu.

Liian suuri askel jää heilumaan, liian pieni ei ehdi perille. Aikataulu
aloittaa varovasti, kulkee pitkin askelin ja pienentää askelta lopussa."""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent / "04-pienverkko"))
from aineistot import jaa, numerot  # noqa: E402
from pienverkko import (  # noqa: E402
    SGD,
    Verkko,
    erat,
    osuvuus,
    ristientropia,
)


# @alku aikataulu
def kosini(askel: int, askelia: int, huippu: float,
           lammittely: int) -> float:
    """Lineaarinen lämmittely nollasta huippuun ja sen jälkeen
    kosinin puolikas takaisin nollaan."""
    if askel < lammittely:
        return huippu * (askel + 1) / lammittely
    edetty = (askel - lammittely) / max(1, askelia - lammittely)
    return 0.5 * huippu * (1.0 + float(np.cos(np.pi * edetty)))
# @loppu aikataulu


# @alku opetus
def opeta(huippu: float, aikataulu: bool,
          epookit: int = 15) -> tuple[list[float], float, float]:
    """Palauttaa erien häviöt, lopullisen opetushäviön ja testiosuvuuden."""
    x, y = numerot()
    opetus, testi = jaa(len(y), 0.75, np.random.default_rng(0))
    verkko = Verkko([64, 32, 10], np.random.default_rng(1))
    optimoija = SGD(verkko.parametrit(), askel=huippu, momentti=0.9)
    rng = np.random.default_rng(2)
    askelia = epookit * int(np.ceil(len(opetus) / 32))
    haviot: list[float] = []
    for _ in range(epookit):
        for i in erat(len(opetus), 32, rng):
            if aikataulu:
                optimoija.askel = kosini(len(haviot), askelia, huippu,
                                         lammittely=askelia // 20)
            optimoija.nollaa()
            havio = ristientropia(verkko(x[opetus[i]]), y[opetus[i]])
            havio.taaksepain()
            optimoija.paivita()
            haviot.append(float(havio.arvo))
    loppu = float(ristientropia(verkko(x[opetus]), y[opetus]).arvo)
    return haviot, loppu, osuvuus(verkko(x[testi]), y[testi])
# @loppu opetus


def main() -> None:
    print("askelpituus          häviö (opetus)  osuvuus (testi)")
    for nimi, huippu, aikataulu in (
            ("vakio 0.002", 0.002, False),
            ("vakio 0.05", 0.05, False),
            ("vakio 0.3", 0.3, False),
            ("vakio 1.0", 1.0, False),
            ("aikataulu, huippu 0.3", 0.3, True)):
        _, loppu, tarkkuus = opeta(huippu, aikataulu)
        print(f"{nimi:<21} {loppu:>13.2f}  {tarkkuus:>15.2f}")


if __name__ == "__main__":
    main()
