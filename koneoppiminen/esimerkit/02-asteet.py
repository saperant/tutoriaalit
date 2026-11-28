"""Opetus-, validointi- ja testijoukko: polynomin asteen valinta."""

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]


def kohde(x: Taulukko) -> Taulukko:
    """Tuntematon riippuvuus, jota mallin pitäisi oppia."""
    return np.asarray(np.sin(2.5 * x) + 0.4 * x, dtype=np.float64)


def aineisto(n: int, rng: np.random.Generator) -> tuple[Taulukko, Taulukko]:
    x = rng.uniform(-2.0, 2.0, n)
    return x, kohde(x) + rng.normal(0.0, 0.3, n)


# @alku jako
def jaa(n: int, osuudet: tuple[float, float, float],
        rng: np.random.Generator) -> tuple[npt.NDArray[np.intp], ...]:
    """Jakaa indeksit 0..n-1 satunnaisesti kolmeen erilliseen joukkoon."""
    jarjestys = rng.permutation(n)
    a = round(osuudet[0] * n)
    b = a + round(osuudet[1] * n)
    return jarjestys[:a], jarjestys[a:b], jarjestys[b:]
# @loppu jako


# @alku sovitus
def sovita(x: Taulukko, y: Taulukko, aste: int) -> np.polynomial.Polynomial:
    # Polynomial.fit skaalaa x:n välille [-1, 1], joten korkeakin aste
    # pysyy numeerisesti hallinnassa.
    return np.polynomial.Polynomial.fit(x, y, aste)


def rmse(malli: np.polynomial.Polynomial, x: Taulukko, y: Taulukko) -> float:
    return float(np.sqrt(np.mean((malli(x) - y) ** 2)))
# @loppu sovitus


def main() -> None:
    # @alku valinta
    rng = np.random.default_rng(7)
    x, y = aineisto(100, rng)
    opetus, validointi, testi = jaa(len(x), (0.4, 0.3, 0.3), rng)
    print("aste  opetus  validointi")
    virheet = {}
    for aste in (1, 2, 3, 5, 7, 9, 12, 15, 20):
        malli = sovita(x[opetus], y[opetus], aste)
        virheet[aste] = rmse(malli, x[validointi], y[validointi])
        print(f"{aste:4d}  {rmse(malli, x[opetus], y[opetus]):6.2f}"
              f"  {virheet[aste]:10.2f}")
    paras = min(virheet, key=lambda a: virheet[a])
    # @loppu valinta
    # @alku testi
    malli = sovita(x[opetus], y[opetus], paras)
    print(f"valittu aste {paras}: testivirhe "
          f"{rmse(malli, x[testi], y[testi]):.2f} (kohina 0.30)")
    # @loppu testi


if __name__ == "__main__":
    main()
