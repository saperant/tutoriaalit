"""Gradienttimenetelmä, momentti ja Adam.

Ensin kapea laakso, jossa erot näkyvät puhtaimmillaan, sitten sama
vertailu numeroita luokittelevalla verkolla."""

import sys
from pathlib import Path

import numpy as np
import numpy.typing as npt

sys.path.insert(0, str(Path(__file__).resolve().parent / "04-pienverkko"))
from aineistot import jaa, numerot  # noqa: E402
from pienverkko import (  # noqa: E402
    SGD,
    Adam,
    Tensori,
    Verkko,
    erat,
    ristientropia,
)

Taulukko = npt.NDArray[np.float64]
Optimoija = SGD | Adam


# @alku laakso
KAAREVUUS = np.array([1.0, 100.0])


def laakso(optimoija: Optimoija, w: Tensori, raja: float = 1e-6,
           enintaan: int = 5000) -> tuple[int, list[Taulukko]]:
    """Minimoi funktiota f(w) = (w1^2 + 100 w2^2) / 2. Palauttaa
    askelten määrän, jolla f alittaa rajan, ja kuljetun polun."""
    polku = [w.arvo.copy()]
    for askel in range(1, enintaan + 1):
        optimoija.nollaa()
        f = (w * w * Tensori(KAAREVUUS)).summa() * 0.5
        f.taaksepain()
        optimoija.paivita()
        polku.append(w.arvo.copy())
        if 0.5 * float(np.sum(KAAREVUUS * w.arvo ** 2)) < raja:
            return askel, polku
    return enintaan, polku


def laaksokokeet() -> dict[str, tuple[int, list[Taulukko]]]:
    tulokset = {}
    for nimi in ("gradienttimenetelmä", "momentti 0.9", "Adam"):
        w = Tensori(np.array([-4.0, 1.0]))
        optimoija: Optimoija
        if nimi == "Adam":
            optimoija = Adam([w], askel=0.3, b1=0.9, b2=0.99)
        else:
            optimoija = SGD([w], askel=0.018,
                            momentti=0.9 if "momentti" in nimi else 0.0)
        tulokset[nimi] = laakso(optimoija, w)
    return tulokset
# @loppu laakso


# @alku verkko
def opeta(optimoija_nimi: str, epookit: int = 10) -> list[float]:
    """Opettaa saman verkon samasta alkutilasta ja samoilla erillä.
    Palauttaa opetushäviön jokaisen epookin jälkeen."""
    x, y = numerot()
    opetus, _ = jaa(len(y), 0.75, np.random.default_rng(0))
    verkko = Verkko([64, 32, 10], np.random.default_rng(1))
    valinnat: dict[str, Optimoija] = {
        "SGD": SGD(verkko.parametrit(), askel=0.05),
        "momentti 0.9": SGD(verkko.parametrit(), askel=0.05, momentti=0.9),
        "Adam": Adam(verkko.parametrit(), askel=0.01),
    }
    optimoija = valinnat[optimoija_nimi]
    rng = np.random.default_rng(2)
    kayra = []
    for _ in range(epookit):
        for i in erat(len(opetus), 32, rng):
            optimoija.nollaa()
            ristientropia(verkko(x[opetus[i]]), y[opetus[i]]).taaksepain()
            optimoija.paivita()
        kayra.append(float(ristientropia(verkko(x[opetus]),
                                         y[opetus]).arvo))
    return kayra
# @loppu verkko


def main() -> None:
    print("laakso: askelia, kunnes f < 1e-6")
    for nimi, (askelia, _) in laaksokokeet().items():
        print(f"  {nimi:<20} {askelia:>5}")
    print()
    print("verkko: opetushäviö epookin jälkeen")
    print("  optimoija        1     3    10")
    for nimi in ("SGD", "momentti 0.9", "Adam"):
        k = opeta(nimi)
        print(f"  {nimi:<12} {k[0]:>5.2f} {k[2]:>5.2f} {k[9]:>5.2f}")


if __name__ == "__main__":
    main()
