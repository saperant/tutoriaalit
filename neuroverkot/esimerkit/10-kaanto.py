"""Itsehuomio oppii kääntämään jonon.

Tulosteen paikassa i pitää olla syötteen paikan pituus-1-i merkki.
Yksi itsehuomiokerros riittää, jos malli tietää merkkien paikat. Ilman
paikkatietoa tehtävä on mahdoton."""

import sys
from pathlib import Path

import numpy as np
import numpy.typing as npt

sys.path.insert(0, str(Path(__file__).resolve().parent / "04-pienverkko"))
from pienverkko import (  # noqa: E402
    Adam,
    Itsehuomio,
    Lineaarinen,
    Tensori,
    osuvuus,
    ristientropia,
)

Taulukko = npt.NDArray[np.float64]
Indeksit = npt.NDArray[np.intp]

MERKKEJA = 8
PITUUS = 8
D = 32


# @alku malli
class Kaantaja:
    """Upotus (+ paikkaupotus), itsehuomio ja luokittelu merkeiksi."""

    def __init__(self, paikat: bool, rng: np.random.Generator) -> None:
        self.merkit = Tensori(rng.normal(0.0, 1.0, (MERKKEJA, D)))
        self.paikat = Tensori(rng.normal(0.0, 1.0, (PITUUS, D)))
        self.kayta_paikkoja = paikat
        self.huomio = Itsehuomio(D, rng)
        self.ulos = Lineaarinen(D, MERKKEJA, rng, "xavier")

    def __call__(self, jonot: Indeksit) -> Tensori:
        x = self.merkit[jonot]                  # (jonoja, pituus, D)
        if self.kayta_paikkoja:
            x = x + self.paikat                 # sama kaikille jonoille
        return self.ulos(self.huomio(x))        # (jonoja, pituus, merkit)

    def parametrit(self) -> list[Tensori]:
        return [self.merkit, self.paikat, *self.huomio.parametrit(),
                *self.ulos.parametrit()]
# @loppu malli


# @alku opetus
def opeta(paikat: bool, askelia: int = 1500) -> tuple[Kaantaja, float]:
    malli = Kaantaja(paikat, np.random.default_rng(1))
    optimoija = Adam(malli.parametrit(), askel=0.003)
    rng = np.random.default_rng(2)
    for _ in range(askelia):
        jonot = rng.integers(0, MERKKEJA, (32, PITUUS))
        optimoija.nollaa()
        ristientropia(malli(jonot), jonot[:, ::-1]).taaksepain()
        optimoija.paivita()
    testi = rng.integers(0, MERKKEJA, (500, PITUUS))
    return malli, osuvuus(malli(testi), testi[:, ::-1])
# @loppu opetus


def huomiopainot(malli: Kaantaja) -> Taulukko:
    """Huomiopainojen keskiarvo sadan satunnaisjonon yli."""
    jonot = np.random.default_rng(4).integers(0, MERKKEJA, (100, PITUUS))
    malli(jonot)
    return np.asarray(malli.huomio.painot.mean(axis=0))


def main() -> None:
    malli, tulos = opeta(paikat=True)
    esimerkki = np.array([[3, 1, 4, 1, 5, 2, 6, 7]])
    ennuste = malli(esimerkki).arvo.argmax(axis=-1)[0]
    print("syöte:  ", " ".join(str(m) for m in esimerkki[0]))
    print("ennuste:", " ".join(str(m) for m in ennuste))
    print("osuvuus paikkatiedolla yli 0.99:",
          "kyllä" if tulos > 0.99 else "ei")
    painot = huomiopainot(malli)
    print("paikka, jota kukin tulosteen paikka katsoo eniten:",
          " ".join(str(p) for p in painot.argmax(axis=1)))
    print("pienin näistä painoista yli 0.9:",
          "kyllä" if painot.max(axis=1).min() > 0.9 else "ei")
    _, ilman = opeta(paikat=False)
    print("osuvuus ilman paikkatietoa alle 0.5:",
          "kyllä" if ilman < 0.5 else "ei")


if __name__ == "__main__":
    main()
