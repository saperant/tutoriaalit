"""K-kertainen ristiinvalidointi hyperparametrin valintaan."""

import numpy as np
import numpy.typing as npt
from sklearn.linear_model import Ridge
from sklearn.model_selection import KFold, cross_val_score

Taulukko = npt.NDArray[np.float64]


def aineisto(n: int, rng: np.random.Generator) -> tuple[Taulukko, Taulukko]:
    """30 piirrettä, joista kymmenen vaikuttaa vasteeseen heikosti."""
    x = rng.normal(0.0, 1.0, (n, 30))
    w = np.zeros(30)
    w[:10] = np.linspace(1.0, 0.1, 10)
    return x, x @ w + rng.normal(0.0, 1.0, n)


def harjanne(x: Taulukko, y: Taulukko, lam: float) -> Taulukko:
    return np.asarray(np.linalg.solve(x.T @ x + lam * np.eye(x.shape[1]),
                                      x.T @ y))


# @alku ristiin
def ristiinvalidoi(x: Taulukko, y: Taulukko, lam: float, k: int
                   ) -> tuple[float, float]:
    """Jakaa aineiston k osaan. Jokainen osa on vuorollaan
    validointijoukko, ja malli sovitetaan muihin. Palauttaa osien
    neliövirheiden keskiarvon ja keskihajonnan."""
    osat = np.array_split(np.arange(len(y)), k)
    virheet = []
    for i in range(k):
        opetus = np.concatenate([osat[j] for j in range(k) if j != i])
        w = harjanne(x[opetus], y[opetus], lam)
        virheet.append(float(np.mean((x[osat[i]] @ w - y[osat[i]]) ** 2)))
    return float(np.mean(virheet)), float(np.std(virheet))
# @loppu ristiin


def main() -> None:
    rng = np.random.default_rng(31)
    x, y = aineisto(100, rng)
    x_testi, y_testi = aineisto(5000, rng)
    # @alku valinta
    print(" lambda   CV-virhe   hajonta   testivirhe")
    tulokset = {}
    for lam in (0.01, 1.0, 3.0, 10.0, 30.0, 100.0, 1000.0):
        keski, hajonta = ristiinvalidoi(x, y, lam, 5)
        tulokset[lam] = keski
        w = harjanne(x, y, lam)
        testi = float(np.mean((x_testi @ w - y_testi) ** 2))
        print(f"{lam:7.2f}  {keski:9.2f}  {hajonta:8.2f}  {testi:11.2f}")
    paras = min(tulokset, key=lambda lam: tulokset[lam])
    print(f"ristiinvalidointi valitsee arvon lambda = {paras:g}")
    # @loppu valinta
    # @alku kirjasto
    pisteet = cross_val_score(
        Ridge(alpha=paras, fit_intercept=False), x, y,
        cv=KFold(n_splits=5), scoring="neg_mean_squared_error")
    oma = ristiinvalidoi(x, y, paras, 5)[0]
    sama = bool(np.isclose(-float(np.mean(pisteet)), oma))
    print(f"scikit-learnin cross_val_score: sama CV-virhe:"
          f" {'kyllä' if sama else 'ei'}")
    # @loppu kirjasto


if __name__ == "__main__":
    main()
