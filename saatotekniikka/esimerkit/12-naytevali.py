"""Näytevälin ja laskentaviiveen vaikutus säätöpiiriin."""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "03-saatopiiri"))
from saatopiiri import (  # noqa: E402
    MOOTTORI_ASEMA,
    Ajo,
    Kompensaattori,
    Saadin,
    askel,
    simuloi,
    tunnusluvut,
)

DT = 1e-4                                   # prosessin simulointiaskel
K, TAU, ALFA, W_C, VARA = 4.12, 0.0313, 0.284, 60.0, 55.0


# @alku naytteistys
class Naytteistetty:
    """Ajaa säädintä vain joka `jako`:nnella askeleella.

    Välillä ohjaus pidetään vakiona. Laskentaviiveellä uusi ohjaus
    otetaan käyttöön vasta seuraavalla näytteellä.
    """

    def __init__(self, saadin: Saadin, jako: int, viive: bool) -> None:
        self.saadin, self.jako, self.viive = saadin, jako, viive
        self.laskuri, self.ohjaus, self.seuraava = 0, 0.0, 0.0

    def askel(self, asetus: float, mittaus: float) -> float:
        if self.laskuri % self.jako == 0:
            uusi = self.saadin.askel(asetus, mittaus)
            self.ohjaus = self.seuraava if self.viive else uusi
            self.seuraava = uusi
        self.laskuri += 1
        return self.ohjaus
# @loppu naytteistys


# @alku koe
def koe(h: float, viive: bool) -> Ajo:
    saadin = Kompensaattori((K * TAU, K), (ALFA * TAU, 1.0), h)
    naytteistetty = Naytteistetty(saadin, round(h / DT), viive)
    return simuloi(MOOTTORI_ASEMA, naytteistetty, 0.6, DT, askel(0.0))


def arvio(h: float, viive: bool) -> float:
    """Vaihevara, kun pito (h/2) ja laskenta (h) lasketaan viiveeksi."""
    return VARA - math.degrees(W_C * h * (1.5 if viive else 0.5))
# @loppu koe


VALIT = (0.0005, 0.002, 0.005, 0.01, 0.02)
AJOT = {(h, viive): koe(h, viive) for h in VALIT for viive in (False, True)}
print(f"{'näyteväli':>10}{'w_s / w_c':>11}  {'ei laskentaviivettä':>21}"
      f"  {'laskentaviive':>21}")
for h in VALIT:
    rivi = f"{1e3 * h:>7.1f} ms{2.0 * math.pi / h / W_C:>11.0f}"
    for viive in (False, True):
        luvut = tunnusluvut(AJOT[h, viive])
        tulos = (f"ylitys {luvut.ylitys:3.0f} %"
                 if math.isfinite(luvut.asettumisaika) else "epästabiili")
        rivi += f"  vara {arvio(h, viive):3.0f}°, {tulos:12}"
    print(rivi.rstrip())
