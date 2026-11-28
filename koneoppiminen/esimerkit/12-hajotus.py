"""VC-ulottuvuus kokeellisesti: montako pistettä suora pystyy hajottamaan."""

from itertools import product

import numpy as np
import numpy.typing as npt
from scipy.optimize import linprog

Taulukko = npt.NDArray[np.float64]


# @alku erottuva
def erottuva(x: Taulukko, y: Taulukko) -> bool:
    """Onko olemassa w ja b, joilla y_i (w . x_i + b) >= 1 kaikilla i?
    Ehto on lineaarinen, joten kysymys on lineaarisen ohjelman käypyys."""
    n, d = x.shape
    a = -y[:, None] * np.hstack([x, np.ones((n, 1))])
    tulos = linprog(np.zeros(d + 1), A_ub=a, b_ub=-np.ones(n),
                    bounds=[(None, None)] * (d + 1))
    return bool(tulos.status == 0)


def toteutuvia(x: Taulukko) -> int:
    """Kuinka moni pisteiden 2^n merkinnästä onnistuu lineaarisella
    luokittimella. Jos kaikki, luokitin hajottaa pistejoukon."""
    return sum(erottuva(x, np.array(merkit, dtype=np.float64))
               for merkit in product((-1.0, 1.0), repeat=len(x)))
# @loppu erottuva


def main() -> None:
    # @alku taso
    kolmio = np.array([[0.0, 0.0], [1.0, 0.0], [0.0, 1.0]])
    jana = np.array([[0.0, 0.0], [1.0, 1.0], [2.0, 2.0]])
    nelio = np.array([[0.0, 0.0], [1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
    print(f"3 pistettä kolmiona:  {toteutuvia(kolmio)} / 8 merkintää")
    print(f"3 pistettä suoralla:  {toteutuvia(jana)} / 8")
    print(f"4 pistettä neliönä:   {toteutuvia(nelio)} / 16")
    rng = np.random.default_rng(12)
    paras = max(toteutuvia(rng.normal(size=(4, 2))) for _ in range(200))
    print(f"200 satunnaista 4 pisteen joukkoa: enintään {paras} / 16")
    # @loppu taso

    # @alku ulottuvuus
    print(" d  pisteitä  hajotettuja joukkoja 20:stä")
    for d in (2, 3, 5):
        for n in (d + 1, d + 2):
            hajotetut = sum(
                toteutuvia(rng.normal(size=(n, d))) == 2 ** n
                for _ in range(20))
            print(f"{d:2d}  {n:8d}  {hajotetut:2d}")
    # @loppu ulottuvuus


if __name__ == "__main__":
    main()
