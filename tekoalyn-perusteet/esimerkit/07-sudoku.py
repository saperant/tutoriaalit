"""Sudoku rajoiteongelmana: päättelyn ja muuttujan valinnan vaikutus."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "kirjasto"))
from csp import Mittarit, ac3, pienin_alue, ratkaise, sudoku  # noqa: E402

# @alku tehtava
TEHTAVA = (".8.579..1" "..41.6.2." "1..3...5."
           "5...376.." ".419....." ".276..59."
           "4...91.32" ".....5..6" ".......8.")
# @loppu tehtava

# Sama ratkaisu, mutta seitsemän vihjettä vähemmän.
VAIKEA = (".8.5....1" "..4..6.2." "1........"
          "5...376.." ".4.9....." ".276..5.."
          "4...91.32" ".....5..6" ".......8.")


def piirra(arvot: dict[str, int]) -> str:
    return "\n".join(" ".join(str(arvot[f"r{r}s{s}"]) for s in range(1, 10))
                     for r in range(1, 10))


# @alku ac3
ongelma = sudoku(TEHTAVA)
alueet = {m: set(a) for m, a in ongelma.arvoalueet.items()}
ennen = sum(len(a) for a in alueet.values())
ac3(ongelma, alueet, Mittarit())
jalkeen = sum(len(a) for a in alueet.values())
ratkenneita = sum(1 for a in alueet.values() if len(a) == 1)
print(f"AC-3: arvoja {ennen} -> {jalkeen},"
      f" yksiarvoisia ruutuja {ratkenneita}/81")
# @loppu ac3

# @alku vertailu
print("haku                          sijoituksia  peruutuksia  tarkistuksia")
for nimi, valitse, paattely in (
        ("peruutus", None, "ei"),
        ("+ eteenpäin tarkistus", None, "eteenpain"),
        ("+ pienin arvoalue (MRV)", pienin_alue, "eteenpain"),
        ("+ kaarikonsistenssi (MAC)", pienin_alue, "ac3")):
    mittarit = Mittarit()
    if valitse is None:
        ratkaisu = ratkaise(sudoku(TEHTAVA), mittarit, paattely=paattely)
    else:
        ratkaisu = ratkaise(sudoku(TEHTAVA), mittarit, valitse, paattely)
    assert ratkaisu is not None
    print(f"{nimi:28s} {mittarit.sijoituksia:12d}"
          f" {mittarit.peruutuksia:12d} {mittarit.tarkistuksia:13d}")
assert ratkaisu is not None
print(piirra(ratkaisu))
# @loppu vertailu

# @alku vaikea
ongelma = sudoku(VAIKEA)
alueet = {m: set(a) for m, a in ongelma.arvoalueet.items()}
ac3(ongelma, alueet, Mittarit())
print(f"vaikeampi tehtävä, AC-3: yksiarvoisia ruutuja"
      f" {sum(1 for a in alueet.values() if len(a) == 1)}/81")
for nimi, paattely, lcv in (("eteenpäin tarkistus + MRV", "eteenpain", False),
                            ("MAC + MRV", "ac3", False),
                            ("MAC + MRV + LCV", "ac3", True)):
    mittarit = Mittarit()
    vastaus = ratkaise(sudoku(VAIKEA), mittarit, pienin_alue, paattely, lcv)
    assert vastaus == ratkaisu
    print(f"{nimi:28s} {mittarit.sijoituksia:12d}"
          f" {mittarit.peruutuksia:12d} {mittarit.tarkistuksia:13d}")
# @loppu vaikea
