"""Harjanneregressio: suljettu ratkaisu ja kertoimien kutistuminen."""

import numpy as np
import numpy.typing as npt
from sklearn.linear_model import Ridge

Taulukko = npt.NDArray[np.float64]
ASTE = 12


def aineisto(n: int, rng: np.random.Generator) -> tuple[Taulukko, Taulukko]:
    x = rng.uniform(-1.0, 1.0, n)
    return x, np.sin(3 * x) + rng.normal(0.0, 0.2, n)


def piirteet(x: Taulukko) -> Taulukko:
    """Potenssit x, x², ..., x^12. Vakiotermi käsitellään erikseen, koska
    sitä ei regularisoida."""
    return np.column_stack([x ** k for k in range(1, ASTE + 1)])


# @alku ridge
def harjanne(a: Taulukko, y: Taulukko, lam: float) -> tuple[float, Taulukko]:
    """Minimoi ||y - b - A w||² + lam ||w||². Keskitys erottaa
    vakiotermin b, ja ratkaisu on (A^T A + lam I) w = A^T y."""
    ka, y_ka = a.mean(axis=0), float(y.mean())
    k = a - ka
    w = np.linalg.solve(k.T @ k + lam * np.eye(a.shape[1]), k.T @ (y - y_ka))
    return y_ka - float(ka @ w), np.asarray(w)
# @loppu ridge


def main() -> None:
    rng = np.random.default_rng(4)
    x, y = aineisto(25, rng)
    x_val, y_val = aineisto(500, rng)
    a, a_val = piirteet(x), piirteet(x_val)
    # @alku polku
    print("lambda    ||w||   opetus-RMSE  validointi-RMSE")
    for lam in (0.0, 1e-6, 1e-4, 1e-2, 1.0, 100.0):
        if lam == 0.0:      # tavallinen pienin neliösumma
            p = np.column_stack([np.ones(len(a)), a])
            wb = np.linalg.lstsq(p, y, rcond=None)[0]
            b, w = float(wb[0]), wb[1:]
        else:
            b, w = harjanne(a, y, lam)
        opetus = float(np.sqrt(np.mean((b + a @ w - y) ** 2)))
        val = float(np.sqrt(np.mean((b + a_val @ w - y_val) ** 2)))
        print(f"{lam:6.0e}  {float(np.linalg.norm(w)):7.1f}"
              f"  {opetus:11.3f}  {val:15.3f}")
    # @loppu polku
    # @alku kirjasto
    b, w = harjanne(a, y, 1e-2)
    malli = Ridge(alpha=1e-2).fit(a, y)
    sama = bool(np.allclose(malli.coef_, w, rtol=1e-6, atol=1e-8))
    print(f"scikit-learnin Ridge(alpha=0.01): samat kertoimet:"
          f" {'kyllä' if sama else 'ei'}")
    # @loppu kirjasto


if __name__ == "__main__":
    main()
