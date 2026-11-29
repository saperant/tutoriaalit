"""Rajoiteongelmat: peruuttava haku, eteenpäin tarkistus ja AC-3."""

from __future__ import annotations

import random
from collections import deque
from collections.abc import Callable
from dataclasses import dataclass, field

Arvoalueet = dict[str, set[int]]
Sijoitus = dict[str, int]


# @alku ongelma
@dataclass
class Rajoiteongelma:
    """Binäärinen rajoiteongelma.

    ehto(a, x, b, y) kertoo, sopivatko arvot x ja y yhtä aikaa
    naapurimuuttujille a ja b."""

    arvoalueet: Arvoalueet
    naapurit: dict[str, list[str]]
    ehto: Callable[[str, int, str, int], bool]
# @loppu ongelma


@dataclass
class Mittarit:
    sijoituksia: int = 0               # kokeillut arvot
    peruutuksia: int = 0               # umpikujat
    tarkistuksia: int = 0              # ehto-funktion kutsut
    jalki: list[tuple[str, int]] = field(default_factory=list)


# @alku ac3
def ac3(ongelma: Rajoiteongelma, alueet: Arvoalueet, mittarit: Mittarit,
        kaaret: deque[tuple[str, str]] | None = None) -> bool:
    """Tekee kaarista konsistentteja; False, jos jokin alue tyhjenee.

    Kaari (a, b) on konsistentti, kun jokaiselle a:n arvolle löytyy
    b:n alueesta jokin sopiva arvo."""
    jono = kaaret if kaaret is not None else deque(
        (a, b) for a in ongelma.naapurit for b in ongelma.naapurit[a])
    while jono:
        a, b = jono.popleft()
        poistettavat = set()
        for x in alueet[a]:
            mittarit.tarkistuksia += len(alueet[b])
            if not any(ongelma.ehto(a, x, b, y) for y in alueet[b]):
                poistettavat.add(x)
        if poistettavat:
            alueet[a] -= poistettavat
            if not alueet[a]:
                return False
            # a:n alue pieneni: sen muiden naapurien kaaret uudelleen.
            jono.extend((c, a) for c in ongelma.naapurit[a] if c != b)
    return True
# @loppu ac3


# @alku valinta
def ensimmainen(ongelma: Rajoiteongelma, alueet: Arvoalueet,
                sijoitus: Sijoitus) -> str:
    """Muuttujat annetussa järjestyksessä."""
    return next(m for m in alueet if m not in sijoitus)


def pienin_alue(ongelma: Rajoiteongelma, alueet: Arvoalueet,
                sijoitus: Sijoitus) -> str:
    """MRV: muuttuja, jolla on vähiten arvoja jäljellä; tasapelissä se,
    jolla on eniten sijoittamattomia naapureita."""
    vapaat = [m for m in alueet if m not in sijoitus]
    return min(vapaat, key=lambda m: (
        len(alueet[m]),
        -sum(1 for n in ongelma.naapurit[m] if n not in sijoitus)))
# @loppu valinta


# @alku peruutus
def ratkaise(ongelma: Rajoiteongelma, mittarit: Mittarit,
             valitse: Callable[[Rajoiteongelma, Arvoalueet, Sijoitus], str]
             = ensimmainen,
             paattely: str = "ei",
             vahiten_rajoittava: bool = False) -> Sijoitus | None:
    """Peruuttava haku. paattely on "ei", "eteenpain" tai "ac3"."""
    alueet = {m: set(arvot) for m, arvot in ongelma.arvoalueet.items()}
    if paattely == "ac3" and not ac3(ongelma, alueet, mittarit):
        return None
    return _hae(ongelma, alueet, {}, mittarit, valitse, paattely,
                vahiten_rajoittava)


def _hae(ongelma: Rajoiteongelma, alueet: Arvoalueet, sijoitus: Sijoitus,
         mittarit: Mittarit,
         valitse: Callable[[Rajoiteongelma, Arvoalueet, Sijoitus], str],
         paattely: str, vahiten_rajoittava: bool) -> Sijoitus | None:
    if len(sijoitus) == len(alueet):
        return dict(sijoitus)
    muuttuja = valitse(ongelma, alueet, sijoitus)
    arvot = sorted(alueet[muuttuja])
    if vahiten_rajoittava:
        # LCV: ensin arvo, joka poistaa naapureilta vähiten vaihtoehtoja.
        arvot.sort(key=lambda x: sum(
            1 for n in ongelma.naapurit[muuttuja] if n not in sijoitus
            for y in alueet[n] if not ongelma.ehto(muuttuja, x, n, y)))
    for arvo in arvot:
        mittarit.sijoituksia += 1
        mittarit.jalki.append((muuttuja, arvo))
        if not _sopii(ongelma, sijoitus, muuttuja, arvo, mittarit):
            continue
        uudet = {m: set(a) for m, a in alueet.items()}
        uudet[muuttuja] = {arvo}
        sijoitus[muuttuja] = arvo
        if _paattele(ongelma, uudet, sijoitus, muuttuja, mittarit, paattely):
            tulos = _hae(ongelma, uudet, sijoitus, mittarit, valitse,
                         paattely, vahiten_rajoittava)
            if tulos is not None:
                return tulos
        del sijoitus[muuttuja]
    mittarit.peruutuksia += 1
    return None
# @loppu peruutus


def _sopii(ongelma: Rajoiteongelma, sijoitus: Sijoitus, muuttuja: str,
           arvo: int, mittarit: Mittarit) -> bool:
    for naapuri in ongelma.naapurit[muuttuja]:
        if naapuri in sijoitus:
            mittarit.tarkistuksia += 1
            if not ongelma.ehto(muuttuja, arvo, naapuri, sijoitus[naapuri]):
                return False
    return True


# @alku paattely
def _paattele(ongelma: Rajoiteongelma, alueet: Arvoalueet,
              sijoitus: Sijoitus, muuttuja: str, mittarit: Mittarit,
              paattely: str) -> bool:
    if paattely == "ei":
        return True
    if paattely == "eteenpain":
        # Poistetaan sijoittamattomilta naapureilta ristiriitaiset arvot.
        arvo = sijoitus[muuttuja]
        for naapuri in ongelma.naapurit[muuttuja]:
            if naapuri in sijoitus:
                continue
            mittarit.tarkistuksia += len(alueet[naapuri])
            alueet[naapuri] = {y for y in alueet[naapuri]
                               if ongelma.ehto(muuttuja, arvo, naapuri, y)}
            if not alueet[naapuri]:
                return False
        return True
    # MAC: kaarikonsistenssi ylläpidetään jokaisen sijoituksen jälkeen.
    kaaret = deque((n, muuttuja) for n in ongelma.naapurit[muuttuja]
                   if n not in sijoitus)
    return ac3(ongelma, alueet, mittarit, kaaret)
# @loppu paattely


# @alku pienimmat-ristiriidat
def pienimmat_ristiriidat(ongelma: Rajoiteongelma, rng: random.Random,
                          askelia: int) -> tuple[Sijoitus | None, int]:
    """Paikallinen haku: korjataan ristiriitaista muuttujaa kerrallaan.

    Palauttaa ratkaisun (tai None) ja käytettyjen askelten määrän."""
    sijoitus = {m: rng.choice(sorted(arvot))
                for m, arvot in ongelma.arvoalueet.items()}

    def ristiriitoja(m: str, arvo: int) -> int:
        return sum(1 for n in ongelma.naapurit[m]
                   if not ongelma.ehto(m, arvo, n, sijoitus[n]))

    for askel in range(askelia):
        rikki = [m for m in sijoitus if ristiriitoja(m, sijoitus[m]) > 0]
        if not rikki:
            return sijoitus, askel
        m = rng.choice(rikki)
        arvot = sorted(ongelma.arvoalueet[m])
        pienin = min(ristiriitoja(m, x) for x in arvot)
        sijoitus[m] = rng.choice(
            [x for x in arvot if ristiriitoja(m, x) == pienin])
    return None, askelia
# @loppu pienimmat-ristiriidat


# --- Valmiit ongelmat ---------------------------------------------------

# @alku kartta
# Itämeren alueen maarajat. Venäjään kuuluu myös Kaliningradin alue,
# joten sillä on raja Liettuan ja Puolan kanssa.
RAJAT = [
    ("Norja", "Ruotsi"), ("Norja", "Suomi"), ("Norja", "Venäjä"),
    ("Ruotsi", "Suomi"), ("Suomi", "Venäjä"), ("Viro", "Venäjä"),
    ("Viro", "Latvia"), ("Latvia", "Venäjä"), ("Latvia", "Liettua"),
    ("Latvia", "Valko-Venäjä"), ("Liettua", "Valko-Venäjä"),
    ("Liettua", "Puola"), ("Liettua", "Venäjä"), ("Puola", "Venäjä"),
    ("Puola", "Valko-Venäjä"), ("Valko-Venäjä", "Venäjä"),
    ("Puola", "Saksa"), ("Saksa", "Tanska"),
]


def karttavaritys(vareja: int) -> Rajoiteongelma:
    """Naapurimaat eri värein."""
    naapurit: dict[str, list[str]] = {}
    for a, b in RAJAT:
        naapurit.setdefault(a, []).append(b)
        naapurit.setdefault(b, []).append(a)
    alueet = {maa: set(range(vareja)) for maa in sorted(naapurit)}
    return Rajoiteongelma(alueet, naapurit, lambda _a, x, _b, y: x != y)
# @loppu kartta


# @alku kuningattaret
def kuningattaret(n: int) -> Rajoiteongelma:
    """n kuningatarta n x n -laudalle: muuttuja on sarake, arvo rivi."""
    nimet = [f"s{i:02d}" for i in range(n)]
    naapurit = {a: [b for b in nimet if b != a] for a in nimet}

    def ehto(a: str, x: int, b: str, y: int) -> bool:
        etaisyys = abs(int(a[1:]) - int(b[1:]))
        return x != y and abs(x - y) != etaisyys

    return Rajoiteongelma({m: set(range(n)) for m in nimet}, naapurit, ehto)
# @loppu kuningattaret


# @alku sudoku
def sudoku(ruudukko: str) -> Rajoiteongelma:
    """81 merkkiä riveittäin; '.' on tyhjä. Muuttujat r1s1 ... r9s9."""
    nimet = [f"r{r}s{s}" for r in range(1, 10) for s in range(1, 10)]
    alueet = {}
    for nimi, merkki in zip(nimet, ruudukko, strict=True):
        alueet[nimi] = {int(merkki)} if merkki != "." else set(range(1, 10))

    def samassa(a: str, b: str) -> bool:
        ra, sa, rb, sb = int(a[1]), int(a[3]), int(b[1]), int(b[3])
        return (ra == rb or sa == sb
                or ((ra - 1) // 3 == (rb - 1) // 3
                    and (sa - 1) // 3 == (sb - 1) // 3))

    naapurit = {a: [b for b in nimet if b != a and samassa(a, b)]
                for a in nimet}
    return Rajoiteongelma(alueet, naapurit, lambda _a, x, _b, y: x != y)
# @loppu sudoku
