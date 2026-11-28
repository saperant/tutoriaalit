"""Tuloksen epävarmuus: testijoukon koko, bootstrap ja jaon siemen."""

from collections.abc import Callable
from typing import Any

import numpy as np
import numpy.typing as npt
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

Taulukko = npt.NDArray[np.float64]


# @alku bootstrap
def eron_luottamusvali(oikein_a: Taulukko, oikein_b: Taulukko,
                       rng: np.random.Generator, toistot: int = 10_000
                       ) -> tuple[float, float]:
    """95 %:n väli kahden mallin osuvuuksien erolle. Samat testinäytteet
    arvotaan molemmille malleille, koska vertailu on parittainen."""
    n = len(oikein_a)
    i = rng.integers(0, n, (toistot, n))
    erot = oikein_a[i].mean(axis=1) - oikein_b[i].mean(axis=1)
    ala, yla = np.percentile(erot, [2.5, 97.5])
    return float(ala), float(yla)
# @loppu bootstrap


def main() -> None:
    data = load_breast_cancer()         # 569 näytettä, 30 piirrettä
    x = np.asarray(data.data, dtype=np.float64)
    y = np.asarray(data.target, dtype=np.float64)
    mallit: dict[str, Callable[[], Any]] = {
        "logistinen": lambda: make_pipeline(
            StandardScaler(), LogisticRegression(max_iter=1000)),
        "5 naapuria": lambda: make_pipeline(
            StandardScaler(), KNeighborsClassifier(5)),
    }
    # @alku yksi
    x_op, x_te, y_op, y_te = train_test_split(
        x, y, test_size=150, random_state=0, stratify=y)
    oikein = {}
    for nimi, tee in mallit.items():
        oikein[nimi] = (tee().fit(x_op, y_op).predict(x_te) == y_te
                        ).astype(np.float64)
        p = float(oikein[nimi].mean())
        keskivirhe = float(np.sqrt(p * (1 - p) / len(y_te)))
        print(f"{nimi:11s} osuvuus {p:.3f} ± {2 * keskivirhe:.3f}"
              f" (150 testinäytettä)")
    ala, yla = eron_luottamusvali(oikein["logistinen"], oikein["5 naapuria"],
                                  np.random.default_rng(0))
    print(f"eron 95 %:n luottamusväli {ala:+.3f} ... {yla:+.3f}")
    # @loppu yksi
    # @alku siemenet
    erot = []
    for siemen in range(30):
        x_op, x_te, y_op, y_te = train_test_split(
            x, y, test_size=150, random_state=siemen, stratify=y)
        osuvuudet = [float(np.mean(tee().fit(x_op, y_op).predict(x_te)
                                   == y_te)) for tee in mallit.values()]
        erot.append(osuvuudet[0] - osuvuudet[1])
    voitot = int(np.sum(np.array(erot) > 0))
    print(f"30 eri jakoa: logistinen parempi {voitot} kertaa, ero"
          f" {min(erot):+.3f} ... {max(erot):+.3f}")
    # @loppu siemenet


if __name__ == "__main__":
    main()
