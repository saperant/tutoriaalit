"""Kalibraatio: vastaako ennustettu todennäköisyys toteutunutta osuutta."""

import numpy as np
import numpy.typing as npt
from sklearn.linear_model import LogisticRegression

Taulukko = npt.NDArray[np.float64]


def asiakkaat(n: int, rng: np.random.Generator) -> tuple[Taulukko, Taulukko]:
    """Kaksi piirrettä ja luokka 1 (asiakas lopettaa), noin 10 %."""
    x = rng.normal(0.0, 1.0, (n, 2))
    z = -2.6 + 1.2 * x[:, 0] - 0.8 * x[:, 1]
    return x, (rng.random(n) < 1 / (1 + np.exp(-z))).astype(np.float64)


# @alku taulukko
def luotettavuus(p: Taulukko, y: Taulukko, rajat: list[float]) -> None:
    """Tulostaa lokeroittain ennusteiden keskiarvon ja toteutuneen osuuden."""
    for ala, yla in zip(rajat[:-1], rajat[1:], strict=True):
        lokero = (p >= ala) & (p < yla)
        if lokero.sum() >= 30:
            print(f"  {ala:.1f}-{yla:.1f}: ennuste {p[lokero].mean():.2f},"
                  f" toteutunut {y[lokero].mean():.2f}")
# @loppu taulukko


# @alku korjaus
def korjaa_osuus(p: Taulukko, opetusosuus: float, oikea_osuus: float
                 ) -> Taulukko:
    """Muuntaa todennäköisyydet luokkaosuudesta toiseen: vetosuhde
    kerrotaan osuuksien vetosuhteiden suhteella."""
    kerroin = (oikea_osuus / (1 - oikea_osuus)
               / (opetusosuus / (1 - opetusosuus)))
    veto = p / (1 - p) * kerroin
    return np.asarray(veto / (1 + veto), dtype=np.float64)
# @loppu korjaus


def main() -> None:
    rng = np.random.default_rng(23)
    x, y = asiakkaat(20_000, rng)
    x_testi, y_testi = asiakkaat(20_000, rng)
    rajat = [0.0, 0.1, 0.2, 0.4, 0.6, 0.8, 1.0001]
    # @alku ajo
    malli = LogisticRegression().fit(x, y)
    print("koko aineistolla opetettu malli:")
    luotettavuus(malli.predict_proba(x_testi)[:, 1], y_testi, rajat)
    # Tasapainotus: kaikki lopettaneet ja yhtä monta pysynyttä.
    pos = np.flatnonzero(y == 1)
    neg = rng.choice(np.flatnonzero(y == 0), len(pos), replace=False)
    valitut = np.concatenate([pos, neg])
    tasattu = LogisticRegression().fit(x[valitut], y[valitut])
    p = np.asarray(tasattu.predict_proba(x_testi)[:, 1], dtype=np.float64)
    print("tasapainotetulla otoksella opetettu malli:")
    luotettavuus(p, y_testi, rajat)
    print("sama malli, osuus korjattu takaisin:")
    luotettavuus(korjaa_osuus(p, 0.5, float(y.mean())), y_testi, rajat)
    # @loppu ajo


if __name__ == "__main__":
    main()
