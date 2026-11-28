"""Ydintemppu: sisätulo piirreavaruudessa ilman piirteiden laskemista."""

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]


# @alku ydin
def piirrekuvaus(x: Taulukko) -> Taulukko:
    """Toisen asteen termit kahdelle piirteelle: (x1², √2 x1 x2, x2²)."""
    return np.column_stack([x[:, 0] ** 2,
                            np.sqrt(2.0) * x[:, 0] * x[:, 1],
                            x[:, 1] ** 2])


def polynomiydin(x: Taulukko, z: Taulukko) -> Taulukko:
    """K(x, z) = (x · z)²: sama sisätulo suoraan alkuperäisistä
    piirteistä."""
    return np.asarray((x @ z.T) ** 2)


def rbf_ydin(x: Taulukko, z: Taulukko, gamma: float) -> Taulukko:
    """K(x, z) = exp(-gamma ||x - z||²): piirreavaruus on
    ääretönulotteinen, mutta ydin on yksi lauseke."""
    etaisyys2 = (np.sum(x ** 2, axis=1)[:, None] - 2 * x @ z.T
                 + np.sum(z ** 2, axis=1)[None, :])
    return np.asarray(np.exp(-gamma * etaisyys2))
# @loppu ydin


def main() -> None:
    # @alku koe
    rng = np.random.default_rng(91)
    x = rng.normal(0.0, 1.0, (200, 2))
    fi = piirrekuvaus(x)
    ero = float(np.max(np.abs(fi @ fi.T - polynomiydin(x, x))))
    print(f"piirrekuvauksen sisätulot ja ydin: suurin ero < 1e-9:"
          f" {'kyllä' if ero < 1e-9 else 'ei'}")
    for d, aste in ((2, 2), (100, 2), (100, 5)):
        # Asteen p polynomiytimen piirreavaruudessa on C(d+p-1, p) termiä.
        termeja = 1
        for i in range(aste):
            termeja = termeja * (d + i) // (i + 1)
        print(f"{d:3d} piirrettä, aste {aste}: {termeja:9d} termiä"
              f" piirreavaruudessa, ytimessä {d} tuloa")
    k = rbf_ydin(x[:3], x[:3], gamma=0.5)
    print("RBF-ydin kolmelle pisteelle (1 = sama piste):")
    for rivi in k:
        print("  " + "  ".join(f"{v:.2f}" for v in rivi))
    # @loppu koe


if __name__ == "__main__":
    main()
