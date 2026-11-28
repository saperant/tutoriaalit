"""Perseptroni: lineaarinen luokitin, joka oppii vain virheistään."""

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]


# @alku perseptroni
def perseptroni(a: Taulukko, y: Taulukko, enintaan: int = 100
                ) -> tuple[Taulukko, int, bool]:
    """Luokat ovat -1 ja +1. Jokainen väärin luokiteltu piste siirtää
    painoja itseään kohti. Palauttaa painot, päivitysten määrän ja
    tiedon siitä, saatiinko virheetön läpikäynti."""
    w = np.zeros(a.shape[1])
    paivitykset = 0
    for _ in range(enintaan):
        virheita = 0
        for ai, yi in zip(a, y, strict=True):
            if yi * float(ai @ w) <= 0:
                w = w + yi * ai
                paivitykset += 1
                virheita += 1
        if virheita == 0:
            return w, paivitykset, True
    return w, paivitykset, False
# @loppu perseptroni


def pisteet(vali: float, rng: np.random.Generator
            ) -> tuple[Taulukko, Taulukko]:
    """Kaksi pisteparvea, joiden keskipisteiden etäisyys on `vali`."""
    n = 100
    y = np.where(np.arange(n) < n // 2, -1.0, 1.0)
    x = rng.normal(0.0, 1.0, (n, 2)) + np.outer(y, [vali / 2, 0.0])
    return np.column_stack([np.ones(n), x]), y


def main() -> None:
    # @alku koe
    for vali in (8.0, 5.0, 2.0):
        a, y = pisteet(vali, np.random.default_rng(9))
        w, paivitykset, valmis = perseptroni(a, y)
        virheet = int(np.sum(y * (a @ w) <= 0))
        tila = "erottaa luokat" if valmis else "ei pysähdy"
        print(f"väli {vali:.0f}: {paivitykset:4d} päivitystä, {tila},"
              f" virheitä lopussa {virheet}")
    # @loppu koe


if __name__ == "__main__":
    main()
