"""Tukivektorikone duaalitehtävänä: marginaali, tukivektorit ja ydin."""

import numpy as np
import numpy.typing as npt
from scipy.optimize import Bounds, LinearConstraint, minimize
from sklearn.svm import SVC

Taulukko = npt.NDArray[np.float64]


# @alku duaali
def ratkaise_duaali(k: Taulukko, y: Taulukko, c: float) -> Taulukko:
    """Maksimoi sum(a) - a^T Q a / 2, kun 0 <= a_i <= C ja sum(a_i y_i) = 0.
    Q_ij = y_i y_j K_ij: data näkyy tehtävässä vain ydinmatriisin K kautta."""
    q = (y[:, None] * y[None, :]) * k

    def tavoite(a: Taulukko) -> float:
        return float(a @ q @ a / 2 - a.sum())

    def gradientti(a: Taulukko) -> Taulukko:
        return np.asarray(q @ a - 1.0)

    tulos = minimize(tavoite, np.zeros(len(y)), jac=gradientti,
                     method="SLSQP", bounds=Bounds(0.0, c),
                     constraints=LinearConstraint(y[None, :], 0.0, 0.0),
                     options={"maxiter": 1000, "ftol": 1e-12})
    return np.asarray(tulos.x, dtype=np.float64)


def vakiotermi(k: Taulukko, y: Taulukko, a: Taulukko, c: float) -> float:
    """Marginaalilla olevat tukivektorit (0 < a < C) toteuttavat ehdon
    y_i f(x_i) = 1, josta vakiotermi b ratkeaa."""
    reunalla = (a > 1e-6) & (a < c - 1e-6)
    return float(np.mean(y[reunalla] - (a * y) @ k[:, reunalla]))
# @loppu duaali


def parvet(rng: np.random.Generator) -> tuple[Taulukko, Taulukko]:
    y = np.where(np.arange(40) < 20, -1.0, 1.0)
    return rng.normal(0.0, 1.0, (40, 2)) + np.outer(y, [1.5, 1.0]), y


def renkaat(n: int, rng: np.random.Generator) -> tuple[Taulukko, Taulukko]:
    """Sisempi ja ulompi rengas: luokkia ei voi erottaa suoralla."""
    y = np.where(np.arange(n) < n // 2, -1.0, 1.0)
    sade = np.where(y < 0, 1.0, 2.5) + rng.normal(0.0, 0.25, n)
    kulma = rng.uniform(0.0, 2 * np.pi, n)
    return np.column_stack([sade * np.cos(kulma), sade * np.sin(kulma)]), y


def rbf(x: Taulukko, z: Taulukko, gamma: float = 0.5) -> Taulukko:
    etaisyys2 = (np.sum(x ** 2, axis=1)[:, None] - 2 * x @ z.T
                 + np.sum(z ** 2, axis=1)[None, :])
    return np.asarray(np.exp(-gamma * etaisyys2))


def main() -> None:
    rng = np.random.default_rng(101)
    # @alku lineaarinen
    x, y = parvet(rng)
    c = 1.0
    a = ratkaise_duaali(x @ x.T, y, c)
    w = (a * y) @ x                    # w on tukivektorien painotettu summa
    b = vakiotermi(x @ x.T, y, a, c)
    print(f"w = ({w[0]:.2f}, {w[1]:.2f}), b = {b:.2f},"
          f" marginaalin leveys {2 / float(np.linalg.norm(w)):.2f}")
    print(f"tukivektoreita {int(np.sum(a > 1e-6))} / {len(y)},"
          f" niistä ylärajalla C {int(np.sum(a > c - 1e-6))}")
    malli = SVC(kernel="linear", C=c).fit(x, y)
    sama = bool(np.allclose(malli.coef_[0], w, atol=1e-3)
                and np.isclose(float(malli.intercept_[0]), b, atol=1e-3))
    print(f"scikit-learnin SVC: sama taso: {'kyllä' if sama else 'ei'},"
          f" tukivektoreita {len(malli.support_)}")
    # @loppu lineaarinen
    # @alku ydin
    x, y = renkaat(80, rng)
    x_testi, y_testi = renkaat(1000, rng)
    for nimi, ydin in (("lineaarinen", lambda p, q: p @ q.T), ("RBF", rbf)):
        k = np.asarray(ydin(x, x), dtype=np.float64)
        a = ratkaise_duaali(k, y, c)
        b = vakiotermi(k, y, a, c)
        paatos = (a * y) @ np.asarray(ydin(x, x_testi)) + b
        print(f"renkaat, {nimi:11s} ydin: osuvuus"
              f" {float(np.mean(np.sign(paatos) == y_testi)):.2f},"
              f" tukivektoreita {int(np.sum(a > 1e-6))}")
    malli = SVC(kernel="rbf", gamma=0.5, C=c).fit(x, y)
    samat = float(np.mean(malli.predict(x_testi) == np.sign(paatos)))
    print(f"scikit-learnin SVC(kernel='rbf'): sama ennuste {samat:.1%}")
    # @loppu ydin


if __name__ == "__main__":
    main()
