"""Jäsennyspuu: lähdekielen lausekkeet, lauseet ja funktio.

Lähdekieli on C++:n pieni osajoukko, jonka voi kääntää myös g++:lla
C-simulaatiota varten. Skalaarit ovat 32-bittisiä int-lukuja tai
mielivaltaisen levyisiä kokonaislukuja luku<N> ja uluku<N>.
"""

from __future__ import annotations

from dataclasses import dataclass, field


# @alku tyyppi
@dataclass(frozen=True)
class Tyyppi:
    """Kokonaislukutyyppi: leveys bitteinä ja etumerkillisyys. C:n omat
    tyypit int ja bool (c) noudattavat C:n sääntöjä: int (+) int on int."""
    leveys: int
    etumerkki: bool = True
    c: bool = False

    @property
    def pienin(self) -> int:
        return -(1 << (self.leveys - 1)) if self.etumerkki else 0

    @property
    def suurin(self) -> int:
        return (1 << (self.leveys - self.etumerkki)) - 1

    def sovita(self, arvo: int) -> int:
        """Katkaisee arvon tyypin leveyteen (kahden komplementti)."""
        arvo &= (1 << self.leveys) - 1
        if self.etumerkki and arvo >> (self.leveys - 1):
            arvo -= 1 << self.leveys
        return arvo

    def __str__(self) -> str:
        if self.c:
            return "int" if self.leveys == 32 else "bool"
        return f"{'luku' if self.etumerkki else 'uluku'}<{self.leveys}>"


INT = Tyyppi(32, True, True)
BITTI = Tyyppi(1, False, True)      # vertailun tulos (bool)
SUURIN_LEVEYS = 64
# @loppu tyyppi


# @alku lausekkeet
@dataclass(frozen=True)
class Luku:
    arvo: int


@dataclass(frozen=True)
class Nimi:
    nimi: str


@dataclass(frozen=True)
class Indeksi:
    taulu: str
    indeksi: Lauseke


@dataclass(frozen=True)
class Binaari:
    op: str
    vasen: Lauseke
    oikea: Lauseke


@dataclass(frozen=True)
class Unaari:
    op: str
    arvo: Lauseke


@dataclass(frozen=True)
class Ehto:
    ehto: Lauseke
    tosi: Lauseke
    epatosi: Lauseke


@dataclass(frozen=True)
class Lue:
    virta: str


@dataclass(frozen=True)
class Muunnos:
    """Tyyppimuunnos luku<8>(x): katkaisee tai laajentaa arvon."""
    tyyppi: Tyyppi
    arvo: Lauseke


Lauseke = Luku | Nimi | Indeksi | Binaari | Unaari | Ehto | Lue | Muunnos
# @loppu lausekkeet


# @alku lauseet
@dataclass(frozen=True)
class Pragma:
    laji: str                       # pipeline, unroll, array_partition, ...
    asetukset: dict[str, str]
    rivi: int


@dataclass(frozen=True)
class Sijoitus:
    kohde: Nimi | Indeksi
    arvo: Lauseke
    rivi: int


@dataclass(frozen=True)
class Kirjoita:
    virta: str
    arvo: Lauseke
    rivi: int


@dataclass(frozen=True)
class Jos:
    ehto: Lauseke
    tosi: list[Lause]
    epatosi: list[Lause]
    rivi: int


@dataclass(frozen=True)
class Silmukka:
    nimi: str
    muuttuja: str
    alku: int
    askel: int
    kierrokset: int
    runko: list[Lause]
    pragmat: list[Pragma]
    rivi: int


@dataclass(frozen=True)
class Palauta:
    arvo: Lauseke
    rivi: int


Lause = Sijoitus | Kirjoita | Jos | Silmukka | Palauta
# @loppu lauseet


# @alku funktio
@dataclass(frozen=True)
class Parametri:
    nimi: str
    laji: str                       # skalaari, taulu tai virta
    koko: int = 0                   # taulukon alkioiden määrä
    vain_luku: bool = False         # const-taulukko
    tyyppi: Tyyppi = INT            # skalaarin tai taulukon alkion tyyppi


@dataclass
class Funktio:
    nimi: str
    palauttaa: bool
    parametrit: list[Parametri]
    runko: list[Lause]
    pragmat: list[Pragma]
    paikalliset: dict[str, int] = field(default_factory=dict)
    vakiotaulut: dict[str, list[int]] = field(default_factory=dict)
    tyypit: dict[str, Tyyppi] = field(default_factory=dict)  # paikalliset
    paluu: Tyyppi = INT

    def tyyppi(self, nimi: str) -> Tyyppi:
        """Muuttujan, taulukon alkion (z tai z[3]) tai parametrin tyyppi."""
        nimi = nimi.split("[")[0]
        p = self.parametri(nimi)
        if p is not None:
            return p.tyyppi
        return self.tyypit.get(nimi, INT)

    def parametri(self, nimi: str) -> Parametri | None:
        for p in self.parametrit:
            if p.nimi == nimi:
                return p
        return None
# @loppu funktio


class KaannosVirhe(Exception):
    """Lähdekoodin virhe, joka ilmoitetaan rivinumeron kanssa."""

    def __init__(self, rivi: int, viesti: str) -> None:
        super().__init__(f"rivi {rivi}: {viesti}")
        self.rivi = rivi
