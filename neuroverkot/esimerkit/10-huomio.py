"""Skaalattu pistetulohuomio käsin: kysely, avaimet ja arvot."""

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]


def softmax(z: Taulukko) -> Taulukko:
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return np.asarray(e / e.sum(axis=-1, keepdims=True))


# @alku huomio
def huomio(kyselyt: Taulukko, avaimet: Taulukko, arvot: Taulukko,
           skaalaa: bool = True) -> tuple[Taulukko, Taulukko]:
    """Jokainen kysely saa painotetun keskiarvon arvoista. Paino on
    sitä suurempi, mitä paremmin kysely ja avain sopivat yhteen
    (pistetulo). Palauttaa tuloksen ja painot."""
    pisteet = kyselyt @ avaimet.T
    if skaalaa:
        pisteet = pisteet / np.sqrt(avaimet.shape[1])
    painot = softmax(pisteet)
    return painot @ arvot, painot
# @loppu huomio


# @alku paikkakoodaus
def paikkakoodaus(pituus: int, d: int) -> Taulukko:
    """Sini- ja kosiniaallot eri taajuuksilla: jokainen paikka saa
    oman d-ulotteisen vektorinsa."""
    paikka = np.arange(pituus)[:, None]
    taajuus = 1.0 / 10000.0 ** (np.arange(0, d, 2) / d)
    koodi = np.empty((pituus, d))
    koodi[:, 0::2] = np.sin(paikka * taajuus)
    koodi[:, 1::2] = np.cos(paikka * taajuus)
    return koodi
# @loppu paikkakoodaus


# @alku skaalaus
def kyllastyminen(d: int, rng: np.random.Generator) -> tuple[float, ...]:
    """Satunnaiset kyselyt ja avaimet ulottuvuudessa d: pistetulojen
    hajonta ja suurin huomiopaino keskimäärin, ilman skaalausta ja
    skaalattuna."""
    kyselyt = rng.normal(size=(200, d))
    avaimet = rng.normal(size=(16, d))
    arvot = np.eye(16)
    _, ilman = huomio(kyselyt, avaimet, arvot, skaalaa=False)
    _, kanssa = huomio(kyselyt, avaimet, arvot, skaalaa=True)
    tulot = np.sum(rng.normal(size=(5000, d))
                   * rng.normal(size=(5000, d)), axis=1)
    return (float(tulot.std()),
            float(ilman.max(axis=1).mean()),
            float(kanssa.max(axis=1).mean()))
# @loppu skaalaus


def main() -> None:
    # @alku esimerkki
    avaimet = np.array([[1.0, 0.0], [0.0, 1.0], [-1.0, 0.0]])
    arvot = np.array([[10.0], [20.0], [30.0]])
    kysely = np.array([[0.5, 3.0]])
    tulos, painot = huomio(kysely, avaimet, arvot)
    print("painot:", " ".join(f"{p:.2f}" for p in painot[0]))
    print(f"tulos:  {tulos[0, 0]:.1f}")
    # @loppu esimerkki
    print()
    print("ulottuvuus  pistetulon hajonta  suurin paino keskimäärin")
    print("                                ilman skaalausta  skaalattuna")
    rng = np.random.default_rng(0)
    for d in (4, 64, 1024):
        hajonta, ilman, kanssa = kyllastyminen(d, rng)
        print(f"{d:>10}  {hajonta:>18.1f}  {ilman:>16.2f}  {kanssa:>11.2f}")
    print()
    # @alku jarjestys
    x = rng.normal(size=(5, 8))
    sekoitus = rng.permutation(5)
    alkuperainen, _ = huomio(x, x, x)
    sekoitettu, _ = huomio(x[sekoitus], x[sekoitus], x[sekoitus])
    print("itsehuomio ei näe järjestystä:",
          "kyllä" if np.allclose(alkuperainen[sekoitus], sekoitettu)
          else "ei")
    koodi = paikkakoodaus(50, 32)
    print(f"paikkakoodien pistetulo, etäisyys 3: "
          f"{koodi[0] @ koodi[3]:.2f} ja {koodi[20] @ koodi[23]:.2f}")
    # @loppu jarjestys


if __name__ == "__main__":
    main()
