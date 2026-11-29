"""Bayes-verkot: tarkka päättely luettelemalla, otanta ja suodatus."""

from __future__ import annotations

import random
from dataclasses import dataclass, field

Havainnot = dict[str, bool]


# @alku verkko
@dataclass
class Verkko:
    """Bayes-verkko totuusarvoisille muuttujille.

    Muuttujat lisätään topologisessa järjestyksessä: vanhemmat ennen
    lapsia. Taulu kertoo P(muuttuja = tosi | vanhempien arvot)."""

    vanhemmat: dict[str, tuple[str, ...]] = field(default_factory=dict)
    taulut: dict[str, dict[tuple[bool, ...], float]] = field(
        default_factory=dict)

    def lisaa(self, nimi: str, vanhemmat: tuple[str, ...],
              taulu: dict[tuple[bool, ...], float]) -> None:
        assert all(v in self.vanhemmat for v in vanhemmat), "järjestys"
        assert len(taulu) == 2 ** len(vanhemmat), "taulun koko"
        self.vanhemmat[nimi] = vanhemmat
        self.taulut[nimi] = taulu

    def p(self, nimi: str, arvo: bool, tilanne: Havainnot) -> float:
        """P(nimi = arvo | vanhempien arvot tilanteessa)."""
        tosi = self.taulut[nimi][tuple(tilanne[v]
                                       for v in self.vanhemmat[nimi])]
        return tosi if arvo else 1.0 - tosi
# @loppu verkko


# @alku luettelo
def yhteis(verkko: Verkko, tilanne: Havainnot) -> float:
    """Täyden tilanteen todennäköisyys: ehdollisten tulo (ketjusääntö)."""
    tulo = 1.0
    for nimi in verkko.vanhemmat:
        tulo *= verkko.p(nimi, tilanne[nimi], tilanne)
    return tulo


def kysy(verkko: Verkko, kysytty: str, havainnot: Havainnot) -> float:
    """P(kysytty = tosi | havainnot) summaamalla piilomuuttujien yli."""
    piilossa = [n for n in verkko.vanhemmat
                if n != kysytty and n not in havainnot]
    summat = {True: 0.0, False: 0.0}
    for arvo in (True, False):
        for bitit in range(2 ** len(piilossa)):
            tilanne = dict(havainnot)
            tilanne[kysytty] = arvo
            for i, nimi in enumerate(piilossa):
                tilanne[nimi] = bool(bitit >> i & 1)
            summat[arvo] += yhteis(verkko, tilanne)
    return summat[True] / (summat[True] + summat[False])
# @loppu luettelo


# @alku otanta
def nayte(verkko: Verkko, rng: random.Random) -> Havainnot:
    """Arpoo täyden tilanteen verkon jakaumasta vanhemmista lapsiin."""
    tilanne: Havainnot = {}
    for nimi in verkko.vanhemmat:
        tilanne[nimi] = rng.random() < verkko.p(nimi, True, tilanne)
    return tilanne


def hylkaysotanta(verkko: Verkko, kysytty: str, havainnot: Havainnot,
                  n: int, rng: random.Random) -> tuple[float, int]:
    """Arvio ja käyttöön jääneiden näytteiden määrä."""
    osumia = kelpaa = 0
    for _ in range(n):
        tilanne = nayte(verkko, rng)
        if all(tilanne[k] == v for k, v in havainnot.items()):
            kelpaa += 1
            osumia += tilanne[kysytty]
    return (osumia / kelpaa if kelpaa else float("nan")), kelpaa


def painotettu_otanta(verkko: Verkko, kysytty: str, havainnot: Havainnot,
                      n: int, rng: random.Random) -> float:
    """Uskottavuuspainotus: havainnot kiinnitetään ja näyte painotetaan
    sillä todennäköisyydellä, jolla havainnot siinä syntyisivät."""
    painot = {True: 0.0, False: 0.0}
    for _ in range(n):
        tilanne: Havainnot = {}
        paino = 1.0
        for nimi in verkko.vanhemmat:
            if nimi in havainnot:
                tilanne[nimi] = havainnot[nimi]
                paino *= verkko.p(nimi, havainnot[nimi], tilanne)
            else:
                tilanne[nimi] = rng.random() < verkko.p(nimi, True, tilanne)
        painot[tilanne[kysytty]] += paino
    return painot[True] / (painot[True] + painot[False])
# @loppu otanta


# @alku suodatus
def suodata(alku: list[float], siirtyma: list[list[float]],
            havaintomalli: list[list[float]],
            havainnot: list[int]) -> list[list[float]]:
    """Piilo-Markov-mallin suodatus (eteenpäin-algoritmi).

    Palauttaa jokaisen havainnon jälkeen jakauman P(tila | havainnot
    tähän asti). siirtyma[i][j] = P(seuraava j | nyt i) ja
    havaintomalli[i][h] = P(havainto h | tila i)."""
    tiloja = len(alku)
    usko = list(alku)
    tulos = []
    for h in havainnot:
        # Ennuste: yksi askel siirtymämallin mukaan.
        ennuste = [sum(usko[i] * siirtyma[i][j] for i in range(tiloja))
                   for j in range(tiloja)]
        # Päivitys: painotetaan havainnon uskottavuudella ja normitetaan.
        painotettu = [ennuste[j] * havaintomalli[j][h]
                      for j in range(tiloja)]
        summa = sum(painotettu)
        usko = [p / summa for p in painotettu]
        tulos.append(usko)
    return tulos
# @loppu suodatus


# @alku palvelin
def palvelinverkko() -> Verkko:
    """Hidas palvelin: kaksi mahdollista syytä ja kolme havaintoa."""
    v = Verkko()
    v.lisaa("kuorma", (), {(): 0.10})        # kuormapiikki
    v.lisaa("levyvika", (), {(): 0.02})
    v.lisaa("hidas", ("kuorma", "levyvika"), {
        (True, True): 0.95, (True, False): 0.70,
        (False, True): 0.80, (False, False): 0.02})
    v.lisaa("halytys", ("hidas",), {(True,): 0.90, (False,): 0.01})
    v.lisaa("lokivirhe", ("levyvika",), {(True,): 0.85, (False,): 0.03})
    return v
# @loppu palvelin
