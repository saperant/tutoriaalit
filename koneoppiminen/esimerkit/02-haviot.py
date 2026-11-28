"""Häviöfunktio määrää, mitä malli oppii: keskiarvo ja mediaani."""

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]


# @alku haviot
def neliohavio(ennuste: float, y: Taulukko) -> float:
    return float(np.mean((y - ennuste) ** 2))


def itseisarvohavio(ennuste: float, y: Taulukko) -> float:
    return float(np.mean(np.abs(y - ennuste)))
# @loppu haviot


# @alku minimi
def paras_vakio(havio: str, y: Taulukko) -> float:
    """Etsii vakioennusteen, joka minimoi empiirisen riskin."""
    ehdokkaat = np.linspace(float(y.min()), float(y.max()), 20001)
    f = neliohavio if havio == "nelio" else itseisarvohavio
    riskit = [f(float(c), y) for c in ehdokkaat]
    return float(ehdokkaat[int(np.argmin(riskit))])
# @loppu minimi


def main() -> None:
    # @alku koe
    # Toimitusajat päivinä; viimeinen on poikkeama (paketti hukassa).
    ajat = np.array([2.0, 3.0, 3.0, 4.0, 3.0, 2.0, 4.0, 3.0, 30.0])
    print("aineisto          neliöhäviö    itseisarvohäviö")
    for nimi, y in (("ilman poikkeamaa", ajat[:-1]), ("kaikki", ajat)):
        print(f"{nimi:16s}  {paras_vakio('nelio', y):5.2f}"
              f"         {paras_vakio('itseis', y):5.2f}")
        print(f"{'':16s}  keskiarvo {float(np.mean(y)):.2f}"
              f" mediaani {float(np.median(y)):.2f}")
    # @loppu koe


if __name__ == "__main__":
    main()
