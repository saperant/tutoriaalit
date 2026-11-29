"""Lohkokaavioalgebra: sarja-, rinnan- ja takaisinkytkentä polynomeilla."""

import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
import numpy.typing as npt

sys.path.insert(0, str(Path(__file__).resolve().parent / "03-saatopiiri"))
from saatopiiri import napateksti  # noqa: E402

Polynomi = npt.NDArray[np.floating[Any]]


# @alku lohko
@dataclass(frozen=True)
class Lohko:
    """Siirtofunktio osoittaja(s) / nimittaja(s)."""

    osoittaja: Polynomi
    nimittaja: Polynomi

    def __mul__(self, toinen: "Lohko") -> "Lohko":
        """Sarjakytkentä: siirtofunktiot kerrotaan."""
        return Lohko(np.polymul(self.osoittaja, toinen.osoittaja),
                     np.polymul(self.nimittaja, toinen.nimittaja))

    def __add__(self, toinen: "Lohko") -> "Lohko":
        """Rinnankytkentä: siirtofunktiot lasketaan yhteen."""
        return Lohko(
            np.polyadd(np.polymul(self.osoittaja, toinen.nimittaja),
                       np.polymul(toinen.osoittaja, self.nimittaja)),
            np.polymul(self.nimittaja, toinen.nimittaja))

    def suljettu(self, paluu: "Lohko") -> "Lohko":
        """Negatiivinen takaisinkytkentä: G / (1 + G H)."""
        return Lohko(
            np.polymul(self.osoittaja, paluu.nimittaja),
            np.polyadd(np.polymul(self.nimittaja, paluu.nimittaja),
                       np.polymul(self.osoittaja, paluu.osoittaja)))

    def dc(self) -> float:
        """Staattinen vahvistus eli arvo taajuudella s = 0."""
        return float(self.osoittaja[-1] / self.nimittaja[-1])


def lohko(osoittaja: list[float], nimittaja: list[float]) -> Lohko:
    return Lohko(np.array(osoittaja), np.array(nimittaja))
# @loppu lohko


# @alku silmukka
YKSI = lohko([1.0], [1.0])


def neljikko(g: Lohko, c: Lohko) -> dict[str, Lohko]:
    """Säätöpiirin neljä siirtofunktiota ("gang of four")."""
    return {"T  = GC/(1+GC)": (g * c).suljettu(YKSI),
            "S  = 1/(1+GC)": YKSI.suljettu(g * c),
            "GS = G/(1+GC)": g.suljettu(c),
            "CS = C/(1+GC)": c.suljettu(g)}


uuni = lohko([2.0], [2000.0, 120.0, 1.0])       # uuni ilman viivettä
saatimet = {"P": lohko([2.0], [1.0]),
            "PI": lohko([200.0, 2.0], [100.0, 0.0])}   # 2 (1 + 1/(100 s))
for nimi, c in saatimet.items():
    print(f"{nimi}-säädin, staattiset vahvistukset:")
    for kaava, f in neljikko(uuni, c).items():
        print(f"  {kaava:15} {f.dc():6.3f}")
    navat = np.roots((uuni * c).suljettu(YKSI).nimittaja)
    print("  navat:", napateksti(navat, 4))
# @loppu silmukka

# @alku herkkyys
# Prosessin vahvistus pienenee 10 %. Kuinka paljon lähtö muuttuu?
heikompi = lohko([1.8], [2000.0, 120.0, 1.0])
p = saatimet["P"]
avoin = 100.0 * (heikompi.dc() / uuni.dc() - 1.0)
t0, t1 = (uuni * p).suljettu(YKSI).dc(), (heikompi * p).suljettu(YKSI).dc()
print(f"avoin ohjaus: lähtö muuttuu {avoin:.1f} %")
print(f"P-säätö:      lähtö muuttuu {100.0 * (t1 / t0 - 1.0):.1f} %")
# @loppu herkkyys
