"""Keskiarvo peittää osaryhmän: tulokset on eriteltävä ryhmittäin."""

import numpy as np
import numpy.typing as npt
from sklearn.linear_model import LogisticRegression

Taulukko = npt.NDArray[np.float64]
Luokat = npt.NDArray[np.int64]


# @alku data
def mittaukset(n: int, osuus_b: float, rng: np.random.Generator,
               ) -> tuple[Taulukko, Luokat, Luokat]:
    """Laakerin kunto värähtelymittauksesta kahdella anturimallilla.
    Anturi B näyttää saman värähtelyn 2 yksikköä suurempana kuin A.
    Palauttaa lukemat, anturin (0 = A, 1 = B) ja luokan (1 = vika)."""
    anturi = (rng.random(n) < osuus_b).astype(np.int64)
    vika = (rng.random(n) < 0.3).astype(np.int64)
    varahtely = 3.0 + 2.0 * vika + rng.normal(0.0, 0.7, n)
    lukema = varahtely + 2.0 * anturi
    return lukema, anturi, vika
# @loppu data


# @alku erittely
def erittele(nimi: str, oikeat: Luokat, ennuste: Luokat,
             anturi: Luokat) -> None:
    a, b = anturi == 0, anturi == 1
    print(f"{nimi:22s} {np.mean(ennuste == oikeat):6.3f}"
          f" {np.mean(ennuste[a] == oikeat[a]):8.3f}"
          f" {np.mean(ennuste[b] == oikeat[b]):8.3f}")
# @loppu erittely


def main() -> None:
    rng = np.random.default_rng(13)
    # @alku ajo
    lukema, anturi, vika = mittaukset(4000, 0.05, rng)
    t_lukema, t_anturi, t_vika = mittaukset(20000, 0.05, rng)
    print(f"opetusdatassa anturin B mittauksia {int(anturi.sum())} / 4000")
    print("malli                 osuvuus  anturi A  anturi B")

    pelkka = LogisticRegression().fit(lukema[:, None], vika)
    erittele("pelkkä lukema", t_vika,
             pelkka.predict(t_lukema[:, None]), t_anturi)

    piirteet = np.column_stack([lukema, anturi])
    t_piirteet = np.column_stack([t_lukema, t_anturi])
    molemmat = LogisticRegression().fit(piirteet, vika)
    erittele("lukema ja anturimalli", t_vika,
             molemmat.predict(t_piirteet), t_anturi)
    # @loppu ajo

    # @alku muutos
    # Käytössä anturia B aletaan asentaa enemmän: osuus 5 % -> 50 %.
    u_lukema, u_anturi, u_vika = mittaukset(20000, 0.5, rng)
    print("sama malli, kun anturia B on puolet:")
    erittele("pelkkä lukema", u_vika,
             pelkka.predict(u_lukema[:, None]), u_anturi)
    erittele("lukema ja anturimalli", u_vika,
             molemmat.predict(np.column_stack([u_lukema, u_anturi])),
             u_anturi)
    # @loppu muutos


if __name__ == "__main__":
    main()
