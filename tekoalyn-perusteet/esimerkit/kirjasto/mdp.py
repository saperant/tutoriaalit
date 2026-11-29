"""Markovin päätösprosessit ruudukossa: arvo- ja politiikkaiteraatio
sekä Q-oppiminen."""

from __future__ import annotations

import random
from dataclasses import dataclass

Ruutu = tuple[int, int]
TOIMINNOT = ("pohjoinen", "itä", "etelä", "länsi")
_SUUNTA = {"pohjoinen": (-1, 0), "itä": (0, 1), "etelä": (1, 0),
           "länsi": (0, -1)}
NUOLI = {"pohjoinen": "^", "itä": ">", "etelä": "v", "länsi": "<"}


# @alku maailma
@dataclass
class Ruudukkomaailma:
    """Varastorobotin maailma.

    Kartan merkit: '#' seinä, '+' latausasema (palkkio +1, päätetila),
    '-' kuilu (palkkio -1, päätetila), '.' lattia. Jokaisesta askeleesta
    saa askelpalkkion (yleensä pienen negatiivisen). Robotti liikkuu
    aiottuun suuntaan todennäköisyydellä 1 - liukas ja luisuu muuten
    yhtä todennäköisesti jompaankumpaan sivusuuntaan. Seinään tai
    reunaan törmäävä robotti pysyy paikallaan."""

    kartta: list[str]
    askelpalkkio: float = -0.04
    liukas: float = 0.2
    alennus: float = 1.0

    def tilat(self) -> list[Ruutu]:
        return [(r, s) for r, rivi in enumerate(self.kartta)
                for s, merkki in enumerate(rivi) if merkki != "#"]

    def paate(self, tila: Ruutu) -> bool:
        return self.kartta[tila[0]][tila[1]] in "+-"

    def palkkio(self, tila: Ruutu) -> float:
        """Palkkio tilaan saavuttaessa."""
        merkki = self.kartta[tila[0]][tila[1]]
        return {"+": 1.0, "-": -1.0}.get(merkki, self.askelpalkkio)

    def siirry(self, tila: Ruutu, suunta: str) -> Ruutu:
        r, s = tila[0] + _SUUNTA[suunta][0], tila[1] + _SUUNTA[suunta][1]
        if (0 <= r < len(self.kartta) and 0 <= s < len(self.kartta[r])
                and self.kartta[r][s] != "#"):
            return r, s
        return tila

    def siirtymat(self, tila: Ruutu, toiminto: str
                  ) -> list[tuple[float, Ruutu]]:
        """Jakauma P(seuraava tila | tila, toiminto)."""
        i = TOIMINNOT.index(toiminto)
        sivut = (TOIMINNOT[(i - 1) % 4], TOIMINNOT[(i + 1) % 4])
        return [(1 - self.liukas, self.siirry(tila, toiminto)),
                (self.liukas / 2, self.siirry(tila, sivut[0])),
                (self.liukas / 2, self.siirry(tila, sivut[1]))]
# @loppu maailma


Arvot = dict[Ruutu, float]
Politiikka = dict[Ruutu, str]


# @alku q-arvo
def q_arvo(maailma: Ruudukkomaailma, arvot: Arvot, tila: Ruutu,
           toiminto: str) -> float:
    """Toiminnon odotettu tuotto: palkkio ja alennettu jatkoarvo."""
    return sum(p * (maailma.palkkio(seuraava)
                    + maailma.alennus * arvot[seuraava])
               for p, seuraava in maailma.siirtymat(tila, toiminto))
# @loppu q-arvo


# @alku arvoiteraatio
def arvoiteraatio(maailma: Ruudukkomaailma, tarkkuus: float = 1e-9,
                  kierroksia: int = 10_000
                  ) -> tuple[Arvot, list[float]]:
    """Toistaa Bellmanin päivitystä, kunnes arvot eivät enää muutu.

    Palauttaa arvot ja suurimman muutoksen jokaiselta kierrokselta."""
    arvot = {tila: 0.0 for tila in maailma.tilat()}
    muutokset = []
    for _ in range(kierroksia):
        uudet = {tila: 0.0 if maailma.paate(tila) else
                 max(q_arvo(maailma, arvot, tila, t) for t in TOIMINNOT)
                 for tila in arvot}
        muutos = max(abs(uudet[tila] - arvot[tila]) for tila in arvot)
        arvot = uudet
        muutokset.append(muutos)
        if muutos < tarkkuus:
            break
    return arvot, muutokset


def ahne_politiikka(maailma: Ruudukkomaailma, arvot: Arvot) -> Politiikka:
    """Jokaisessa tilassa toiminto, jonka odotettu tuotto on suurin."""
    return {tila: max(TOIMINNOT,
                      key=lambda t: q_arvo(maailma, arvot, tila, t))
            for tila in arvot if not maailma.paate(tila)}
# @loppu arvoiteraatio


# @alku politiikkaiteraatio
def arvioi(maailma: Ruudukkomaailma, politiikka: Politiikka,
           tarkkuus: float = 1e-9) -> Arvot:
    """Kiinteän politiikan arvot: sama päivitys ilman maksimia."""
    arvot = {tila: 0.0 for tila in maailma.tilat()}
    while True:
        uudet = {tila: 0.0 if maailma.paate(tila) else
                 q_arvo(maailma, arvot, tila, politiikka[tila])
                 for tila in arvot}
        muutos = max(abs(uudet[tila] - arvot[tila]) for tila in arvot)
        arvot = uudet
        if muutos < tarkkuus:
            return arvot


def politiikkaiteraatio(maailma: Ruudukkomaailma
                        ) -> tuple[Politiikka, Arvot, int]:
    """Vuorottelee politiikan arviointia ja parantamista.

    Palauttaa politiikan, sen arvot ja parannuskierrosten määrän."""
    politiikka = {tila: TOIMINNOT[0] for tila in maailma.tilat()
                  if not maailma.paate(tila)}
    kierros = 0
    while True:
        kierros += 1
        arvot = arvioi(maailma, politiikka)
        uusi = ahne_politiikka(maailma, arvot)
        # Vaihdetaan vain, jos uusi toiminto on aidosti parempi.
        muuttui = False
        for tila, toiminto in uusi.items():
            if (q_arvo(maailma, arvot, tila, toiminto)
                    > q_arvo(maailma, arvot, tila, politiikka[tila]) + 1e-12):
                politiikka[tila] = toiminto
                muuttui = True
        if not muuttui:
            return politiikka, arvot, kierros
# @loppu politiikkaiteraatio


# @alku ymparisto
class Ymparisto:
    """Sama maailma oppijan näkökulmasta: malli on piilossa, ja oppija
    näkee vain tilan, johon päätyi, ja saamansa palkkion."""

    def __init__(self, maailma: Ruudukkomaailma, alku: Ruutu,
                 rng: random.Random) -> None:
        self.maailma, self.alku, self.rng = maailma, alku, rng

    def askel(self, tila: Ruutu, toiminto: str) -> tuple[Ruutu, float, bool]:
        jakauma = self.maailma.siirtymat(tila, toiminto)
        arpa = self.rng.random()
        seuraava = jakauma[-1][1]
        for p, ehdokas in jakauma:
            arpa -= p
            if arpa < 0:
                seuraava = ehdokas
                break
        return (seuraava, self.maailma.palkkio(seuraava),
                self.maailma.paate(seuraava))
# @loppu ymparisto


# @alku q-oppiminen
def q_oppiminen(ymparisto: Ymparisto, jaksoja: int, rng: random.Random,
                oppimisnopeus: float = 0.1, epsilon: float = 0.1,
                epsilon_loppu: float | None = None, alennus: float = 1.0,
                askelraja: int = 200
                ) -> tuple[dict[tuple[Ruutu, str], float], list[float]]:
    """Q-oppiminen epsilon-ahneella tutkimisella.

    Jos epsilon_loppu on annettu, epsilon pienenee lineaarisesti siihen.
    Palauttaa Q-taulun ja jokaisen jakson kokonaispalkkion."""
    q = {(tila, t): 0.0 for tila in ymparisto.maailma.tilat()
         for t in TOIMINNOT}
    tuotot = []
    for jakso in range(jaksoja):
        eps = epsilon
        if epsilon_loppu is not None:
            eps += (epsilon_loppu - epsilon) * jakso / max(1, jaksoja - 1)
        tila, tuotto = ymparisto.alku, 0.0
        for _ in range(askelraja):
            if rng.random() < eps:
                toiminto = rng.choice(TOIMINNOT)          # tutkitaan
            else:
                toiminto = max(TOIMINNOT, key=lambda t: q[tila, t])
            seuraava, palkkio, loppu = ymparisto.askel(tila, toiminto)
            tavoite = palkkio if loppu else palkkio + alennus * max(
                q[seuraava, t] for t in TOIMINNOT)
            q[tila, toiminto] += oppimisnopeus * (tavoite - q[tila, toiminto])
            tila, tuotto = seuraava, tuotto + palkkio
            if loppu:
                break
        tuotot.append(tuotto)
    return q, tuotot
# @loppu q-oppiminen


def piirra(maailma: Ruudukkomaailma, politiikka: Politiikka) -> list[str]:
    """Politiikka nuolina kartan päällä."""
    rivit = []
    for r, rivi in enumerate(maailma.kartta):
        rivit.append(" ".join(
            NUOLI[politiikka[r, s]] if (r, s) in politiikka else merkki
            for s, merkki in enumerate(rivi)))
    return rivit
