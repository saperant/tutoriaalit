"""Looginen päättely: tietämyskanta, seuraaminen, Hornin lausekkeet,
yhdistäminen ja suunnittelu hakuna."""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass
from itertools import combinations

# Literaali on merkkijono; negaatio merkitään etuliitteellä "-".
Lauseke = frozenset[str]           # disjunktio literaaleista


def ei(literaali: str) -> str:
    return literaali[1:] if literaali.startswith("-") else "-" + literaali


def lauseke(*literaalit: str) -> Lauseke:
    return frozenset(literaalit)


# @alku dpll
def dpll(lausekkeet: list[Lauseke]) -> dict[str, bool] | None:
    """Palauttaa lausekkeet toteuttavan mallin tai None, jos sellaista ei ole.

    Yksikköpropagointi ja haarautuminen; algoritmin periaate on taidossa
    Diskreetti matematiikka."""
    malli: dict[str, bool] = {}
    while True:
        if any(not c for c in lausekkeet):
            return None                  # tyhjä lauseke: ristiriita
        yksikko = next((c for c in lausekkeet if len(c) == 1), None)
        if yksikko is None:
            break
        (literaali,) = yksikko
        malli[literaali.lstrip("-")] = not literaali.startswith("-")
        lausekkeet = _sijoita(lausekkeet, literaali)
    if not lausekkeet:
        return malli
    lyhin = min(lausekkeet, key=lambda c: (len(c), sorted(c)))
    literaali = min(lyhin)
    for valinta in (literaali, ei(literaali)):
        tulos = dpll([*lausekkeet, lauseke(valinta)])
        if tulos is not None:
            return malli | tulos
    return None


def _sijoita(lausekkeet: list[Lauseke], tosi: str) -> list[Lauseke]:
    """Poistaa toteutuneet lausekkeet ja epätoden literaalin muista."""
    epatosi = ei(tosi)
    return [c - {epatosi} for c in lausekkeet if tosi not in c]
# @loppu dpll


# @alku seuraa
def seuraa(kanta: list[Lauseke], literaali: str) -> bool:
    """Seuraako literaali tietämyskannasta (KB |= literaali)?

    Seuraa täsmälleen silloin, kun KB ja literaalin negaatio yhdessä
    ovat ristiriitaiset eli mallia ei ole."""
    return dpll([*kanta, lauseke(ei(literaali))]) is None
# @loppu seuraa


# @alku tasan
def tasan(k: int, muuttujat: list[str]) -> list[Lauseke]:
    """Lausekkeet väitteelle "muuttujista täsmälleen k on tosia"."""
    n = len(muuttujat)
    # Enintään k: jokaisesta k + 1 muuttujan joukosta jokin on epätosi.
    enintaan = [lauseke(*(ei(m) for m in joukko))
                for joukko in combinations(muuttujat, k + 1)]
    # Vähintään k: jokaisesta n - k + 1 muuttujan joukosta jokin on tosi.
    vahintaan = [lauseke(*joukko)
                 for joukko in combinations(muuttujat, n - k + 1)]
    return enintaan + vahintaan
# @loppu tasan


# @alku horn
@dataclass(frozen=True)
class Saanto:
    """Hornin lauseke: jos kaikki ehdot ovat tosia, seuraus on tosi."""

    ehdot: frozenset[str]
    seuraus: str


def ketjuta(saannot: list[Saanto], tosiasiat: list[str]
            ) -> list[tuple[str, Saanto | None]]:
    """Eteenpäin ketjutus: johtaa kaiken, mikä tosiasioista seuraa.

    Palauttaa johdetut atomit johtamisjärjestyksessä ja säännön, jolla
    kukin saatiin (tosiasioilla None). Aika on lineaarinen kannan kokoon
    nähden: jokainen ehto käsitellään kerran."""
    puuttuu = {s: len(s.ehdot) for s in saannot}
    kaytto: dict[str, list[Saanto]] = {}
    for s in saannot:
        for ehto in sorted(s.ehdot):
            kaytto.setdefault(ehto, []).append(s)
    johdettu: dict[str, Saanto | None] = {}
    tyolista: list[tuple[str, Saanto | None]] = [(t, None)
                                                 for t in tosiasiat]
    while tyolista:
        atomi, peruste = tyolista.pop(0)
        if atomi in johdettu:
            continue
        johdettu[atomi] = peruste
        for s in kaytto.get(atomi, []):
            puuttuu[s] -= 1
            if puuttuu[s] == 0:
                tyolista.append((s.seuraus, s))
    return list(johdettu.items())
# @loppu horn


# --- Yhdistäminen (unifiointi) ------------------------------------------

# Termi on muuttuja ("?x"), vakio ("anna") tai rakenne ("vanhempi", t1, t2).
Termi = str | tuple["Termi", ...]
Sijoitus = dict[str, Termi]


# @alku yhdista
def on_muuttuja(t: Termi) -> bool:
    return isinstance(t, str) and t.startswith("?")


def arvo(t: Termi, s: Sijoitus) -> Termi:
    """Seuraa sijoitusketjua, kunnes vastaan tulee sitomaton termi."""
    while isinstance(t, str) and t in s:
        t = s[t]
    return t


def esiintyy(muuttuja: str, t: Termi, s: Sijoitus) -> bool:
    t = arvo(t, s)
    if t == muuttuja:
        return True
    return isinstance(t, tuple) and any(esiintyy(muuttuja, osa, s)
                                        for osa in t)


def yhdista(a: Termi, b: Termi, s: Sijoitus | None = None) -> Sijoitus | None:
    """Yleisin sijoitus, joka tekee termeistä samat, tai None."""
    s = {} if s is None else s
    a, b = arvo(a, s), arvo(b, s)
    if a == b:
        return s
    if isinstance(a, str) and on_muuttuja(a):
        return None if esiintyy(a, b, s) else {**s, a: b}
    if isinstance(b, str) and on_muuttuja(b):
        return yhdista(b, a, s)
    if isinstance(a, tuple) and isinstance(b, tuple) and len(a) == len(b):
        for osa_a, osa_b in zip(a, b, strict=True):
            uusi = yhdista(osa_a, osa_b, s)
            if uusi is None:
                return None
            s = uusi
        return s
    return None


def sovella(t: Termi, s: Sijoitus) -> Termi:
    t = arvo(t, s)
    if isinstance(t, tuple):
        return tuple(sovella(osa, s) for osa in t)
    return t
# @loppu yhdista


# --- Suunnittelu hakuna -------------------------------------------------

Tila = frozenset[str]


# @alku suunnittelu
@dataclass(frozen=True)
class Toiminto:
    """STRIPS-toiminto: esiehdot sekä lisättävät ja poistettavat tosiasiat."""

    nimi: str
    ehdot: frozenset[str]
    lisaa: frozenset[str]
    poistaa: frozenset[str]


class Suunnitteluongelma:
    """Suunnittelu tilahakuna: tila on voimassa olevien tosiasioiden
    joukko."""

    def __init__(self, alkutila: Tila, tavoite: Tila,
                 toiminnot: list[Toiminto]) -> None:
        self.alkutila, self.tavoite, self.toiminnot = (alkutila, tavoite,
                                                       toiminnot)

    def alku(self) -> Tila:
        return self.alkutila

    def on_maali(self, tila: Tila) -> bool:
        return self.tavoite <= tila

    def seuraajat(self, tila: Tila) -> Iterator[tuple[str, Tila, float]]:
        for t in self.toiminnot:
            if t.ehdot <= tila:
                yield t.nimi, (tila - t.poistaa) | t.lisaa, 1.0

    def puuttuvat(self, tila: Tila) -> float:
        """Heuristiikka: toteutumattomien tavoitteiden määrä."""
        return float(len(self.tavoite - tila))
# @loppu suunnittelu
