"""Mihin haku katsoo: laajennetut ruudut kolmella hakutavalla."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "kirjasto"))
from haku import (  # noqa: E402
    Ruudukkoreitti,
    Ruutu,
    Tulos,
    a_tahti,
    ahne,
    tasahintainen,
)

# @alku kartta
KARTTA = [
    "....................",
    "....................",
    "..#########.........",
    "..........#.........",
    "..A.......#.....B...",
    "..........#.........",
    "......#####.........",
    ".......55555........",
    "....................",
]
# @loppu kartta


def piirra(ongelma: Ruudukkoreitti, tulos: Tulos[Ruutu]) -> list[str]:
    """'o' = laajennettu ruutu, '*' = löydetty reitti."""
    kuva = [list(rivi) for rivi in ongelma.kartta]
    for r, s in tulos.jarjestys:
        if kuva[r][s] in ".5":
            kuva[r][s] = "o"
    tila = ongelma.lahto
    assert tulos.polku is not None
    for toiminto in tulos.polku[:-1]:
        tila = next(seur for nimi, seur, _ in ongelma.seuraajat(tila)
                    if nimi == toiminto)
        kuva[tila[0]][tila[1]] = "*"
    return ["".join(rivi) for rivi in kuva]


# @alku vertailu
ongelma = Ruudukkoreitti(KARTTA)
haut = (("tasahintainen (f = g)", tasahintainen(ongelma)),
        ("ahne (f = h)", ahne(ongelma, ongelma.etaisyys)),
        ("A* (f = g + h)", a_tahti(ongelma, ongelma.etaisyys)))
for nimi, tulos in haut:
    print(f"{nimi}: hinta {tulos.hinta:.0f},"
          f" laajennettu {tulos.laajennettu}")
    print("\n".join(piirra(ongelma, tulos)))
# @loppu vertailu
