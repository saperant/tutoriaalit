"""Ulottuvuuksien kirous: etäisyydet menettävät erottelukykynsä."""

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]


# @alku etaisyydet
def etaisyyssuhde(d: int, rng: np.random.Generator) -> float:
    """Lähimmän ja kaukaisimman pisteen etäisyyksien suhde, kun 500
    pistettä on arvottu tasaisesti d-ulotteiseen yksikkökuutioon."""
    pisteet = rng.random((500, d))
    kysely = rng.random((50, d))
    e = np.linalg.norm(kysely[:, None, :] - pisteet[None, :, :], axis=2)
    return float(np.mean(e.min(axis=1) / e.max(axis=1)))
# @loppu etaisyydet


# @alku naapurusto
def naapuruston_sivu(d: int, osuus: float = 0.01) -> float:
    """Kuinka pitkä sivu d-ulotteisella kuutiolla pitää olla, jotta se
    sisältää annetun osuuden tasaisesti jakautuneista pisteistä."""
    return float(osuus ** (1 / d))
# @loppu naapurusto


def luokittelu(d_kohina: int, rng: np.random.Generator) -> float:
    """5-NN:n osuvuus, kun kahden hyödyllisen piirteen rinnalle
    lisätään d_kohina piirrettä pelkkää kohinaa."""
    def data(n: int) -> tuple[Taulukko, Taulukko]:
        y = (np.arange(n) % 2).astype(np.float64)
        hyoty = rng.normal(0.0, 1.0, (n, 2)) + np.outer(2 * y - 1, [1, 1])
        return np.hstack([hyoty, rng.normal(0.0, 1.0, (n, d_kohina))]), y
    x, y = data(200)
    x_t, y_t = data(1000)
    e = np.linalg.norm(x_t[:, None, :] - x[None, :, :], axis=2)
    lahimmat = np.argsort(e, axis=1, kind="stable")[:, :5]
    return float(np.mean((y[lahimmat].mean(axis=1) > 0.5) == y_t))


def main() -> None:
    # @alku taulukko
    rng = np.random.default_rng(71)
    print("ulottuvuus  lähin/kaukaisin  1 %:n naapuruston sivu")
    for d in (2, 10, 100, 1000):
        print(f"{d:10d}  {etaisyyssuhde(d, rng):15.2f}"
              f"  {naapuruston_sivu(d):22.2f}")
    print("kohinapiirteitä  5-NN:n osuvuus")
    for d_kohina in (0, 10, 100, 1000):
        print(f"{d_kohina:15d}  {luokittelu(d_kohina, rng):14.2f}")
    # @loppu taulukko


if __name__ == "__main__":
    main()
