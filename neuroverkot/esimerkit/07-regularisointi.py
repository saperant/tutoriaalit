"""Regularisointikeinot samassa tehtävässä kuin edellä: painojen
vaimennus, dropout ja datan lisäys erikseen ja yhdessä."""

import sys
from pathlib import Path

import numpy as np
import numpy.typing as npt

sys.path.insert(0, str(Path(__file__).resolve().parent / "04-pienverkko"))
from aineistot import kohinaiset_numerot  # noqa: E402
from pienverkko import (  # noqa: E402
    Adam,
    Lineaarinen,
    Tensori,
    erat,
    osuvuus,
    pudotus,
    ristientropia,
)

Taulukko = npt.NDArray[np.float64]


# @alku lisays
def siirra(x: Taulukko, rng: np.random.Generator) -> Taulukko:
    """Datan lisäys: jokaista 8 x 8 -kuvaa siirretään satunnaisesti
    enintään yksi pikseli kumpaankin suuntaan. Numero pysyy samana."""
    kuvat = np.pad(x.reshape(-1, 8, 8), ((0, 0), (1, 1), (1, 1)))
    tulos = np.empty((len(x), 8, 8))
    for k, (dy, dx) in enumerate(rng.integers(0, 3, (len(x), 2))):
        tulos[k] = kuvat[k, dy:dy + 8, dx:dx + 8]
    return tulos.reshape(len(x), 64)
# @loppu lisays


# @alku koe
def koe(vaimennus: float = 0.0, pudotusosuus: float = 0.0,
        lisays: bool = False, epookit: int = 150) -> tuple[float, float]:
    """Opettaa verkon 64-128-10 ja palauttaa osuvuuden (kohinaisessa)
    opetusjoukossa ja puhtaassa testijoukossa."""
    x, y, _, _, x_testi, y_testi = kohinaiset_numerot()
    alku = np.random.default_rng(1)
    piilo = Lineaarinen(64, 128, alku)
    ulos = Lineaarinen(128, 10, alku)

    def verkko(syote: Taulukko, opetus: bool) -> Tensori:
        h = piilo(Tensori(syote)).relu()
        return ulos(pudotus(h, pudotusosuus, rng, opetus))

    optimoija = Adam(piilo.parametrit() + ulos.parametrit(), askel=0.003,
                     vaimennus=vaimennus)
    rng = np.random.default_rng(2)
    for _ in range(epookit):
        for i in erat(len(y), 16, rng):
            syote = siirra(x[i], rng) if lisays else x[i]
            optimoija.nollaa()
            ristientropia(verkko(syote, True), y[i]).taaksepain()
            optimoija.paivita()
    return (osuvuus(verkko(x, False), y),
            osuvuus(verkko(x_testi, False), y_testi))
# @loppu koe


def main() -> None:
    print("keino                   osuvuus: opetus  testi")
    for nimi, asetukset in (
            ("ei regularisointia", {}),
            ("painojen vaimennus", {"vaimennus": 1.0}),
            ("dropout 0.5", {"pudotusosuus": 0.5}),
            ("datan lisäys", {"lisays": True}),
            ("kaikki kolme", {"vaimennus": 1.0, "pudotusosuus": 0.5,
                              "lisays": True})):
        opetus, testi = koe(**asetukset)
        print(f"{nimi:<22} {opetus:>16.2f}  {testi:>5.2f}")


if __name__ == "__main__":
    main()
