"""Datavuoto: piirteiden valinta ennen ristiinvalidointia."""

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]


# @alku apu
def parhaat_piirteet(x: Taulukko, y: Taulukko, maara: int
                     ) -> npt.NDArray[np.intp]:
    """Valitsee piirteet, jotka korreloivat luokan kanssa vahvimmin."""
    korrelaatio = np.abs((x - x.mean(axis=0)).T @ (y - y.mean()))
    return np.argsort(-korrelaatio)[:maara]


def lahin_keskipiste(x: Taulukko, y: Taulukko, uusi: Taulukko) -> Taulukko:
    """Luokitin: kumman luokan keskipiste on lähempänä."""
    k0, k1 = x[y == 0].mean(axis=0), x[y == 1].mean(axis=0)
    d0 = np.linalg.norm(uusi - k0, axis=1)
    d1 = np.linalg.norm(uusi - k1, axis=1)
    return np.asarray(d1 < d0, dtype=np.float64)
# @loppu apu


# @alku cv
def osuvuus_cv(x: Taulukko, y: Taulukko, valinta_sisalla: bool,
               k: int = 5) -> float:
    osat = np.array_split(np.arange(len(y)), k)
    kaikki = parhaat_piirteet(x, y, 20)     # näkee myös validointiosat
    oikein = 0
    for i in range(k):
        opetus = np.concatenate([osat[j] for j in range(k) if j != i])
        piirteet = (parhaat_piirteet(x[opetus], y[opetus], 20)
                    if valinta_sisalla else kaikki)
        ennuste = lahin_keskipiste(x[opetus][:, piirteet], y[opetus],
                                   x[osat[i]][:, piirteet])
        oikein += int(np.sum(ennuste == y[osat[i]]))
    return oikein / len(y)
# @loppu cv


def main() -> None:
    # @alku koe
    rng = np.random.default_rng(41)
    # 50 näytettä, 5000 piirrettä, luokat arvottu: opittavaa ei ole.
    x = rng.normal(0.0, 1.0, (50, 5000))
    y = (rng.permutation(50) < 25).astype(np.float64)
    print(f"valinta koko aineistosta, sitten CV: osuvuus"
          f" {osuvuus_cv(x, y, valinta_sisalla=False):.2f}")
    print(f"valinta jokaisen opetusosan sisällä:  osuvuus"
          f" {osuvuus_cv(x, y, valinta_sisalla=True):.2f}")
    print("oikea osuvuus on 0.50, koska luokat ovat satunnaisia")
    # @loppu koe


if __name__ == "__main__":
    main()
