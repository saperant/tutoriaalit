"""Vastakkaisesimerkki: pieni, tarkoin valittu muutos kuvaan saa
verkon erehtymään.

Sama gradientti, jolla verkkoa opetetaan, kertoo myös, mihin suuntaan
syötettä pitää muuttaa, jotta häviö kasvaa nopeimmin. Vertailuna
samansuuruinen satunnainen muutos, joka ei juuri haittaa."""

import sys
from pathlib import Path

import numpy as np
import numpy.typing as npt

sys.path.insert(0, str(Path(__file__).resolve().parent / "04-pienverkko"))
from aineistot import jaa, numerot  # noqa: E402
from pienverkko import (  # noqa: E402
    Adam,
    Tensori,
    Verkko,
    erat,
    osuvuus,
    ristientropia,
)

Taulukko = npt.NDArray[np.float64]
Indeksit = npt.NDArray[np.intp]


# @alku gradientti
def syotteen_gradientti(verkko: Verkko, x: Taulukko,
                        y: Indeksit) -> Taulukko:
    """Häviön gradientti syötteen (ei painojen) suhteen. Häviö on
    havaintojen summa, joten jokainen rivi on oman kuvansa gradientti."""
    syote = Tensori(x)
    (ristientropia(verkko(syote), y) * float(len(y))).taaksepain()
    return syote.grad
# @loppu gradientti


# @alku hyokkays
def vastakkainen(verkko: Verkko, x: Taulukko, y: Indeksit,
                 eps: float) -> Taulukko:
    """Jokaista pikseliä muutetaan eps:n verran siihen suuntaan, joka
    kasvattaa häviötä. Pikselit pidetään välillä 0–1."""
    suunta = np.sign(syotteen_gradientti(verkko, x, y))
    return np.clip(x + eps * suunta, 0.0, 1.0)


def satunnainen(x: Taulukko, eps: float,
                rng: np.random.Generator) -> Taulukko:
    """Yhtä suuri muutos, mutta suunta arvotaan."""
    suunta = rng.choice(np.array([-1.0, 1.0]), size=x.shape)
    return np.clip(x + eps * suunta, 0.0, 1.0)
# @loppu hyokkays


def opetettu() -> tuple[Verkko, Taulukko, Indeksit]:
    """Opettaa verkon 64-32-10 ja palauttaa sen ja testijoukon."""
    x, y = numerot()
    opetus, testi = jaa(len(y), 0.75, np.random.default_rng(0))
    verkko = Verkko([64, 32, 10], np.random.default_rng(1))
    optimoija = Adam(verkko.parametrit(), askel=0.01)
    rng = np.random.default_rng(2)
    for _ in range(30):
        for i in erat(len(opetus), 32, rng):
            optimoija.nollaa()
            ristientropia(verkko(x[opetus[i]]), y[opetus[i]]).taaksepain()
            optimoija.paivita()
    return verkko, x[testi], y[testi]


def main() -> None:
    verkko, x, y = opetettu()
    rng = np.random.default_rng(3)
    print("muutos / pikseli  osuvuus: satunnainen  vastakkainen")
    for eps in (0.0, 0.05, 0.1, 0.2):
        kohina = osuvuus(verkko(satunnainen(x, eps, rng)), y)
        hyokkays = osuvuus(verkko(vastakkainen(verkko, x, y, eps)), y)
        print(f"{eps:>16.2f}  {kohina:>20.2f}  {hyokkays:>12.2f}")


if __name__ == "__main__":
    main()
