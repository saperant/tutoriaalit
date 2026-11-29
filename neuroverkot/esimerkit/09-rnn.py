"""Takaisinkytketty verkko ja pitkän etäisyyden riippuvuus.

Tehtävä: jono satunnaisia merkkejä, vastaus on jonon ensimmäinen
merkki. Verkon on kuljetettava tieto tilassaan jonon alusta loppuun.
Tavallinen takaisinkytketty verkko onnistuu lyhyillä jonoilla,
portitettu (GRU) myös pitkillä."""

import sys
from pathlib import Path

import numpy as np
import numpy.typing as npt

sys.path.insert(0, str(Path(__file__).resolve().parent / "04-pienverkko"))
from pienverkko import (  # noqa: E402
    Adam,
    Lineaarinen,
    Tensori,
    alusta,
    osuvuus,
    ristientropia,
)

Indeksit = npt.NDArray[np.intp]

MERKKEJA = 4
UPOTUS = 8
TILA = 16


# @alku rnn
class Takaisinkytketty:
    """h_t = tanh(x_t Wx + h_{t-1} Wh + b). Samat painot joka askeleella."""

    def __init__(self, rng: np.random.Generator) -> None:
        self.upotus = Tensori(rng.normal(0.0, 1.0, (MERKKEJA, UPOTUS)))
        self.wx = Tensori(alusta(rng, UPOTUS, TILA, "xavier"))
        self.wh = Tensori(alusta(rng, TILA, TILA, "xavier"))
        self.b = Tensori(np.zeros(TILA))
        self.ulos = Lineaarinen(TILA, MERKKEJA, rng, "xavier")

    def askel(self, x: Tensori, h: Tensori) -> Tensori:
        return (x @ self.wx + h @ self.wh + self.b).tanh()

    def tilat(self, jonot: Indeksit) -> list[Tensori]:
        """Tila jokaisen askeleen jälkeen. jonot: (jonoja, pituus)."""
        h = Tensori(np.zeros((len(jonot), TILA)))
        tilat = []
        for t in range(jonot.shape[1]):
            h = self.askel(self.upotus[jonot[:, t]], h)
            tilat.append(h)
        return tilat

    def __call__(self, jonot: Indeksit) -> Tensori:
        return self.ulos(self.tilat(jonot)[-1])

    def parametrit(self) -> list[Tensori]:
        return [self.upotus, self.wx, self.wh, self.b,
                *self.ulos.parametrit()]
# @loppu rnn


# @alku gru
class Portitettu(Takaisinkytketty):
    """GRU: päivitysportti z päättää, kuinka paljon vanhaa tilaa
    säilytetään, ja nollausportti r, kuinka paljon sitä käytetään
    uuden ehdokkaan laskemiseen."""

    def __init__(self, rng: np.random.Generator) -> None:
        super().__init__(rng)
        self.portti_x = Tensori(alusta(rng, UPOTUS, 2 * TILA, "xavier"))
        self.portti_h = Tensori(alusta(rng, TILA, 2 * TILA, "xavier"))
        # Päivitysportin vakiotermi on aluksi negatiivinen: z on pieni,
        # joten tila oletuksena säilyy askeleesta toiseen.
        self.portti_b = Tensori(np.concatenate([np.full(TILA, -2.0),
                                                np.zeros(TILA)]))

    def askel(self, x: Tensori, h: Tensori) -> Tensori:
        portit = (x @ self.portti_x + h @ self.portti_h
                  + self.portti_b).sigmoidi()
        z, r = portit[:, :TILA], portit[:, TILA:]
        ehdokas = (x @ self.wx + (r * h) @ self.wh + self.b).tanh()
        return (1.0 - z) * h + z * ehdokas

    def parametrit(self) -> list[Tensori]:
        return [*super().parametrit(), self.portti_x, self.portti_h,
                self.portti_b]
# @loppu gru


# @alku gradientti
def gradientti_ajassa(malli: Takaisinkytketty, pituus: int) -> list[float]:
    """Häviön gradientin normi jokaisen askeleen tilan suhteen. Kertoo,
    kuinka voimakkaasti askeleen t tila vaikuttaa lopputulokseen."""
    rng = np.random.default_rng(5)
    jonot = rng.integers(0, MERKKEJA, (64, pituus))
    tilat = malli.tilat(jonot)
    ristientropia(malli.ulos(tilat[-1]), jonot[:, 0]).taaksepain()
    return [float(np.linalg.norm(h.grad)) for h in tilat]
# @loppu gradientti


# @alku opetus
def opeta(malli: Takaisinkytketty, pituus: int,
          askelia: int = 600) -> float:
    """Opettaa mallin tuoreilla satunnaisjonoilla ja palauttaa
    osuvuuden uusilla jonoilla."""
    optimoija = Adam(malli.parametrit(), askel=0.01)
    rng = np.random.default_rng(3)
    for _ in range(askelia):
        jonot = rng.integers(0, MERKKEJA, (32, pituus))
        optimoija.nollaa()
        ristientropia(malli(jonot), jonot[:, 0]).taaksepain()
        optimoija.paivita()
    testi = rng.integers(0, MERKKEJA, (500, pituus))
    return osuvuus(malli(testi), testi[:, 0])
# @loppu opetus


def sanallinen(tulos: float) -> str:
    """Osuvuus luokkana: lähellä arvausta oleva tarkka luku riippuu
    sattumasta eikä kerro mitään."""
    if tulos > 0.99:
        return "yli 0.99"
    return "alle 0.35" if tulos < 0.35 else f"{tulos:.2f}"


def main() -> None:
    print("gradientin normi tilan suhteen ennen opetusta (jono 30)")
    print("malli             askel 1   askel 15   askel 30")
    for nimi, luokka in (("takaisinkytketty", Takaisinkytketty),
                         ("portitettu (GRU)", Portitettu)):
        g = gradientti_ajassa(luokka(np.random.default_rng(1)), 30)
        print(f"{nimi:<16} {g[0]:>8.0e}  {g[14]:>9.0e}  {g[29]:>9.0e}")
    print()
    print("osuvuus opetuksen jälkeen (arvaus 0.25)")
    print("malli             jono 5     jono 30")
    for nimi, luokka in (("takaisinkytketty", Takaisinkytketty),
                         ("portitettu (GRU)", Portitettu)):
        tulokset = [opeta(luokka(np.random.default_rng(1)), pituus)
                    for pituus in (5, 30)]
        print(f"{nimi:<16}  {sanallinen(tulokset[0]):<9}  "
              f"{sanallinen(tulokset[1])}")


if __name__ == "__main__":
    main()
