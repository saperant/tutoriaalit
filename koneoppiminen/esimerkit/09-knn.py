"""K lähintä naapuria: k:n valinta ja piirteiden mittakaava."""

import numpy as np
import numpy.typing as npt
from sklearn.neighbors import KNeighborsClassifier

Taulukko = npt.NDArray[np.float64]


def kuut(n: int, rng: np.random.Generator) -> tuple[Taulukko, Taulukko]:
    """Kaksi lomittaista puolikaarta: luokkia ei voi erottaa suoralla."""
    y = (np.arange(n) % 2).astype(np.float64)
    kulma = rng.uniform(0.0, np.pi, n)
    x = np.column_stack([np.cos(kulma), np.sin(kulma)])
    x[y == 1] = [1.0, 0.5] - x[y == 1]
    return x + rng.normal(0.0, 0.25, (n, 2)), y


# @alku knn
def knn(x: Taulukko, y: Taulukko, uusi: Taulukko, k: int) -> Taulukko:
    """Luokka on k lähimmän opetuspisteen enemmistö (k pariton)."""
    etaisyys = np.linalg.norm(uusi[:, None, :] - x[None, :, :], axis=2)
    lahimmat = np.argsort(etaisyys, axis=1, kind="stable")[:, :k]
    return np.asarray(y[lahimmat].mean(axis=1) > 0.5, dtype=np.float64)
# @loppu knn


def osuvuus(ennuste: Taulukko, y: Taulukko) -> float:
    return float(np.mean(ennuste == y))


def main() -> None:
    rng = np.random.default_rng(61)
    x, y = kuut(300, rng)
    x_val, y_val = kuut(2000, rng)
    # @alku k
    print("  k  opetus  validointi")
    for k in (1, 5, 15, 51, 151):
        print(f"{k:3d}  {osuvuus(knn(x, y, x, k), y):6.3f}"
              f"  {osuvuus(knn(x, y, x_val, k), y_val):10.3f}")
    # @loppu k
    # @alku kirjasto
    malli = KNeighborsClassifier(n_neighbors=15).fit(x, y)
    samat = float(np.mean(malli.predict(x_val) == knn(x, y, x_val, 15)))
    print(f"scikit-learn, k = 15: sama ennuste {samat:.1%} pisteistä")
    # @loppu kirjasto
    # @alku mittakaava
    # Sama aineisto, mutta toinen piirre ilmoitetaan tuhatkertaisena
    # (esimerkiksi metrit millimetreinä): etäisyys on enää sen varassa.
    venytys = np.array([1.0, 1000.0])
    huono = osuvuus(knn(x * venytys, y, x_val * venytys, 15), y_val)
    haj = (x * venytys).std(axis=0)
    hyva = osuvuus(knn(x * venytys / haj, y, x_val * venytys / haj, 15),
                   y_val)
    print(f"eri mittakaavat: {huono:.3f}, vakioituna: {hyva:.3f}")
    # @loppu mittakaava


if __name__ == "__main__":
    main()
