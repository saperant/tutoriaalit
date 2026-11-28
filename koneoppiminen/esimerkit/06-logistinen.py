"""Logistinen regressio: ristientropia, gradientti ja päätösraja."""

import numpy as np
import numpy.typing as npt
from sklearn.linear_model import LogisticRegression

Taulukko = npt.NDArray[np.float64]


# @alku data
def pumput(n: int, rng: np.random.Generator) -> tuple[Taulukko, Taulukko]:
    """Piirteet: laakerin lämpötila (°C) ja tärinä (mm/s). Luokka 1:
    pumppu vikaantui seuraavan kuukauden aikana."""
    lampo = rng.normal(60.0, 8.0, n)
    tarina = rng.normal(4.0, 1.5, n)
    z = -17.0 + 0.2 * lampo + 0.9 * tarina
    vika = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(np.float64)
    return np.column_stack([lampo, tarina]), vika
# @loppu data


# @alku malli
def sigmoidi(z: Taulukko) -> Taulukko:
    return np.asarray(1 / (1 + np.exp(-z)), dtype=np.float64)


def ristientropia(a: Taulukko, y: Taulukko, w: Taulukko) -> float:
    """Keskimääräinen negatiivinen log-uskottavuus. logaddexp laskee
    log(1 + e^z):n vuotamatta yli suurilla z:n arvoilla."""
    z = a @ w
    return float(np.mean(np.logaddexp(0.0, z) - y * z))


def gradientti(a: Taulukko, y: Taulukko, w: Taulukko) -> Taulukko:
    """Sama muoto kuin neliöhäviöllä: (1/n) A^T (ennuste - y)."""
    return np.asarray(a.T @ (sigmoidi(a @ w) - y) / len(y))
# @loppu malli


# @alku opetus
def opeta(a: Taulukko, y: Taulukko, askel: float = 1.0,
          kierrokset: int = 5000) -> Taulukko:
    w = np.zeros(a.shape[1])
    for _ in range(kierrokset):
        w = w - askel * gradientti(a, y, w)
    return w
# @loppu opetus


def main() -> None:
    rng = np.random.default_rng(6)
    x, y = pumput(400, rng)
    x_testi, y_testi = pumput(2000, rng)
    ka, haj = x.mean(axis=0), x.std(axis=0)
    # @alku ajo
    a = np.column_stack([np.ones(len(x)), (x - ka) / haj])
    w = opeta(a, y)
    print(f"ristientropia alussa {ristientropia(a, y, np.zeros(3)):.3f}"
          f" (ln 2), lopussa {ristientropia(a, y, w):.3f}")
    # Kertoimet takaisin alkuperäisiin yksiköihin:
    k = w[1:] / haj
    vakio = w[0] - float(ka @ k)
    print(f"logit = {vakio:.1f} + {k[0]:.2f} x lämpö + {k[1]:.2f} x tärinä")
    # @loppu ajo
    # @alku tulkinta
    a_testi = np.column_stack([np.ones(len(x_testi)), (x_testi - ka) / haj])
    p = sigmoidi(a_testi @ w)
    osuvuus = float(np.mean((p >= 0.5) == (y_testi == 1)))
    print(f"testijoukon osuvuus {osuvuus:.3f},"
          f" vikojen osuus {float(np.mean(y_testi)):.3f}")
    uusi = np.array([1.0, (72.0 - ka[0]) / haj[0], (6.5 - ka[1]) / haj[1]])
    print(f"72 °C ja 6,5 mm/s: vian todennäköisyys"
          f" {float(sigmoidi(uusi @ w)):.2f}")
    print(f"yksi mm/s lisää tärinää kertoo vetosuhteen luvulla"
          f" {float(np.exp(k[1])):.1f}")
    # @loppu tulkinta
    # @alku kirjasto
    malli = LogisticRegression(C=np.inf, tol=1e-10, max_iter=1000)
    malli.fit(a[:, 1:], y)
    sama = bool(np.allclose(malli.coef_[0], w[1:], atol=1e-4))
    print(f"scikit-learn ilman regularisointia: samat kertoimet:"
          f" {'kyllä' if sama else 'ei'}")
    # @loppu kirjasto


if __name__ == "__main__":
    main()
