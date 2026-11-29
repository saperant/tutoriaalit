"""Kahden pelaajan nollasummapelit: minimax, alfa–beeta ja puuhaku (UCT)."""

from __future__ import annotations

import math
import random
from collections.abc import Callable, Hashable, Sequence
from dataclasses import dataclass, field
from typing import Protocol


# @alku peli
class Peli[T: Hashable](Protocol):
    """Vuoropohjainen peli. Arvo on aina pelaajan +1 (MAX) näkökulmasta."""

    def alku(self) -> T: ...

    def vuoro(self, tila: T) -> int:
        """+1 tai -1: kumpi pelaaja siirtää."""
        ...

    def siirrot(self, tila: T) -> Sequence[int]: ...

    def tee(self, tila: T, siirto: int) -> T: ...

    def tulos(self, tila: T) -> float | None:
        """Lopputulos (+1, 0 tai -1) tai None, jos peli on kesken."""
        ...
# @loppu peli


@dataclass
class Laskuri:
    solmuja: int = 0


# @alku minimax
def minimax[T: Hashable](peli: Peli[T], tila: T, laskuri: Laskuri) -> float:
    """Tilan arvo, kun molemmat pelaavat parhaalla tavalla."""
    laskuri.solmuja += 1
    loppu = peli.tulos(tila)
    if loppu is not None:
        return loppu
    arvot = [minimax(peli, peli.tee(tila, s), laskuri)
             for s in peli.siirrot(tila)]
    return max(arvot) if peli.vuoro(tila) == 1 else min(arvot)
# @loppu minimax


# @alku alfabeeta
def alfabeeta[T: Hashable](
        peli: Peli[T], tila: T, laskuri: Laskuri,
        syvyys: int = 99,
        arvio: Callable[[T], float] | None = None,
        jarjesta: Callable[[T, Sequence[int]], Sequence[int]] | None = None,
        alfa: float = -math.inf, beeta: float = math.inf) -> float:
    """Minimax-arvo karsien haarat, jotka eivät voi vaikuttaa tulokseen.

    alfa on paras arvo, jonka MAX on jo varmistanut polun varrella, ja
    beeta paras, jonka MIN on varmistanut. Kun alfa >= beeta, vastustaja
    ei päästä peliä tähän solmuun, joten loput siirrot jätetään tutkimatta.
    """
    laskuri.solmuja += 1
    loppu = peli.tulos(tila)
    if loppu is not None:
        return loppu
    if syvyys == 0:
        assert arvio is not None, "syvyysraja vaatii arviointifunktion"
        return arvio(tila)
    siirrot = peli.siirrot(tila)
    if jarjesta is not None:
        siirrot = jarjesta(tila, siirrot)
    if peli.vuoro(tila) == 1:
        paras = -math.inf
        for s in siirrot:
            paras = max(paras, alfabeeta(peli, peli.tee(tila, s), laskuri,
                                         syvyys - 1, arvio, jarjesta,
                                         alfa, beeta))
            alfa = max(alfa, paras)
            if alfa >= beeta:
                break                    # beeta-katkaisu
        return paras
    paras = math.inf
    for s in siirrot:
        paras = min(paras, alfabeeta(peli, peli.tee(tila, s), laskuri,
                                     syvyys - 1, arvio, jarjesta,
                                     alfa, beeta))
        beeta = min(beeta, paras)
        if alfa >= beeta:
            break                        # alfa-katkaisu
    return paras
# @loppu alfabeeta


# @alku paras-siirto
def paras_siirto[T: Hashable](
        peli: Peli[T], tila: T, syvyys: int,
        arvio: Callable[[T], float] | None = None,
        jarjesta: Callable[[T, Sequence[int]], Sequence[int]] | None = None,
        laskuri: Laskuri | None = None) -> int:
    """Valitsee siirron alfa–beeta-haulla; tasapelissä ensimmäinen."""
    laskuri = laskuri or Laskuri()
    merkki = peli.vuoro(tila)
    siirrot = peli.siirrot(tila)
    if jarjesta is not None:
        siirrot = jarjesta(tila, siirrot)
    paras, paras_arvo = siirrot[0], -math.inf
    for s in siirrot:
        arvo = merkki * alfabeeta(peli, peli.tee(tila, s), laskuri,
                                  syvyys - 1, arvio, jarjesta)
        if arvo > paras_arvo:
            paras, paras_arvo = s, arvo
    return paras
# @loppu paras-siirto


# --- Ristinolla ------------------------------------------------------------

RistinollaTila = tuple[int, ...]         # 9 ruutua: +1, -1 tai 0
_RIVIT = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8),
          (0, 4, 8), (2, 4, 6))


# @alku ristinolla
class Ristinolla:
    def alku(self) -> RistinollaTila:
        return (0,) * 9

    def vuoro(self, tila: RistinollaTila) -> int:
        return 1 if sum(tila) == 0 else -1

    def siirrot(self, tila: RistinollaTila) -> Sequence[int]:
        return [i for i, merkki in enumerate(tila) if merkki == 0]

    def tee(self, tila: RistinollaTila, siirto: int) -> RistinollaTila:
        uusi = list(tila)
        uusi[siirto] = self.vuoro(tila)
        return tuple(uusi)

    def tulos(self, tila: RistinollaTila) -> float | None:
        for a, b, c in _RIVIT:
            if tila[a] != 0 and tila[a] == tila[b] == tila[c]:
                return float(tila[a])
        return 0.0 if 0 not in tila else None
# @loppu ristinolla


# --- Neljän suora pienellä laudalla -----------------------------------------

SARAKKEITA, RIVEJA = 5, 4
# Tila: sarakkeet alhaalta ylös (+1/-1) ja viimeisin siirto (sarake) tai -1.
NeljaTila = tuple[tuple[tuple[int, ...], ...], int]
_SUUNNAT = ((1, 0), (0, 1), (1, 1), (1, -1))


def _ruutu(sarakkeet: tuple[tuple[int, ...], ...], s: int, r: int) -> int:
    if 0 <= s < SARAKKEITA and 0 <= r < len(sarakkeet[s]):
        return sarakkeet[s][r]
    return 0


# @alku nelja
class NeljanSuora:
    """Neljän suora 5 x 4 -laudalla: nappula putoaa sarakkeen pohjalle."""

    def alku(self) -> NeljaTila:
        return ((),) * SARAKKEITA, -1

    def vuoro(self, tila: NeljaTila) -> int:
        nappuloita = sum(len(s) for s in tila[0])
        return 1 if nappuloita % 2 == 0 else -1

    def siirrot(self, tila: NeljaTila) -> Sequence[int]:
        return [s for s in range(SARAKKEITA) if len(tila[0][s]) < RIVEJA]

    def tee(self, tila: NeljaTila, siirto: int) -> NeljaTila:
        sarakkeet = list(tila[0])
        sarakkeet[siirto] = (*sarakkeet[siirto], self.vuoro(tila))
        return tuple(sarakkeet), siirto

    def tulos(self, tila: NeljaTila) -> float | None:
        sarakkeet, viime = tila
        if viime >= 0:
            # Voitto voi syntyä vain viimeksi pudotetun nappulan kautta.
            r = len(sarakkeet[viime]) - 1
            kuka = sarakkeet[viime][r]
            for ds, dr in _SUUNNAT:
                pituus = 1
                for suunta in (1, -1):
                    s, k = viime + suunta * ds, r + suunta * dr
                    while _ruutu(sarakkeet, s, k) == kuka:
                        pituus += 1
                        s, k = s + suunta * ds, k + suunta * dr
                if pituus >= 4:
                    return float(kuka)
        if all(len(s) == RIVEJA for s in sarakkeet):
            return 0.0
        return None
# @loppu nelja


def _ikkunat() -> list[list[tuple[int, int]]]:
    """Kaikki neljän ruudun suorat laudalla."""
    ikkunat = []
    for s in range(SARAKKEITA):
        for r in range(RIVEJA):
            for ds, dr in _SUUNNAT:
                ruudut = [(s + i * ds, r + i * dr) for i in range(4)]
                if all(0 <= a < SARAKKEITA and 0 <= b < RIVEJA
                       for a, b in ruudut):
                    ikkunat.append(ruudut)
    return ikkunat


IKKUNAT = _ikkunat()


# @alku arvio
def nelja_arvio(tila: NeljaTila) -> float:
    """Arvio väliltä (-1, 1): avoimet kahden ja kolmen suorat.

    Suora on avoin, jos siinä on vain yhden pelaajan nappuloita. Kolme
    nappulaa neljästä painaa enemmän kuin kaksi."""
    sarakkeet = tila[0]
    pisteet = 0
    for ikkuna in IKKUNAT:
        arvot = [_ruutu(sarakkeet, s, r) for s, r in ikkuna]
        omia, vastustajan = arvot.count(1), arvot.count(-1)
        if vastustajan == 0:
            pisteet += (0, 0, 2, 9, 0)[omia]
        elif omia == 0:
            pisteet -= (0, 0, 2, 9, 0)[vastustajan]
    return math.tanh(pisteet / 20)
# @loppu arvio


def keskelta(_tila: NeljaTila, siirrot: Sequence[int]) -> Sequence[int]:
    """Siirtojärjestys: keskisarakkeet ensin."""
    return sorted(siirrot, key=lambda s: abs(s - SARAKKEITA // 2))


def reunoilta(_tila: NeljaTila, siirrot: Sequence[int]) -> Sequence[int]:
    """Huono järjestys vertailua varten: reunasarakkeet ensin."""
    return sorted(siirrot, key=lambda s: -abs(s - SARAKKEITA // 2))


# --- Monte Carlo -puuhaku (UCT) -----------------------------------------

# @alku solmu
@dataclass
class Solmu[T]:
    tila: T
    vanhempi: Solmu[T] | None = None
    siirto: int = -1                     # siirto, jolla tähän tultiin
    lapset: list[Solmu[T]] = field(default_factory=list)
    kokeilematta: list[int] = field(default_factory=list)
    kaynteja: int = 0
    voittoja: float = 0.0   # tähän solmuun siirtäneen pelaajan näkökulmasta

    def ucb(self, c: float) -> float:
        """UCB1: keskiarvo + tutkimislisä, joka pienenee käyntien myötä."""
        assert self.vanhempi is not None
        return (self.voittoja / self.kaynteja
                + c * math.sqrt(math.log(self.vanhempi.kaynteja)
                                / self.kaynteja))
# @loppu solmu


# @alku uct
def uct[T: Hashable](peli: Peli[T], tila: T, kierroksia: int,
                     rng: random.Random, c: float = 1.4) -> Solmu[T]:
    """Rakentaa hakupuun ja palauttaa juuren; lapsissa on käyntimäärät."""
    juuri: Solmu[T] = Solmu(tila, kokeilematta=list(peli.siirrot(tila)))
    for _ in range(kierroksia):
        solmu = juuri
        # 1. Valinta: laskeudutaan UCB1:n mukaan, kunnes löytyy solmu,
        #    jolla on kokeilemattomia siirtoja tai peli on päättynyt.
        while not solmu.kokeilematta and solmu.lapset:
            solmu = max(solmu.lapset, key=lambda lapsi: lapsi.ucb(c))
        # 2. Laajennus: lisätään yksi uusi lapsi.
        if solmu.kokeilematta:
            siirto = solmu.kokeilematta.pop(
                rng.randrange(len(solmu.kokeilematta)))
            uusi = peli.tee(solmu.tila, siirto)
            lapsi = Solmu(uusi, solmu, siirto)
            if peli.tulos(uusi) is None:
                lapsi.kokeilematta = list(peli.siirrot(uusi))
            solmu.lapset.append(lapsi)
            solmu = lapsi
        # 3. Simulointi: pelataan satunnaisilla siirroilla loppuun.
        nyt = solmu.tila
        while (loppu := peli.tulos(nyt)) is None:
            nyt = peli.tee(nyt, rng.choice(peli.siirrot(nyt)))
        # 4. Päivitys: tulos kirjataan polun jokaiseen solmuun sen
        #    pelaajan näkökulmasta, joka siirsi solmuun.
        kulkija: Solmu[T] | None = solmu
        while kulkija is not None:
            kulkija.kaynteja += 1
            if kulkija.vanhempi is not None:
                siirtaja = peli.vuoro(kulkija.vanhempi.tila)
                kulkija.voittoja += (1 + siirtaja * loppu) / 2
            kulkija = kulkija.vanhempi
    return juuri


def uct_siirto[T: Hashable](peli: Peli[T], tila: T, kierroksia: int,
                            rng: random.Random, c: float = 1.4) -> int:
    """Valitsee eniten käydyn siirron: se on arvioista luotettavin."""
    juuri = uct(peli, tila, kierroksia, rng, c)
    return max(juuri.lapset, key=lambda lapsi: lapsi.kaynteja).siirto
# @loppu uct


def pelaa[T: Hashable](peli: Peli[T],
                       pelaajat: dict[int, Callable[[T], int]]) -> float:
    """Pelaa yhden pelin; palauttaa tuloksen MAXin näkökulmasta."""
    tila = peli.alku()
    while (loppu := peli.tulos(tila)) is None:
        tila = peli.tee(tila, pelaajat[peli.vuoro(tila)](tila))
    return loppu
