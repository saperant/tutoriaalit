"""ROC-käyrä ja AUC: luokittimen järjestyskyky kynnyksestä riippumatta."""

import numpy as np
import numpy.typing as npt
from sklearn.metrics import roc_auc_score

Taulukko = npt.NDArray[np.float64]


def tapahtumat(n: int, rng: np.random.Generator) -> tuple[Taulukko, Taulukko]:
    petos = (rng.random(n) < 0.02).astype(np.float64)
    pisteet = np.where(petos == 1, rng.beta(5.0, 2.0, n),
                       rng.beta(1.2, 6.0, n))
    return pisteet, petos


# @alku roc
def roc(pisteet: Taulukko, y: Taulukko) -> tuple[Taulukko, Taulukko]:
    """Käy kynnykset läpi suurimmasta pisteluvusta pienimpään ja
    palauttaa väärien positiivisten osuuden ja saannin jokaisella."""
    jarjestys = np.argsort(-pisteet, kind="stable")
    oikeat = np.cumsum(y[jarjestys])
    vaarat = np.cumsum(1 - y[jarjestys])
    fpr = np.concatenate([[0.0], vaarat / vaarat[-1]])
    tpr = np.concatenate([[0.0], oikeat / oikeat[-1]])
    return fpr, tpr


def auc(fpr: Taulukko, tpr: Taulukko) -> float:
    """Käyrän alle jäävä pinta-ala puolisuunnikassäännöllä."""
    return float(np.sum(np.diff(fpr) * (tpr[1:] + tpr[:-1]) / 2))
# @loppu roc


# @alku parit
def paritodennakoisyys(pisteet: Taulukko, y: Taulukko,
                       rng: np.random.Generator, parit: int = 200_000
                       ) -> float:
    """Arvioi todennäköisyyden, että satunnainen positiivinen saa
    korkeammat pisteet kuin satunnainen negatiivinen."""
    pos = rng.choice(pisteet[y == 1], parit)
    neg = rng.choice(pisteet[y == 0], parit)
    return float(np.mean(pos > neg))
# @loppu parit


def main() -> None:
    rng = np.random.default_rng(17)
    pisteet, petos = tapahtumat(20_000, rng)
    # @alku ajo
    fpr, tpr = roc(pisteet, petos)
    print(f"AUC puolisuunnikassäännöllä {auc(fpr, tpr):.3f}")
    print(f"AUC satunnaisista pareista  "
          f"{paritodennakoisyys(pisteet, petos, rng):.2f}")
    print(f"scikit-learnin roc_auc_score {roc_auc_score(petos, pisteet):.3f}")
    for raja in (0.01, 0.05, 0.20):
        i = int(np.searchsorted(fpr, raja, side="right")) - 1
        print(f"väärien hälytysten osuus {raja:4.0%}: saanti {tpr[i]:.2f}")
    arvaus = rng.random(len(petos))
    print(f"satunnaiset pisteet: AUC {auc(*roc(arvaus, petos)):.2f}")
    # @loppu ajo


if __name__ == "__main__":
    main()
