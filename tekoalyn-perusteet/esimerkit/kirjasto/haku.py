"""Tilahaku: ongelman rajapinta, hakualgoritmit ja kaksi esimerkkiongelmaa."""

from __future__ import annotations

import heapq
from collections import deque
from collections.abc import Callable, Hashable, Iterator
from dataclasses import dataclass, field
from typing import Protocol


# @alku ongelma
class Ongelma[T: Hashable](Protocol):
    """Hakuongelma: alkutila, maalitesti ja siirtymämalli."""

    def alku(self) -> T: ...

    def on_maali(self, tila: T) -> bool: ...

    def seuraajat(self, tila: T) -> Iterator[tuple[str, T, float]]:
        """Tuottaa kolmikot (toiminto, seuraava tila, askeleen hinta)."""
        ...
# @loppu ongelma


# @alku tulos
@dataclass
class Tulos[T]:
    """Haun tulos ja mittarit."""

    polku: list[str] | None            # toiminnot alusta maaliin
    hinta: float = 0.0
    laajennettu: int = 0               # laajennettujen solmujen määrä
    muistissa: int = 0                 # suurin yhtä aikaa talletettu määrä
    jarjestys: list[T] = field(default_factory=list)
# @loppu tulos


def _polku[T](vanhempi: dict[T, tuple[T, str] | None], tila: T) -> list[str]:
    toiminnot: list[str] = []
    while (edellinen := vanhempi[tila]) is not None:
        tila, toiminto = edellinen
        toiminnot.append(toiminto)
    toiminnot.reverse()
    return toiminnot


# @alku leveyshaku
def leveyshaku[T: Hashable](ongelma: Ongelma[T]) -> Tulos[T]:
    """Laajentaa solmut syvyysjärjestyksessä: lyhin polku askelina."""
    alku = ongelma.alku()
    vanhempi: dict[T, tuple[T, str] | None] = {alku: None}
    hinta: dict[T, float] = {alku: 0.0}
    jono = deque([alku])
    tulos: Tulos[T] = Tulos(None)
    while jono:
        tila = jono.popleft()
        tulos.laajennettu += 1
        tulos.jarjestys.append(tila)
        if ongelma.on_maali(tila):
            tulos.polku, tulos.hinta = _polku(vanhempi, tila), hinta[tila]
            break
        for toiminto, seuraava, askel in ongelma.seuraajat(tila):
            if seuraava not in vanhempi:
                vanhempi[seuraava] = (tila, toiminto)
                hinta[seuraava] = hinta[tila] + askel
                jono.append(seuraava)
    tulos.muistissa = len(vanhempi)
    return tulos
# @loppu leveyshaku


# @alku paras-ensin
def paras_ensin[T: Hashable](
        ongelma: Ongelma[T],
        f: Callable[[float, T], float]) -> Tulos[T]:
    """Laajentaa aina solmun, jonka f(g, tila) on pienin.

    f = g antaa tasahintaisen haun (Dijkstra), f = h ahneen haun ja
    f = g + h A*-haun. Tasapelit ratkaistaan lisäysjärjestyksessä,
    joten tulos on toistettava."""
    alku = ongelma.alku()
    g: dict[T, float] = {alku: 0.0}
    vanhempi: dict[T, tuple[T, str] | None] = {alku: None}
    keko: list[tuple[float, int, T]] = [(f(0.0, alku), 0, alku)]
    suljettu: set[T] = set()
    laskuri = 0
    tulos: Tulos[T] = Tulos(None)
    while keko:
        _, _, tila = heapq.heappop(keko)
        if tila in suljettu:
            continue                    # vanhentunut merkintä keossa
        suljettu.add(tila)
        tulos.laajennettu += 1
        tulos.jarjestys.append(tila)
        if ongelma.on_maali(tila):
            tulos.polku, tulos.hinta = _polku(vanhempi, tila), g[tila]
            break
        for toiminto, seuraava, askel in ongelma.seuraajat(tila):
            uusi = g[tila] + askel
            if seuraava not in g or uusi < g[seuraava]:
                g[seuraava] = uusi
                vanhempi[seuraava] = (tila, toiminto)
                suljettu.discard(seuraava)   # halvempi reitti: avataan
                laskuri += 1
                heapq.heappush(keko, (f(uusi, seuraava), laskuri, seuraava))
    tulos.muistissa = len(g)
    return tulos
# @loppu paras-ensin


# @alku a-tahti
def a_tahti[T: Hashable](ongelma: Ongelma[T], h: Callable[[T], float],
                         paino: float = 1.0) -> Tulos[T]:
    """A*: f = g + paino * h. Paino 1 on tavallinen A*."""
    return paras_ensin(ongelma, lambda g, tila: g + paino * h(tila))


def tasahintainen[T: Hashable](ongelma: Ongelma[T]) -> Tulos[T]:
    return paras_ensin(ongelma, lambda g, _tila: g)


def ahne[T: Hashable](ongelma: Ongelma[T],
                      h: Callable[[T], float]) -> Tulos[T]:
    return paras_ensin(ongelma, lambda _g, tila: h(tila))
# @loppu a-tahti


# @alku ida
def ida_tahti[T: Hashable](ongelma: Ongelma[T],
                           h: Callable[[T], float]) -> Tulos[T]:
    """Iteratiivisesti syvenevä A*: syvyyshaku f-rajalla, jota nostetaan.

    Muistissa on vain nykyinen polku, mutta solmuja laajennetaan
    uudelleen jokaisella kierroksella."""
    alku = ongelma.alku()
    tulos: Tulos[T] = Tulos(None)
    polku: list[T] = [alku]
    toiminnot: list[str] = []

    def syvenna(g: float, raja: float) -> float:
        """Palauttaa pienimmän rajan ylittäneen f-arvon; -1 = maali."""
        tila = polku[-1]
        f = g + h(tila)
        if f > raja:
            return f
        tulos.laajennettu += 1
        tulos.muistissa = max(tulos.muistissa, len(polku))
        if ongelma.on_maali(tila):
            tulos.hinta = g
            return -1.0
        pienin = float("inf")
        for toiminto, seuraava, askel in ongelma.seuraajat(tila):
            if seuraava in polku:        # ei kierretä kehää
                continue
            polku.append(seuraava)
            toiminnot.append(toiminto)
            t = syvenna(g + askel, raja)
            if t < 0:
                return t
            pienin = min(pienin, t)
            polku.pop()
            toiminnot.pop()
        return pienin

    raja = h(alku)
    while True:
        t = syvenna(0.0, raja)
        if t < 0:
            tulos.polku = list(toiminnot)
            return tulos
        if t == float("inf"):
            return tulos
        raja = t
# @loppu ida


# --- Kahdeksan palan peli ------------------------------------------------

Lauta = tuple[int, ...]          # 9 ruutua riveittäin, 0 = tyhjä
MAALI: Lauta = (1, 2, 3, 4, 5, 6, 7, 8, 0)
_SIIRROT = (("ylös", -3), ("alas", 3), ("vasen", -1), ("oikea", 1))


# @alku kahdeksan
class Kahdeksanpeli:
    """3 x 3 -liukupalapeli. Toiminto kertoo, mihin tyhjä ruutu siirtyy."""

    def __init__(self, alku: Lauta) -> None:
        self._alku = alku

    def alku(self) -> Lauta:
        return self._alku

    def on_maali(self, tila: Lauta) -> bool:
        return tila == MAALI

    def seuraajat(self, tila: Lauta) -> Iterator[tuple[str, Lauta, float]]:
        tyhja = tila.index(0)
        for nimi, muutos in _SIIRROT:
            kohde = tyhja + muutos
            if not 0 <= kohde < 9:
                continue
            if abs(muutos) == 1 and kohde // 3 != tyhja // 3:
                continue                 # ei rivin reunan yli
            uusi = list(tila)
            uusi[tyhja], uusi[kohde] = uusi[kohde], uusi[tyhja]
            yield nimi, tuple(uusi), 1.0
# @loppu kahdeksan


# @alku heuristiikat
def vaarin(tila: Lauta) -> float:
    """h1: väärässä ruudussa olevien palojen määrä."""
    return float(sum(1 for i, pala in enumerate(tila)
                     if pala != 0 and pala != MAALI[i]))


def manhattan(tila: Lauta) -> float:
    """h2: palojen vaaka- ja pystyetäisyyksien summa maalipaikoistaan."""
    summa = 0
    for i, pala in enumerate(tila):
        if pala != 0:
            maali = pala - 1
            summa += abs(i // 3 - maali // 3) + abs(i % 3 - maali % 3)
    return float(summa)
# @loppu heuristiikat


def sekoita(siirtoja: int, siemen: int) -> Lauta:
    """Tekee maalista ratkeavan alkutilan satunnaisilla siirroilla."""
    import random

    rng = random.Random(siemen)
    peli = Kahdeksanpeli(MAALI)
    tila, edellinen = MAALI, MAALI
    for _ in range(siirtoja):
        vaihtoehdot = [s for _, s, _ in peli.seuraajat(tila)
                       if s != edellinen]
        edellinen, tila = tila, rng.choice(vaihtoehdot)
    return tila


# --- Reitti ruudukossa ---------------------------------------------------

Ruutu = tuple[int, int]          # (rivi, sarake)


# @alku ruudukko
class Ruudukkoreitti:
    """Robotti varaston ruudukossa. '#' on este, numero askeleen hinta."""

    def __init__(self, kartta: list[str]) -> None:
        self.kartta = kartta
        self.lahto = self._etsi("A")
        self.kohde = self._etsi("B")

    def _etsi(self, merkki: str) -> Ruutu:
        for r, rivi in enumerate(self.kartta):
            if merkki in rivi:
                return r, rivi.index(merkki)
        raise ValueError(f"kartassa ei ole merkkiä {merkki}")

    def alku(self) -> Ruutu:
        return self.lahto

    def on_maali(self, tila: Ruutu) -> bool:
        return tila == self.kohde

    def seuraajat(self, tila: Ruutu) -> Iterator[tuple[str, Ruutu, float]]:
        r, s = tila
        for nimi, (dr, ds) in (("pohjoinen", (-1, 0)), ("etelä", (1, 0)),
                               ("länsi", (0, -1)), ("itä", (0, 1))):
            ur, us = r + dr, s + ds
            if not (0 <= ur < len(self.kartta)
                    and 0 <= us < len(self.kartta[ur])):
                continue
            merkki = self.kartta[ur][us]
            if merkki == "#":
                continue
            hinta = float(merkki) if merkki.isdigit() else 1.0
            yield nimi, (ur, us), hinta

    def etaisyys(self, tila: Ruutu) -> float:
        """Manhattan-etäisyys kohteeseen: hyväksyttävä, kun hinta >= 1."""
        return float(abs(tila[0] - self.kohde[0])
                     + abs(tila[1] - self.kohde[1]))
# @loppu ruudukko
