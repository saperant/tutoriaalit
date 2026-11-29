"""Mini-erän gradientti on koko aineiston gradientin kohinainen arvio.

Mitataan, kuinka kaukana erän gradientti on koko aineiston gradientista
eri eräkoilla. Kohina pienenee kuten 1 / sqrt(erän koko)."""

import sys
from pathlib import Path

import numpy as np
import numpy.typing as npt

sys.path.insert(0, str(Path(__file__).resolve().parent / "04-pienverkko"))
from aineistot import numerot  # noqa: E402
from pienverkko import Verkko, ristientropia  # noqa: E402

Taulukko = npt.NDArray[np.float64]
Indeksit = npt.NDArray[np.intp]


# @alku gradientti
def gradientti(verkko: Verkko, x: Taulukko, y: Indeksit) -> Taulukko:
    """Häviön gradientti kaikkien parametrien suhteen yhtenä vektorina."""
    for p in verkko.parametrit():
        p.grad = np.zeros_like(p.arvo)
    ristientropia(verkko(x), y).taaksepain()
    return np.concatenate([p.grad.ravel() for p in verkko.parametrit()])
# @loppu gradientti


# @alku mittaus
def main() -> None:
    x, y = numerot()
    verkko = Verkko([64, 32, 10], np.random.default_rng(0))
    koko = gradientti(verkko, x, y)
    rng = np.random.default_rng(1)
    print(f"koko aineiston gradientin normi: {np.linalg.norm(koko):.2f}")
    print("erän koko  poikkeama (keskim.)  poikkeama * sqrt(koko)")
    for era in (4, 16, 64, 256):
        poikkeamat = []
        for _ in range(200):
            i = rng.choice(len(y), size=era, replace=False)
            poikkeamat.append(
                np.linalg.norm(gradientti(verkko, x[i], y[i]) - koko))
        keski = float(np.mean(poikkeamat))
        print(f"{era:>9}  {keski:>19.2f}  {keski * np.sqrt(era):>22.1f}")
# @loppu mittaus


if __name__ == "__main__":
    main()
