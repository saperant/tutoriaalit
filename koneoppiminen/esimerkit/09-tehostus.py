"""Gradienttitehostus: jokainen pieni puu korjaa edellisten jäännöstä."""

import numpy as np
import numpy.typing as npt
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.tree import DecisionTreeRegressor

Taulukko = npt.NDArray[np.float64]


def aineisto(n: int, rng: np.random.Generator) -> tuple[Taulukko, Taulukko]:
    x = rng.uniform(-3.0, 3.0, (n, 1))
    return x, np.sin(2 * x[:, 0]) + rng.normal(0.0, 0.4, n)


# @alku tehostus
def tehosta(x: Taulukko, y: Taulukko, kierrokset: int, nopeus: float
            ) -> tuple[float, list[DecisionTreeRegressor]]:
    """Aloittaa keskiarvosta. Joka kierroksella sovitetaan kahden lehden
    puu (kanto) senhetkiseen jäännökseen ja lisätään siitä pieni osa.
    """
    alku = float(y.mean())
    ennuste = np.full(len(y), alku)
    puut = []
    for _ in range(kierrokset):
        kanto = DecisionTreeRegressor(max_depth=1).fit(x, y - ennuste)
        ennuste = ennuste + nopeus * kanto.predict(x)
        puut.append(kanto)
    return alku, puut


def ennusta(alku: float, puut: list[DecisionTreeRegressor], x: Taulukko,
            nopeus: float) -> Taulukko:
    return np.asarray(alku + nopeus
                      * np.sum([p.predict(x) for p in puut], axis=0))
# @loppu tehostus


def rmse(a: Taulukko, b: Taulukko) -> float:
    return float(np.sqrt(np.mean((a - b) ** 2)))


def main() -> None:
    rng = np.random.default_rng(81)
    x, y = aineisto(200, rng)
    x_testi, y_testi = aineisto(5000, rng)
    # @alku ajo
    nopeus = 0.1
    alku, puut = tehosta(x, y, 2000, nopeus)
    print("kierroksia  opetus-RMSE  testi-RMSE")
    for m in (1, 10, 100, 300, 2000):
        opetus = rmse(ennusta(alku, puut[:m], x, nopeus), y)
        testi = rmse(ennusta(alku, puut[:m], x_testi, nopeus), y_testi)
        print(f"{m:10d}  {opetus:11.3f}  {testi:10.3f}")
    # @loppu ajo
    # @alku kirjasto
    malli = GradientBoostingRegressor(n_estimators=300, learning_rate=0.1,
                                      max_depth=1, random_state=0).fit(x, y)
    ero = float(np.max(np.abs(malli.predict(x_testi)
                              - ennusta(alku, puut[:300], x_testi, nopeus))))
    print(f"GradientBoostingRegressor, 300 kantoa: sama ennuste:"
          f" {'kyllä' if ero < 1e-6 else 'ei'}")
    # @loppu kirjasto


if __name__ == "__main__":
    main()
