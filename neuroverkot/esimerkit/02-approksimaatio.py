"""Yhden piilokerroksen verkko funktion approksimoijana.

Piilokerroksen painot arvotaan ja vain ulostulokerros sovitetaan
pienimmän neliösumman menetelmällä. Näin nähdään, mitä verkko pystyy
esittämään, ilman että opetuksen onnistuminen sekoittuu asiaan."""

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]


def kohde(x: Taulukko) -> Taulukko:
    return np.asarray(np.sin(2.0 * np.pi * x) + 0.5 * x)


# @alku sovitus
def piilokerros(x: Taulukko, w: Taulukko, b: Taulukko) -> Taulukko:
    """Piilokerroksen ulostulot: yksi sarake jokaista neuronia kohti."""
    return np.asarray(np.tanh(np.outer(x, w) + b))


def sovita(leveys: int, rng: np.random.Generator
           ) -> tuple[Taulukko, Taulukko, Taulukko]:
    """Arpoo piilokerroksen ja ratkaisee ulostulokerroksen painot c
    harjanneregressiolla: min ||H c - y||^2 + lambda ||c||^2."""
    x = np.linspace(-1.0, 1.0, 200)
    w = rng.normal(0.0, 4.0, leveys)
    b = rng.uniform(-4.0, 4.0, leveys)
    h = piilokerros(x, w, b)
    c = np.linalg.solve(h.T @ h + 1e-6 * np.eye(leveys),
                        h.T @ kohde(x))
    return w, b, c
# @loppu sovitus


def suurin_virhe(x: Taulukko, w: Taulukko, b: Taulukko,
                 c: Taulukko) -> float:
    return float(np.max(np.abs(piilokerros(x, w, b) @ c - kohde(x))))


# @alku ajo
def main() -> None:
    sisalla = np.linspace(-1.0, 1.0, 1001)
    ulkona = np.linspace(1.5, 2.0, 101)
    print("leveys  suurin virhe välillä [-1, 1]  välillä [1.5, 2]")
    for leveys in (2, 4, 8, 16, 64):
        w, b, c = sovita(leveys, np.random.default_rng(3))
        print(f"{leveys:>6}  {suurin_virhe(sisalla, w, b, c):>28.2f}"
              f"  {suurin_virhe(ulkona, w, b, c):>16.1f}")
# @loppu ajo


if __name__ == "__main__":
    main()
