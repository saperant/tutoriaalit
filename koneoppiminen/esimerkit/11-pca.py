"""Pääkomponenttianalyysi SVD:llä: selitetty varianssi ja tiivistys."""

import numpy as np
import numpy.typing as npt
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
from sklearn.neighbors import KNeighborsClassifier

Taulukko = npt.NDArray[np.float64]


# @alku pca
def pca(x: Taulukko) -> tuple[Taulukko, Taulukko, Taulukko]:
    """Palauttaa keskiarvon, pääkomponentit (riveinä) ja kunkin
    komponentin osuuden kokonaisvarianssista."""
    keskiarvo = x.mean(axis=0)
    _, s, vt = np.linalg.svd(x - keskiarvo, full_matrices=False)
    varianssi = s ** 2 / (len(x) - 1)
    return keskiarvo, vt, varianssi / varianssi.sum()
# @loppu pca


def numerot() -> tuple[Taulukko, npt.NDArray[np.int64]]:
    data = load_digits()
    return (np.asarray(data.data, dtype=np.float64),
            np.asarray(data.target, dtype=np.int64))


def main() -> None:
    x, y = numerot()
    rng = np.random.default_rng(5)
    jarjestys = rng.permutation(len(x))
    opetus, testi = jarjestys[:1200], jarjestys[1200:]

    # @alku ajo
    keskiarvo, komponentit, osuus = pca(x[opetus])
    kertyma = np.cumsum(osuus)
    print(f"kuvia {len(opetus)}, piirteitä (pikseleitä) {x.shape[1]}")
    for m in (2, 10, 20, 40):
        print(f"{m:2d} komponenttia selittää {100 * kertyma[m - 1]:3.0f} %"
              " varianssista")
    tarve = int(np.searchsorted(kertyma, 0.9)) + 1
    print(f"90 % varianssista vaatii {tarve} komponenttia")
    # @loppu ajo

    # @alku tiivistys
    def osuvuus(m: int) -> tuple[float, float]:
        """5 lähimmän naapurin osuvuus ja kuvan palautusvirhe, kun
        kuvasta säilytetään m ensimmäistä pääkomponenttia."""
        w = komponentit[:m]
        z_opetus = (x[opetus] - keskiarvo) @ w.T
        z_testi = (x[testi] - keskiarvo) @ w.T
        malli = KNeighborsClassifier(n_neighbors=5).fit(z_opetus, y[opetus])
        palautus = z_testi @ w + keskiarvo
        virhe = float(np.sqrt(np.mean((palautus - x[testi]) ** 2)))
        return float(malli.score(z_testi, y[testi])), virhe

    print("komponentteja  osuvuus  palautusvirhe (harmaasävy 0-16)")
    for m in (2, 5, 10, 20, 64):
        osuma, virhe = osuvuus(m)
        print(f"{m:13d}  {osuma:7.3f}  {virhe + 0:8.2f}")
    # @loppu tiivistys

    # @alku kirjasto
    malli = PCA(n_components=10).fit(x[opetus])
    sama = np.allclose(malli.explained_variance_ratio_, osuus[:10])
    # Komponentin etumerkki on mielivaltainen: verrataan itseisarvoja.
    suunnat = np.allclose(np.abs(malli.components_),
                          np.abs(komponentit[:10]), atol=1e-6)
    print(f"sklearn PCA: samat osuudet: {'kyllä' if sama else 'ei'},"
          f" samat suunnat: {'kyllä' if suunnat else 'ei'}")
    # @loppu kirjasto


if __name__ == "__main__":
    main()
