"""Pussitus (bagging): monen puun keskiarvo pienentää varianssia."""

import numpy as np
import numpy.typing as npt
from sklearn.ensemble import RandomForestRegressor
from sklearn.tree import DecisionTreeRegressor

Taulukko = npt.NDArray[np.float64]


def aineisto(n: int, rng: np.random.Generator) -> tuple[Taulukko, Taulukko]:
    """Viisi piirrettä ja epälineaarinen vaste, jossa on yhdysvaikutus."""
    x = rng.random((n, 5))
    y = (10 * np.sin(np.pi * x[:, 0] * x[:, 1]) + 20 * (x[:, 2] - 0.5) ** 2
         + 10 * x[:, 3] + 5 * x[:, 4] + rng.normal(0.0, 1.0, n))
    return x, y


# @alku pussitus
def pussita(x: Taulukko, y: Taulukko, puita: int, piirteita: int | None,
            rng: np.random.Generator) -> list[DecisionTreeRegressor]:
    """Kasvattaa jokaisen puun omaan bootstrap-otokseensa: n näytettä
    arvotaan takaisinpanolla. Jos `piirteita` on annettu, puu saa
    jokaisessa jaossa valita vain niin monesta arvotusta piirteestä."""
    metsa = []
    for i in range(puita):
        otos = rng.integers(0, len(y), len(y))
        puu = DecisionTreeRegressor(max_features=piirteita, random_state=i)
        metsa.append(puu.fit(x[otos], y[otos]))
    return metsa
# @loppu pussitus


def main() -> None:
    rng = np.random.default_rng(81)
    x, y = aineisto(300, rng)
    x_testi, y_testi = aineisto(5000, rng)
    # @alku ajo
    ennusteet = {}
    for nimi, piirteita in (("pussitus", None), ("+ arvotut piirteet", 2)):
        metsa = pussita(x, y, 100, piirteita, np.random.default_rng(0))
        ennusteet[nimi] = np.array([puu.predict(x_testi) for puu in metsa])
    print("puita  pussitus  + arvotut piirteet   (testi-RMSE)")
    for puita in (1, 5, 25, 100):
        virheet = [float(np.sqrt(np.mean((e[:puita].mean(axis=0)
                                          - y_testi) ** 2)))
                   for e in ennusteet.values()]
        print(f"{puita:5d}  {virheet[0]:8.2f}  {virheet[1]:18.2f}")
    print("kohinan keskihajonta 1.00")
    # @loppu ajo
    # @alku kirjasto
    kirjasto = RandomForestRegressor(n_estimators=100, max_features=2,
                                     random_state=0).fit(x, y)
    virhe = float(np.sqrt(np.mean((kirjasto.predict(x_testi)
                                   - y_testi) ** 2)))
    print(f"RandomForestRegressor, 100 puuta: {virhe:.1f}")
    # @loppu kirjasto


if __name__ == "__main__":
    main()
