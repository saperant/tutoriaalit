"""Kartan väritys rajoiteongelmana: kolme väriä ei riitä, neljä riittää."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "kirjasto"))
from csp import (  # noqa: E402
    Mittarit,
    karttavaritys,
    pienin_alue,
    ratkaise,
)

VARIT = ("punainen", "sininen", "vihreä", "keltainen")

# @alku kolme
mittarit = Mittarit()
tulos = ratkaise(karttavaritys(3), mittarit)
print(f"3 väriä: {'ratkaisu' if tulos else 'ei ratkaisua'},"
      f" sijoituksia {mittarit.sijoituksia},"
      f" peruutuksia {mittarit.peruutuksia}")
# @loppu kolme

# @alku nelja
mittarit = Mittarit()
tulos = ratkaise(karttavaritys(4), mittarit)
assert tulos is not None
print(f"4 väriä: sijoituksia {mittarit.sijoituksia},"
      f" peruutuksia {mittarit.peruutuksia}")
for maa, vari in tulos.items():
    print(f"  {maa:13s} {VARIT[vari]}")
# @loppu nelja

# @alku vertailu
print("haku                          sijoituksia  peruutuksia")
for nimi, valitse, paattely in (
        ("peruutus", None, "ei"),
        ("+ eteenpäin tarkistus", None, "eteenpain"),
        ("+ pienin arvoalue (MRV)", pienin_alue, "eteenpain"),
        ("+ kaarikonsistenssi (MAC)", pienin_alue, "ac3")):
    mittarit = Mittarit()
    if valitse is None:
        ratkaise(karttavaritys(3), mittarit, paattely=paattely)
    else:
        ratkaise(karttavaritys(3), mittarit, valitse, paattely)
    print(f"{nimi:28s} {mittarit.sijoituksia:12d}"
          f" {mittarit.peruutuksia:12d}")
# @loppu vertailu
