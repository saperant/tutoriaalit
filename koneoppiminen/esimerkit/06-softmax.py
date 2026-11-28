"""Moniluokkainen logistinen regressio (softmax) iiriksen lajeille."""

import numpy as np
import numpy.typing as npt
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression

Taulukko = npt.NDArray[np.float64]


# @alku softmax
def softmax(z: Taulukko) -> Taulukko:
    """Rivin luvut todennäköisyyksiksi, joiden summa on yksi. Suurimman
    arvon vähentäminen estää ylivuodon eikä muuta tulosta."""
    e = np.exp(z - z.max(axis=1, keepdims=True))
    return np.asarray(e / e.sum(axis=1, keepdims=True))


def opeta(a: Taulukko, luokat: npt.NDArray[np.intp], k: int, lam: float,
          askel: float = 0.5, kierrokset: int = 5000) -> Taulukko:
    """Painomatriisi W (piirteet x luokat) gradienttimenetelmällä.
    Gradientti on A^T (P - Y) / n, jossa Y on luokkien one-hot-koodaus.
    Regularisointi lam ||W||² / 2 ei koske vakiotermin riviä."""
    y = np.eye(k)[luokat]
    w = np.zeros((a.shape[1], k))
    for _ in range(kierrokset):
        rangaistus = lam * w
        rangaistus[0] = 0.0
        w = w - askel * (a.T @ (softmax(a @ w) - y) / len(a) + rangaistus)
    return w
# @loppu softmax


def main() -> None:
    # @alku data
    iiris = load_iris()                 # 150 kukkaa, 4 mittaa, 3 lajia
    x = np.asarray(iiris.data, dtype=np.float64)
    luokat = np.asarray(iiris.target, dtype=np.intp)
    jarjestys = np.random.default_rng(2).permutation(len(x))
    opetus, testi = jarjestys[:100], jarjestys[100:]
    ka, haj = x[opetus].mean(axis=0), x[opetus].std(axis=0)
    a = np.column_stack([np.ones(len(x)), (x - ka) / haj])
    # @loppu data
    # @alku ajo
    lam = 1 / len(opetus)
    w = opeta(a[opetus], luokat[opetus], 3, lam)
    p = softmax(a[testi] @ w)
    ennuste = p.argmax(axis=1)
    print("sekaannusmatriisi (rivit: oikea laji, sarakkeet: ennuste)")
    for oikea in range(3):
        rivi = [int(np.sum((luokat[testi] == oikea) & (ennuste == e)))
                for e in range(3)]
        print(f"  {str(iiris.target_names[oikea]):11s}"
              f" {rivi[0]:3d} {rivi[1]:3d} {rivi[2]:3d}")
    print(f"osuvuus {float(np.mean(ennuste == luokat[testi])):.2f},"
          f" epävarmimman ennusteen todennäköisyys"
          f" {float(p.max(axis=1).min()):.2f}")
    # @loppu ajo
    # @alku kirjasto
    # scikit-learn painottaa häviötä luvulla C eikä rangaistusta luvulla
    # lam: C = 1 / (lam * n). Oletus C = 1 on siis lam = 1/n.
    malli = LogisticRegression(C=1.0, tol=1e-10, max_iter=5000)
    malli.fit(a[opetus, 1:], luokat[opetus])
    samat = int(np.sum(malli.predict(a[testi, 1:]) == ennuste))
    ero = float(np.max(np.abs(malli.predict_proba(a[testi, 1:]) - p)))
    print(f"scikit-learn (C=1): sama ennuste {samat}/{len(testi)} kukalle,"
          f" todennäköisyyksissä eroa {ero:.3f}")
    # @loppu kirjasto


if __name__ == "__main__":
    main()
