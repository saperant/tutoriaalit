"""Lasso koordinaattilaskeutumisella: kutistus nollaa turhat kertoimet."""

import numpy as np
import numpy.typing as npt
from sklearn.linear_model import Lasso

Taulukko = npt.NDArray[np.float64]


def aineisto(rng: np.random.Generator) -> tuple[Taulukko, Taulukko]:
    """20 vakioitua piirrettä, joista vain kolme vaikuttaa vasteeseen."""
    x = rng.normal(0.0, 1.0, (80, 20))
    x = (x - x.mean(axis=0)) / x.std(axis=0)
    y = 3.0 * x[:, 0] - 2.0 * x[:, 5] + 1.0 * x[:, 12]
    y = y + rng.normal(0.0, 1.0, 80)
    return x, y - y.mean()


# @alku lasso
def kynnys(z: float, t: float) -> float:
    """Pehmeä kynnys: vetää arvoa kohti nollaa määrän t ja nollaa
    arvot, joiden itseisarvo on alle t."""
    return float(np.sign(z) * max(abs(z) - t, 0.0))


def lasso(x: Taulukko, y: Taulukko, lam: float, kierrokset: int = 200
          ) -> Taulukko:
    """Minimoi (1/2n) ||y - X w||² + lam ||w||_1 kerroin kerrallaan."""
    n, d = x.shape
    w = np.zeros(d)
    for _ in range(kierrokset):
        for j in range(d):
            jaannos = y - x @ w + x[:, j] * w[j]     # ilman piirrettä j
            rho = float(x[:, j] @ jaannos) / n
            w[j] = kynnys(rho, lam) / (float(x[:, j] @ x[:, j]) / n)
    return w
# @loppu lasso


def main() -> None:
    rng = np.random.default_rng(8)
    x, y = aineisto(rng)
    # @alku polku
    print("lambda  nollasta poikkeavia  w0     w5     w12   muut (suurin)")
    for lam in (0.0, 0.05, 0.2, 0.5, 1.5, 3.5):
        w = lasso(x, y, lam)
        muut = np.delete(w, [0, 5, 12])
        print(f"{lam:6.2f}  {int(np.sum(np.abs(w) > 1e-8)):19d}"
              f"  {w[0] + 0:5.2f}  {w[5] + 0:5.2f}  {w[12] + 0:5.2f}"
              f"  {float(np.max(np.abs(muut))):5.2f}")
    # @loppu polku
    # @alku kirjasto
    oma = lasso(x, y, 0.2)
    malli = Lasso(alpha=0.2, fit_intercept=False, tol=1e-10).fit(x, y)
    sama = bool(np.allclose(malli.coef_, oma, atol=1e-6))
    print(f"scikit-learnin Lasso(alpha=0.2): samat kertoimet:"
          f" {'kyllä' if sama else 'ei'}")
    # @loppu kirjasto


if __name__ == "__main__":
    main()
