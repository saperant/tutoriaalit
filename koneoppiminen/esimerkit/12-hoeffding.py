"""Yleistysvirheen raja: yksi hypoteesi ja paras M:stä hypoteesista."""

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]


# @alku raja
def hoeffding(n: int, m: int, delta: float = 0.05) -> float:
    """Raja, jota opetus- ja todellisen virheen ero ei ylitä millään
    M hypoteesista todennäköisyydellä 1 - delta (Hoeffding + yhdisteraja).
    """
    return float(np.sqrt(np.log(2 * m / delta) / (2 * n)))
# @loppu raja


# @alku koe
def koe(n: int, m: int, toistot: int,
        rng: np.random.Generator) -> tuple[float, float]:
    """M hypoteesia, joiden jokaisen todellinen virhe on 0,5 (arvausta).
    Opetusvirhe n havainnolla on binomijakautunut. Palauttaa parhaan
    hypoteesin opetusvirheen keskiarvon ja suurimman eron 95 %:n kvantiilin.
    """
    opetusvirheet = rng.binomial(n, 0.5, size=(toistot, m)) / n
    paras = opetusvirheet.min(axis=1)
    suurin_ero = np.abs(opetusvirheet - 0.5).max(axis=1)
    return float(paras.mean()), float(np.quantile(suurin_ero, 0.95))
# @loppu koe


def main() -> None:
    rng = np.random.default_rng(12)

    # @alku ajo
    print("n = 100 havaintoa, jokaisen hypoteesin todellinen virhe 0.50")
    print("hypoteeseja  parhaan opetusvirhe  suurin ero (95 %)  raja")
    for m in (1, 10, 100, 1000, 10000):
        paras, ero = koe(100, m, 2000, rng)
        print(f"{m:11d}  {paras:19.2f}  {ero:17.2f}  {hoeffding(100, m):.2f}")

    print("M = 1000 hypoteesia, havaintojen määrä kasvaa")
    print("havaintoja  parhaan opetusvirhe  suurin ero (95 %)  raja")
    for n in (100, 1000, 10000, 100000):
        paras, ero = koe(n, 1000, 2000, rng)
        raja = hoeffding(n, 1000)
        print(f"{n:10d}  {paras:19.3f}  {ero:17.3f}  {raja:.3f}")
    # @loppu ajo


if __name__ == "__main__":
    main()
