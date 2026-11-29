"""Oma automaattinen derivointi käytössä: lauseke, gradientin
tarkistus kaikille operaatioille ja verkon opetus."""

from collections.abc import Callable

import numpy as np
from aineistot import kaaret
from pienverkko import (
    SGD,
    Tensori,
    Verkko,
    gradientin_tarkistus,
    kerrosnormalisointi,
    konvoluutio,
    poolaus,
    ristientropia,
    softmax,
)


# @alku lauseke
def lauseke() -> None:
    """f(a, b) = tanh(a * b + a). Derivaatat tulevat graafista."""
    a = Tensori(2.0, nimi="a")
    b = Tensori(-0.5, nimi="b")
    f = (a * b + a).tanh()
    f.taaksepain()
    print(f"f = {float(f.arvo):.4f}")
    print(f"df/da = {float(a.grad):.4f}, df/db = {float(b.grad):.4f}")
    print(f"solmuja graafissa: {len(f.jarjestys())}")
# @loppu lauseke


# @alku tarkistus
def tarkista_operaatiot() -> None:
    """Jokaisen operaation derivaatta verrataan differenssiin."""
    rng = np.random.default_rng(0)
    a = Tensori(rng.normal(size=(3, 4)))
    b = Tensori(rng.normal(size=(4, 2)))
    c = Tensori(rng.uniform(0.5, 1.5, size=(3, 4)))
    v = Tensori(rng.normal(size=4))
    kuva = Tensori(rng.normal(size=(2, 2, 6, 6)))
    suodin = Tensori(rng.normal(size=(3, 2, 3, 3)))
    luokat = np.array([0, 3, 1])
    paino = Tensori(rng.normal(size=(3, 4)))
    operaatiot: dict[str, tuple[Callable[[], Tensori], list[Tensori]]] = {
        "summa ja yleislähetys": (lambda: (a + v).summa(), [a, v]),
        "tulo": (lambda: (a * c).summa(), [a, c]),
        "matriisitulo": (lambda: ((a @ b) * (a @ b)).summa(), [a, b]),
        "jako ja potenssi": (lambda: (a / c + c ** 3.0).summa(), [a, c]),
        "tanh": (lambda: (a.tanh() * paino).summa(), [a]),
        "sigmoidi": (lambda: (a.sigmoidi() * paino).summa(), [a]),
        "relu": (lambda: (a.relu() * paino).summa(), [a]),
        "exp ja log": (lambda: (a.exp() + c.log()).summa(), [a, c]),
        "keskiarvo akselilla": (
            lambda: (a.keskiarvo(0) * v).summa(), [a, v]),
        "poiminta": (lambda: (a[np.array([0, 0, 2])] * paino).summa(), [a]),
        "softmax": (lambda: (softmax(a) * paino).summa(), [a]),
        "ristientropia": (lambda: ristientropia(a, luokat), [a]),
        "kerrosnormalisointi": (
            lambda: (kerrosnormalisointi(a, c, v) * paino).summa(),
            [a, c, v]),
        "konvoluutio": (
            lambda: (konvoluutio(kuva, suodin) ** 2.0).summa(),
            [kuva, suodin]),
        "poolaus": (lambda: (poolaus(kuva) ** 2.0).summa(), [kuva]),
    }
    for nimi, (havio, parametrit) in operaatiot.items():
        virhe = gradientin_tarkistus(havio, parametrit)
        print(f"{nimi:<22} {'ok' if virhe < 1e-6 else 'VIRHE'}")
# @loppu tarkistus


# @alku opetus
def opeta_verkko() -> None:
    rng = np.random.default_rng(1)
    x, y = kaaret(400, 0.15, rng)
    x_opetus, y_opetus, x_testi, y_testi = x[:300], y[:300], x[300:], y[300:]
    verkko = Verkko([2, 16, 16, 2], np.random.default_rng(2), "tanh")
    optimoija = SGD(verkko.parametrit(), askel=0.3)
    erat = np.random.default_rng(3)
    for _ in range(200):
        jarjestys = erat.permutation(len(y_opetus))
        # @alku silmukka
        for alku in range(0, len(y_opetus), 32):
            i = jarjestys[alku:alku + 32]
            optimoija.nollaa()
            havio = ristientropia(verkko(x_opetus[i]), y_opetus[i])
            havio.taaksepain()
            optimoija.paivita()
        # @loppu silmukka
    havio = ristientropia(verkko(x_opetus), y_opetus)
    osuvuus = np.mean(verkko(x_testi).arvo.argmax(axis=1) == y_testi)
    print(f"häviö (opetus) {float(havio.arvo):.2f},"
          f" osuvuus (testi) {osuvuus:.2f}")
# @loppu opetus


def main() -> None:
    lauseke()
    print()
    tarkista_operaatiot()
    print()
    opeta_verkko()


if __name__ == "__main__":
    main()
