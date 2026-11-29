"""Suunnittelu tilahakuna: varastorobotti siirtää kaksi laatikkoa."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "kirjasto"))
from haku import a_tahti, leveyshaku  # noqa: E402
from logiikka import Suunnitteluongelma, Toiminto  # noqa: E402

HUONEET = ("A", "B", "C")
KAYTAVAT = (("A", "B"), ("B", "C"))
LAATIKOT = ("k1", "k2")


# @alku toiminnot
def toiminnot() -> list[Toiminto]:
    """Toimintokaaviot auki kirjoitettuina huoneille ja laatikoille."""
    lista = []
    for a, b in KAYTAVAT:
        for x, y in ((a, b), (b, a)):
            lista.append(Toiminto(
                f"siirry({x},{y})",
                ehdot=frozenset({f"robotti({x})"}),
                lisaa=frozenset({f"robotti({y})"}),
                poistaa=frozenset({f"robotti({x})"})))
    for k in LAATIKOT:
        for x in HUONEET:
            lista.append(Toiminto(
                f"nosta({k},{x})",
                ehdot=frozenset({f"robotti({x})", f"paikka({k},{x})",
                                 "tyhja_koura"}),
                lisaa=frozenset({f"kantaa({k})"}),
                poistaa=frozenset({f"paikka({k},{x})", "tyhja_koura"})))
            lista.append(Toiminto(
                f"laske({k},{x})",
                ehdot=frozenset({f"robotti({x})", f"kantaa({k})"}),
                lisaa=frozenset({f"paikka({k},{x})", "tyhja_koura"}),
                poistaa=frozenset({f"kantaa({k})"})))
    return lista
# @loppu toiminnot


# @alku haku
ongelma = Suunnitteluongelma(
    alkutila=frozenset({"robotti(B)", "tyhja_koura",
                        "paikka(k1,A)", "paikka(k2,C)"}),
    tavoite=frozenset({"paikka(k1,C)", "paikka(k2,A)"}),
    toiminnot=toiminnot())

leveys = leveyshaku(ongelma)
tahti = a_tahti(ongelma, ongelma.puuttuvat)
assert leveys.polku is not None and tahti.polku is not None
print(f"leveyshaku: {len(leveys.polku)} toimintoa,"
      f" laajennettu {leveys.laajennettu}")
print(f"A*:         {len(tahti.polku)} toimintoa,"
      f" laajennettu {tahti.laajennettu}")
for askel, toiminto in enumerate(tahti.polku, 1):
    print(f"{askel:3d}. {toiminto}")
# @loppu haku
