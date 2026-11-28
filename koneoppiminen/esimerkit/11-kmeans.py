"""k-means: Lloydin algoritmi, alustuksen vaikutus ja k:n valinta."""

import numpy as np
import numpy.typing as npt
from sklearn.cluster import KMeans

Taulukko = npt.NDArray[np.float64]
Luokat = npt.NDArray[np.int64]


def ryhmat(rng: np.random.Generator) -> Taulukko:
    """Neljä ryhmää tasossa: asiakkaiden käyntitiheys ja keskiostos
    vakioituina. Ryhmien oikeita tunnuksia ei anneta algoritmille."""
    keskukset = np.array([[0.0, 0.0], [4.0, 0.5], [1.0, 4.0], [5.0, 4.5]])
    koot = (80, 60, 60, 40)
    osat = [k + rng.normal(0.0, 0.8, (n, 2))
            for k, n in zip(keskukset, koot, strict=True)]
    return np.vstack(osat)


# @alku kmeans
def lahin(x: Taulukko, keskukset: Taulukko) -> tuple[Luokat, float]:
    """Kunkin pisteen lähin keskus ja neliöetäisyyksien summa (inertia)."""
    d2 = ((x[:, None, :] - keskukset[None, :, :]) ** 2).sum(axis=2)
    ryhma = np.argmin(d2, axis=1)
    return ryhma, float(d2[np.arange(len(x)), ryhma].sum())


def kmeans(x: Taulukko, alku: Taulukko,
           kierroksia: int = 100) -> tuple[Taulukko, Luokat, list[float]]:
    """Lloydin algoritmi: vuorotellen (1) jokainen piste lähimpään
    keskukseen ja (2) jokainen keskus ryhmänsä keskiarvoon."""
    keskukset = alku.copy()
    ryhma, inertia = lahin(x, keskukset)
    historia = [inertia]
    for _ in range(kierroksia):
        for j in range(len(keskukset)):
            if np.any(ryhma == j):
                keskukset[j] = x[ryhma == j].mean(axis=0)
        uusi, inertia = lahin(x, keskukset)
        historia.append(inertia)
        if np.array_equal(uusi, ryhma):
            break
        ryhma = uusi
    return keskukset, ryhma, historia
# @loppu kmeans


def main() -> None:
    rng = np.random.default_rng(11)
    x = ryhmat(rng)

    # @alku ajo
    alku = x[rng.choice(len(x), 4, replace=False)]
    keskukset, ryhma, historia = kmeans(x, alku)
    print("inertia kierroksittain:",
          " ".join(f"{h:.0f}" for h in historia))
    print("ryhmien koot:", sorted(int(np.sum(ryhma == j)) for j in range(4)))
    # @loppu ajo

    # @alku alustus
    tulokset = []
    for _ in range(50):
        alku_i = x[rng.choice(len(x), 4, replace=False)]
        tulokset.append(kmeans(x, alku_i)[2][-1])
    paras, huonoin = min(tulokset), max(tulokset)
    hyvia = sum(t < 1.05 * paras for t in tulokset)
    print(f"50 satunnaista alustusta: paras inertia {paras:.0f},"
          f" huonoin {huonoin:.0f}")
    print(f"parhaaseen (5 % tarkkuudella) päätyi {hyvia} / 50")
    # @loppu alustus

    # @alku kirjasto
    malli = KMeans(n_clusters=4, init=alku, n_init=1).fit(x)
    print(f"KMeans samasta alustuksesta: inertia {malli.inertia_:.0f},"
          f" sama ryhmittely:"
          f" {'kyllä' if np.array_equal(malli.labels_, ryhma) else 'ei'}")
    # @loppu kirjasto

    # @alku k
    print(" k  inertia  muutos")
    edellinen = 0.0
    for k in range(1, 9):
        arvo = min(kmeans(x, x[rng.choice(len(x), k, replace=False)])[2][-1]
                   for _ in range(20))
        muutos = "" if k == 1 else f"  {100 * (arvo / edellinen - 1):+5.0f} %"
        print(f"{k:2d}  {arvo:7.0f}{muutos}")
        edellinen = arvo
    # @loppu k


if __name__ == "__main__":
    main()
