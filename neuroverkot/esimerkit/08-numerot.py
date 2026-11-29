"""Pieni konvoluutioverkko käsin kirjoitetuille numeroille.

Verrataan kolmea mallia: softmax-regressio, täysin kytketty verkko ja
konvoluutioverkko. Lopuksi kokeillaan, mitä tapahtuu, kun testikuvia
siirretään yhden pikselin verran."""

import sys
from pathlib import Path

import numpy as np
import numpy.typing as npt

sys.path.insert(0, str(Path(__file__).resolve().parent / "04-pienverkko"))
from aineistot import jaa, numerot  # noqa: E402
from pienverkko import (  # noqa: E402
    Adam,
    Lineaarinen,
    Tensori,
    Verkko,
    erat,
    konvoluutio,
    osuvuus,
    poolaus,
    ristientropia,
)

Taulukko = npt.NDArray[np.float64]
Indeksit = npt.NDArray[np.intp]


# @alku verkko
class Konvoluutioverkko:
    """Konvoluutiokerrokset (3 x 3 -suotimet ja ReLU), poolaus ja
    täysin kytketty lähtökerros kymmeneen luokkaan.

    kanavat=[8]:     8 x 8 -> 6 x 6 -> poolaus -> 3 x 3 (8 karttaa)
    kanavat=[8, 16]: 8 x 8 -> 6 x 6 -> 4 x 4 -> kaksi poolausta -> 1 x 1"""

    def __init__(self, rng: np.random.Generator,
                 kanavat: tuple[int, ...] = (8,)) -> None:
        self.suotimet = []
        self.siirrot = []
        sisaan = 1
        for ulos in kanavat:
            hajonta = np.sqrt(2.0 / (9 * sisaan))          # He-alustus
            self.suotimet.append(
                Tensori(rng.normal(0.0, hajonta, (ulos, sisaan, 3, 3))))
            self.siirrot.append(Tensori(np.zeros((ulos, 1, 1))))
            sisaan = ulos
        self.poolauksia = len(kanavat)
        koko = 3 if len(kanavat) == 1 else 1
        self.ulos = Lineaarinen(sisaan * koko * koko, 10, rng, "xavier")

    def piirteet(self, x: Tensori | Taulukko) -> Tensori:
        """Viimeisen konvoluutiokerroksen piirrekartat."""
        h = x if isinstance(x, Tensori) else Tensori(x)
        h = h.muotoile(-1, 1, 8, 8)
        for suotimet, siirto in zip(self.suotimet, self.siirrot,
                                    strict=True):
            h = (konvoluutio(h, suotimet) + siirto).relu()
        return h

    def __call__(self, x: Tensori | Taulukko) -> Tensori:
        p = self.piirteet(x)
        for _ in range(self.poolauksia):
            p = poolaus(p)
        return self.ulos(p.muotoile(p.muoto[0], -1))

    def parametrit(self) -> list[Tensori]:
        return [*self.suotimet, *self.siirrot, *self.ulos.parametrit()]
# @loppu verkko


Malli = Verkko | Konvoluutioverkko


def siirra_oikealle(x: Taulukko) -> Taulukko:
    """Siirtää jokaista kuvaa yhden pikselin oikealle."""
    kuvat = x.reshape(-1, 8, 8)
    siirretty = np.zeros_like(kuvat)
    siirretty[:, :, 1:] = kuvat[:, :, :-1]
    return siirretty.reshape(len(x), 64)


# @alku opetus
def opeta(malli: Malli, x: Taulukko, y: Indeksit,
          epookit: int = 30) -> None:
    optimoija = Adam(malli.parametrit(), askel=0.01)
    rng = np.random.default_rng(2)
    for _ in range(epookit):
        for i in erat(len(y), 32, rng):
            optimoija.nollaa()
            ristientropia(malli(x[i]), y[i]).taaksepain()
            optimoija.paivita()
# @loppu opetus


def mallit() -> dict[str, Malli]:
    return {
        "softmax-regressio": Verkko([64, 10], np.random.default_rng(1)),
        "verkko 64-32-10": Verkko([64, 32, 10], np.random.default_rng(1)),
        "konvoluutioverkko": Konvoluutioverkko(np.random.default_rng(1)),
        "kaksi konv.kerrosta": Konvoluutioverkko(
            np.random.default_rng(1), kanavat=(8, 16)),
    }


def aineisto() -> tuple[Taulukko, Indeksit, Taulukko, Indeksit]:
    x, y = numerot()
    opetus, testi = jaa(len(y), 0.75, np.random.default_rng(0))
    return x[opetus], y[opetus], x[testi], y[testi]


def main() -> None:
    x, y, x_testi, y_testi = aineisto()
    print("malli                parametreja  osuvuus (testi)  siirretty")
    for nimi, malli in mallit().items():
        opeta(malli, x, y)
        maara = sum(p.arvo.size for p in malli.parametrit())
        print(f"{nimi:<20} {maara:>11}  "
              f"{osuvuus(malli(x_testi), y_testi):>15.2f}  "
              f"{osuvuus(malli(siirra_oikealle(x_testi)), y_testi):>9.2f}")


if __name__ == "__main__":
    main()
