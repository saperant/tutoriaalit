"""XOR: tehtävä, jota yksi neuroni ei ratkaise mutta kaksi kerrosta
ratkaisee."""

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]

X = np.array([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]])
Y = np.array([0.0, 1.0, 1.0, 0.0])


# @alku lineaarinen
def paras_lineaarinen() -> float:
    """Käy läpi tiheän joukon suoria w1 x1 + w2 x2 + b = 0 ja palauttaa
    parhaan osuvuuden, jonka jokin niistä saavuttaa neljässä pisteessä."""
    arvot = np.linspace(-2.0, 2.0, 41)
    paras = 0.0
    for w1 in arvot:
        for w2 in arvot:
            for b in arvot:
                ennuste = (X @ np.array([w1, w2]) + b > 0.0)
                paras = max(paras, float(np.mean(ennuste == (Y > 0.5))))
    return paras
# @loppu lineaarinen


# @alku verkko
W1 = np.array([[1.0, 1.0],
               [1.0, 1.0]])       # sarake = yhden piiloneuronin painot
B1 = np.array([0.0, -1.0])
W2 = np.array([1.0, -2.0])


def relu(z: Taulukko) -> Taulukko:
    return np.maximum(z, 0.0)


def verkko(x: Taulukko) -> tuple[Taulukko, Taulukko]:
    h = relu(x @ W1 + B1)         # h1 = relu(x1 + x2), h2 = relu(x1+x2-1)
    return h, h @ W2              # y = h1 - 2 h2
# @loppu verkko


# @alku lineaarinenyhdistelma
def ilman_aktivointia() -> bool:
    """Kaksi lineaarista kerrosta peräkkäin on yksi lineaarinen kerros."""
    rng = np.random.default_rng(0)
    a, b1 = rng.normal(size=(2, 5)), rng.normal(size=5)
    c, b2 = rng.normal(size=(5, 3)), rng.normal(size=3)
    x = rng.normal(size=(10, 2))
    kaksi_kerrosta = (x @ a + b1) @ c + b2
    yksi_kerros = x @ (a @ c) + (b1 @ c + b2)
    return bool(np.allclose(kaksi_kerrosta, yksi_kerros))
# @loppu lineaarinenyhdistelma


def main() -> None:
    print(f"paras lineaarinen luokitin: osuvuus {paras_lineaarinen():.2f}")
    print()
    h, y = verkko(X)
    print("x1 x2 | h1 h2 | verkko  xor")
    for xi, hi, yi, oikea in zip(X, h, y, Y, strict=True):
        print(f" {xi[0]:.0f}  {xi[1]:.0f} |  {hi[0]:.0f}  {hi[1]:.0f} |"
              f" {yi:>6.0f}  {oikea:>3.0f}")
    print()
    print("kaksi lineaarista kerrosta = yksi lineaarinen kerros:",
          "kyllä" if ilman_aktivointia() else "ei")


if __name__ == "__main__":
    main()
