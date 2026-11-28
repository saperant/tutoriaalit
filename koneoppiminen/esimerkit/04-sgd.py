"""Stokastinen gradienttimenetelmä: erän koko ja pienenevä askel."""

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]


def aineisto(n: int, rng: np.random.Generator) -> tuple[Taulukko, Taulukko]:
    """Viisi vakioitua piirrettä ja lineaarinen vaste, jossa on kohinaa."""
    x = rng.normal(0.0, 1.0, (n, 5))
    w = np.array([3.0, -2.0, 0.5, 0.0, 1.5])
    y = 4.0 + x @ w + rng.normal(0.0, 1.0, n)
    return np.hstack([np.ones((n, 1)), x]), y


def havio(a: Taulukko, y: Taulukko, w: Taulukko) -> float:
    return float(np.mean((a @ w - y) ** 2) / 2)


# @alku sgd
def sgd(a: Taulukko, y: Taulukko, eran_koko: int, kierrokset: int,
        askel0: float, rng: np.random.Generator) -> list[float]:
    """Käy aineiston läpi satunnaisessa järjestyksessä erä kerrallaan.
    Palauttaa häviön jokaisen läpikäynnin (epookin) jälkeen."""
    n = len(y)
    w = np.zeros(a.shape[1])
    haviot = []
    paivitys = 0
    for _ in range(kierrokset):
        jarjestys = rng.permutation(n)
        for alku in range(0, n, eran_koko):
            era = jarjestys[alku:alku + eran_koko]
            g = a[era].T @ (a[era] @ w - y[era]) / len(era)
            paivitys += 1
            # Askel pienenee, jotta gradientin kohina ei jää heiluttamaan
            # ratkaisua minimin ympärillä.
            w = w - askel0 / (1 + 0.01 * paivitys) * g
        haviot.append(havio(a, y, w))
    return haviot
# @loppu sgd


def main() -> None:
    rng = np.random.default_rng(21)
    a, y = aineisto(2000, rng)
    paras = havio(a, y, np.linalg.lstsq(a, y, rcond=None)[0])
    # @alku vertailu
    print(f"pienin mahdollinen häviö {paras:.3f}")
    print("erän koko  päivityksiä/epookki  häviö 1., 2. ja 5. epookin"
          " jälkeen")
    for eran_koko, askel0 in ((2000, 0.5), (32, 0.1), (1, 0.02)):
        h = sgd(a, y, eran_koko, 5, askel0, np.random.default_rng(1))
        print(f"{eran_koko:9d}  {-(-len(y) // eran_koko):19d}"
              f"  {h[0]:.3f}  {h[1]:.3f}  {h[4]:.3f}")
    # @loppu vertailu


if __name__ == "__main__":
    main()
