"""Ylisovitus oppimiskäyrillä ja aikainen pysäytys.

Leveä verkko, 300 opetusesimerkkiä ja joka neljännessä väärä luokka:
opetushäviö menee nollaan, koska verkko opettelee virheetkin ulkoa,
ja validointihäviö kääntyy nousuun. Paras malli on se, jolla
validointihäviö oli pienin."""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent / "04-pienverkko"))
from aineistot import kohinaiset_numerot  # noqa: E402
from pienverkko import (  # noqa: E402
    Adam,
    Verkko,
    erat,
    osuvuus,
    ristientropia,
)


# @alku opetus
def opeta(epookit: int = 200) -> dict[str, list[float]]:
    """Opettaa verkon ja kirjaa häviöt ja validointiosuvuuden joka
    epookilta."""
    x, y, x_val, y_val, _, _ = kohinaiset_numerot()
    verkko = Verkko([64, 128, 10], np.random.default_rng(1))
    optimoija = Adam(verkko.parametrit(), askel=0.003)
    rng = np.random.default_rng(2)
    loki: dict[str, list[float]] = {"opetus": [], "validointi": [],
                                    "osuvuus": []}
    for _ in range(epookit):
        for i in erat(len(y), 16, rng):
            optimoija.nollaa()
            ristientropia(verkko(x[i]), y[i]).taaksepain()
            optimoija.paivita()
        loki["opetus"].append(float(ristientropia(verkko(x), y).arvo))
        ulos = verkko(x_val)
        loki["validointi"].append(float(ristientropia(ulos, y_val).arvo))
        loki["osuvuus"].append(osuvuus(ulos, y_val))
    return loki
# @loppu opetus


# @alku pysaytys
def pysaytys(validointi: list[float], karsivallisyys: int) -> int:
    """Aikainen pysäytys: lopetetaan, kun validointihäviö ei ole
    parantunut karsivallisyys epookkiin. Palauttaa parhaan epookin."""
    paras = 0
    for epookki, havio in enumerate(validointi):
        if havio < validointi[paras]:
            paras = epookki
        elif epookki - paras >= karsivallisyys:
            break
    return paras
# @loppu pysaytys


def main() -> None:
    loki = opeta()
    paras = pysaytys(loki["validointi"], karsivallisyys=20)
    print("epookki  häviö (opetus)  häviö (validointi)  osuvuus (val.)")
    for epookki in (1, 5, paras + 1, 50, 200):
        merkki = "  <- pienin" if epookki == paras + 1 else ""
        print(f"{epookki:>7}  {loki['opetus'][epookki - 1]:>14.2f}  "
              f"{loki['validointi'][epookki - 1]:>18.2f}  "
              f"{loki['osuvuus'][epookki - 1]:>14.2f}{merkki}")
    print()
    print(f"aikainen pysäytys valitsee epookin {paras + 1}")


if __name__ == "__main__":
    main()
