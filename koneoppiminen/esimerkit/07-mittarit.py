"""Luokittimen mittarit epätasapainoisessa aineistossa."""

import numpy as np
import numpy.typing as npt
from sklearn.metrics import f1_score, precision_score, recall_score

Taulukko = npt.NDArray[np.float64]


# @alku data
def tapahtumat(n: int, rng: np.random.Generator) -> tuple[Taulukko, Taulukko]:
    """Korttitapahtumien riskipisteet (0..1) ja oikea luokka; noin kaksi
    prosenttia tapahtumista on väärinkäytöksiä."""
    petos = (rng.random(n) < 0.02).astype(np.float64)
    pisteet = np.where(petos == 1, rng.beta(5.0, 2.0, n),
                       rng.beta(1.2, 6.0, n))
    return pisteet, petos
# @loppu data


# @alku mittarit
def sekaannus(ennuste: Taulukko, y: Taulukko) -> tuple[int, int, int, int]:
    """Palauttaa oikeat positiiviset, väärät positiiviset, väärät
    negatiiviset ja oikeat negatiiviset."""
    tp = int(np.sum((ennuste == 1) & (y == 1)))
    fp = int(np.sum((ennuste == 1) & (y == 0)))
    fn = int(np.sum((ennuste == 0) & (y == 1)))
    return tp, fp, fn, len(y) - tp - fp - fn


def mittarit(ennuste: Taulukko, y: Taulukko
             ) -> tuple[float, float, float, float]:
    """Osuvuus, tarkkuus, saanti ja F1."""
    tp, fp, fn, tn = sekaannus(ennuste, y)
    tarkkuus = tp / (tp + fp) if tp + fp else 0.0
    saanti = tp / (tp + fn) if tp + fn else 0.0
    f1 = (2 * tarkkuus * saanti / (tarkkuus + saanti)
          if tarkkuus + saanti else 0.0)
    return (tp + tn) / len(y), tarkkuus, saanti, f1
# @loppu mittarit


def main() -> None:
    rng = np.random.default_rng(17)
    pisteet, petos = tapahtumat(20_000, rng)
    # @alku kynnykset
    print(f"väärinkäytöksiä {int(petos.sum())} / {len(petos)}")
    print("luokitin            osuvuus  tarkkuus  saanti    F1  hälytyksiä")
    rivit = [("ei koskaan hälytä", np.zeros(len(petos)))]
    rivit += [(f"kynnys {k:.1f}", (pisteet >= k).astype(np.float64))
              for k in (0.3, 0.5, 0.7)]
    for nimi, ennuste in rivit:
        osuvuus, tarkkuus, saanti, f1 = mittarit(ennuste, petos)
        print(f"{nimi:19s} {osuvuus:7.3f}  {tarkkuus:8.2f}  {saanti:6.2f}"
              f"  {f1:4.2f}  {int(ennuste.sum()):10d}")
    # @loppu kynnykset
    # @alku kirjasto
    ennuste = (pisteet >= 0.5).astype(np.float64)
    oma = mittarit(ennuste, petos)[1:]
    kirjasto = (precision_score(petos, ennuste), recall_score(petos, ennuste),
                f1_score(petos, ennuste))
    sama = bool(np.allclose(oma, kirjasto))
    print(f"scikit-learnin mittarit: samat luvut:"
          f" {'kyllä' if sama else 'ei'}")
    # @loppu kirjasto


if __name__ == "__main__":
    main()
