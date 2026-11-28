"""Harha ja varianssi mitattuna: sama koe sadoilla opetusjoukoilla."""

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]
KOHINA = 0.3


def kohde(x: Taulukko) -> Taulukko:
    return np.asarray(np.sin(2.5 * x) + 0.4 * x, dtype=np.float64)


# @alku koe
def hajotelma(aste: int, toistot: int, rng: np.random.Generator
              ) -> tuple[float, float, float]:
    """Sovittaa saman asteen polynomin moneen opetusjoukkoon, joissa
    vain kohina vaihtuu, ja mittaa ennusteiden harhan ja varianssin."""
    x = np.linspace(-2.0, 2.0, 20)              # mittauspisteet
    x_testi = np.linspace(-1.9, 1.9, 50)
    ennusteet = np.empty((toistot, len(x_testi)))
    for i in range(toistot):
        y = kohde(x) + rng.normal(0.0, KOHINA, len(x))
        malli = np.polynomial.Polynomial.fit(x, y, aste, domain=[-2, 2])
        ennusteet[i] = malli(x_testi)
    keski = ennusteet.mean(axis=0)
    harha2 = float(np.mean((keski - kohde(x_testi)) ** 2))
    varianssi = float(np.mean(ennusteet.var(axis=0)))
    # Odotettu virhe uudella havainnolla, jossa on omaa kohinaa:
    uusi = kohde(x_testi) + rng.normal(0.0, KOHINA, ennusteet.shape)
    virhe = float(np.mean((ennusteet - uusi) ** 2))
    return harha2, varianssi, virhe
# @loppu koe


def main() -> None:
    # @alku taulukko
    rng = np.random.default_rng(13)
    print(f"kohinan varianssi {KOHINA ** 2:.3f}")
    print("aste  harha²  varianssi  summa+kohina  mitattu virhe")
    for aste in (1, 3, 5, 7, 10, 14):
        harha2, varianssi, virhe = hajotelma(aste, 2000, rng)
        summa = harha2 + varianssi + KOHINA ** 2
        print(f"{aste:4d}  {harha2:6.3f}  {varianssi:9.3f}"
              f"  {summa:12.3f}  {virhe:13.3f}")
    # @loppu taulukko


if __name__ == "__main__":
    main()
