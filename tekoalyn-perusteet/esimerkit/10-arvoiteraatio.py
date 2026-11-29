"""Arvoiteraatio varastorobotin ruudukossa."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "kirjasto"))
from mdp import (  # noqa: E402
    Ruudukkomaailma,
    ahne_politiikka,
    arvoiteraatio,
    piirra,
    q_arvo,
)

# @alku kartta
KARTTA = [
    "......+",
    ".##.#.-",
    "....#..",
    ".#.....",
]
ALKU = (3, 0)
# @loppu kartta


def tulosta_arvot(maailma: Ruudukkomaailma,
                  arvot: dict[tuple[int, int], float]) -> None:
    for r, rivi in enumerate(maailma.kartta):
        print(" ".join("  ### " if merkki == "#" else f"{arvot[r, s]:6.2f}"
                       for s, merkki in enumerate(rivi)))


if __name__ == "__main__":
    # @alku ratkaisu
    maailma = Ruudukkomaailma(KARTTA, askelpalkkio=-0.04, liukas=0.2)
    arvot, muutokset = arvoiteraatio(maailma)
    print(f"kierroksia {len(muutokset)}")
    tulosta_arvot(maailma, arvot)
    print()
    print("\n".join(piirra(maailma, ahne_politiikka(maailma, arvot))))
    # @loppu ratkaisu

    # @alku toiminnot
    tila = (1, 5)
    print(f"\ntoimintojen arvot ruudussa {tila}:")
    for toiminto in ("pohjoinen", "itä", "etelä", "länsi"):
        q = q_arvo(maailma, arvot, tila, toiminto)
        print(f"  {toiminto:10s} {q:6.3f}")
    # @loppu toiminnot

    # @alku suppeneminen
    alennettu = Ruudukkomaailma(KARTTA, alennus=0.9)
    _, muutokset = arvoiteraatio(alennettu)
    print("\nalennus 0.9: suurin muutos kierroksittain")
    for k in (5, 10, 20, 30):
        print(f"  kierros {k:2d}: {muutokset[k]:.2e}  suhde edelliseen"
              f" {muutokset[k] / muutokset[k - 1]:.3f}")
    suurin = max(b / a for a, b in zip(muutokset, muutokset[1:],
                                       strict=False))
    print(f"  kierroksia {len(muutokset)}, suurin suhde {suurin:.3f}")
    # @loppu suppeneminen
