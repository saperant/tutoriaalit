"""Piirteiden rakentaminen: jaksollinen ja luokkamuuttuja lineaarisessa
mallissa."""

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]


# @alku data
def kulutus(n: int, rng: np.random.Generator
            ) -> tuple[Taulukko, Taulukko, Taulukko]:
    """Toimiston sähkönkulutus (kWh/päivä): vuodenaika ja viikonloppu."""
    paiva = rng.integers(0, 365, n).astype(np.float64)
    viikonloppu = (rng.random(n) < 2 / 7).astype(np.float64)
    y = (400.0 + 120.0 * np.cos(2 * np.pi * (paiva - 15) / 365)
         - 150.0 * viikonloppu + rng.normal(0.0, 25.0, n))
    return paiva, viikonloppu, y
# @loppu data


# @alku piirteet
def suorat_piirteet(paiva: Taulukko, viikonloppu: Taulukko) -> Taulukko:
    return np.column_stack([np.ones(len(paiva)), paiva, viikonloppu])


def jaksolliset_piirteet(paiva: Taulukko, viikonloppu: Taulukko) -> Taulukko:
    """Päivän numero korvataan sinillä ja kosinilla, joiden jakso on vuosi.
    Malli on edelleen lineaarinen kertoimissaan."""
    kulma = 2 * np.pi * paiva / 365
    return np.column_stack([np.ones(len(paiva)), np.sin(kulma),
                            np.cos(kulma), viikonloppu])
# @loppu piirteet


def main() -> None:
    rng = np.random.default_rng(5)
    opetus = kulutus(300, rng)
    testi = kulutus(1000, rng)
    # @alku vertailu
    for nimi, piirteet in (("päivä sellaisenaan", suorat_piirteet),
                           ("sini ja kosini", jaksolliset_piirteet)):
        a = piirteet(opetus[0], opetus[1])
        w = np.linalg.lstsq(a, opetus[2], rcond=None)[0]
        ennuste = piirteet(testi[0], testi[1]) @ w
        virhe = float(np.sqrt(np.mean((ennuste - testi[2]) ** 2)))
        print(f"{nimi:19s} RMSE {virhe:5.1f} kWh, viikonlopun kerroin"
              f" {w[-1]:6.1f}")
    print("kohinan keskihajonta 25 kWh, viikonlopun todellinen vaikutus -150")
    # @loppu vertailu


if __name__ == "__main__":
    main()
