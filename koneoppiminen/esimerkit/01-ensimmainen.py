"""Ulkoa opettelu vastaan yleistäminen: vuokra pinta-alan funktiona."""

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]


# @alku data
def asunnot(n: int, rng: np.random.Generator) -> tuple[Taulukko, Taulukko]:
    """Pinta-ala (m²) ja vuokra (€/kk): suora ja satunnainen vaihtelu."""
    ala = rng.uniform(20.0, 90.0, n)
    vuokra = 300.0 + 14.0 * ala + rng.normal(0.0, 80.0, n)
    return ala, vuokra
# @loppu data


# @alku mallit
def ulkomuisti(ala: Taulukko, vuokra: Taulukko, uusi: Taulukko) -> Taulukko:
    """Palauttaa sen opetusasunnon vuokran, jonka pinta-ala on lähin."""
    lahin = np.argmin(np.abs(uusi[:, None] - ala[None, :]), axis=1)
    return vuokra[lahin]


def suora(ala: Taulukko, vuokra: Taulukko, uusi: Taulukko) -> Taulukko:
    """Sovittaa suoran pienimmällä neliösummalla ja ennustaa sillä."""
    b, a = np.polyfit(ala, vuokra, 1)
    return np.asarray(a + b * uusi, dtype=np.float64)
# @loppu mallit


def rmse(ennuste: Taulukko, oikea: Taulukko) -> float:
    return float(np.sqrt(np.mean((ennuste - oikea) ** 2)))


def main() -> None:
    # @alku vertailu
    rng = np.random.default_rng(1)
    ala, vuokra = asunnot(40, rng)          # opetusaineisto
    uusi_ala, uusi_vuokra = asunnot(1000, rng)   # asunnot, joita ei nähty
    print("malli        opetusvirhe  virhe uusilla")
    for nimi, malli in (("ulkomuisti", ulkomuisti), ("suora", suora)):
        opetus = rmse(malli(ala, vuokra, ala), vuokra)
        uudet = rmse(malli(ala, vuokra, uusi_ala), uusi_vuokra)
        print(f"{nimi:12s} {opetus:8.0f} €   {uudet:8.0f} €")
    print("kohinan keskihajonta 80 € on paras mahdollinen virhe")
    # @loppu vertailu


if __name__ == "__main__":
    main()
