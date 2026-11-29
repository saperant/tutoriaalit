"""Merkkitason kielimalli: pieni transformer, joka ennustaa seuraavan
merkin edellisten perusteella."""

import sys
from pathlib import Path

import numpy as np
import numpy.typing as npt

sys.path.insert(0, str(Path(__file__).resolve().parent.parent
                       / "04-pienverkko"))
from pienverkko import (  # noqa: E402
    Adam,
    Lineaarinen,
    Lohko,
    Tensori,
    kausaalimaski,
    kerrosnormalisointi,
    ristientropia,
)

Taulukko = npt.NDArray[np.float64]
Indeksit = npt.NDArray[np.intp]

KONTEKSTI = 32


# @alku aineisto
def lue_teksti() -> tuple[str, list[str]]:
    """Palauttaa tekstin ja sen merkistön aakkosjärjestyksessä."""
    teksti = (Path(__file__).resolve().parent / "teksti.txt").read_text(
        encoding="utf-8")
    return teksti, sorted(set(teksti))


def koodaa(teksti: str, merkisto: list[str]) -> Indeksit:
    """Merkkijono kokonaislukujonoksi: jokainen merkki on yksi token."""
    numero = {merkki: i for i, merkki in enumerate(merkisto)}
    return np.array([numero[m] for m in teksti], dtype=np.intp)
# @loppu aineisto


# @alku malli
class Kielimalli:
    """Upotukset, transformer-lohkot kausaalimaskilla ja lähtökerros,
    joka antaa logitin jokaiselle merkistön merkille."""

    def __init__(self, merkkeja: int, rng: np.random.Generator,
                 d: int = 32, lohkoja: int = 1) -> None:
        self.merkit = Tensori(rng.normal(0.0, 0.1, (merkkeja, d)))
        self.paikat = Tensori(rng.normal(0.0, 0.1, (KONTEKSTI, d)))
        self.lohkot = [Lohko(d, rng) for _ in range(lohkoja)]
        self.normi = [Tensori(np.ones(d)), Tensori(np.zeros(d))]
        self.ulos = Lineaarinen(d, merkkeja, rng, "xavier")
        self.ulos.w.arvo *= 0.1     # alussa lähes tasainen jakauma

    def __call__(self, jonot: Indeksit) -> Tensori:
        """jonot: (jonoja, pituus). Palauttaa logitit jokaisen paikan
        seuraavalle merkille: (jonoja, pituus, merkkeja)."""
        pituus = jonot.shape[1]
        x = self.merkit[jonot] + self.paikat[np.arange(pituus)]
        maski = kausaalimaski(pituus)
        for lohko in self.lohkot:
            x = lohko(x, maski)
        return self.ulos(kerrosnormalisointi(x, self.normi[0],
                                             self.normi[1]))

    def parametrit(self) -> list[Tensori]:
        p = [self.merkit, self.paikat, *self.normi, *self.ulos.parametrit()]
        for lohko in self.lohkot:
            p += lohko.parametrit()
        return p
# @loppu malli


# @alku havio
def havio(malli: Kielimalli, data: Indeksit) -> float:
    """Keskimääräinen ristientropia (natteina merkkiä kohti), kun
    data käydään läpi peräkkäisinä kontekstin mittaisina paloina."""
    alut = np.arange(0, len(data) - KONTEKSTI - 1, KONTEKSTI)
    jonot = np.stack([data[a:a + KONTEKSTI] for a in alut])
    kohteet = np.stack([data[a + 1:a + KONTEKSTI + 1] for a in alut])
    return float(ristientropia(malli(jonot), kohteet).arvo)
# @loppu havio


# @alku opetus
def opeta(malli: Kielimalli, optimoija: Adam, data: Indeksit,
          askelia: int, rng: np.random.Generator) -> list[float]:
    """Jokainen askel: satunnaiset tekstinpalat, jokaisessa paikassa
    ennustetaan seuraava merkki. Palauttaa erien häviöt."""
    haviot = []
    for _ in range(askelia):
        alut = rng.integers(0, len(data) - KONTEKSTI - 1, 32)
        jonot = np.stack([data[a:a + KONTEKSTI] for a in alut])
        kohteet = np.stack([data[a + 1:a + KONTEKSTI + 1] for a in alut])
        optimoija.nollaa()
        tulos = ristientropia(malli(jonot), kohteet)
        tulos.taaksepain()
        optimoija.paivita()
        haviot.append(float(tulos.arvo))
    return haviot
# @loppu opetus


# @alku naytteistys
def seuraavan_jakauma(malli: Kielimalli, alku: Indeksit,
                      lampotila: float = 1.0) -> Taulukko:
    """Todennäköisyydet seuraavalle merkille. Lämpötila jakaa logitit:
    alle yhden terävöittää jakaumaa, yli yhden tasoittaa."""
    logitit = malli(alku[None, -KONTEKSTI:]).arvo[0, -1] / lampotila
    e = np.exp(logitit - logitit.max())
    return np.asarray(e / e.sum())


def jatka(malli: Kielimalli, alku: Indeksit, pituus: int,
          lampotila: float, rng: np.random.Generator) -> Indeksit:
    """Tuottaa tekstiä merkki kerrallaan: arvotaan seuraava merkki
    mallin jakaumasta ja lisätään se jonon jatkoksi."""
    jono = list(alku)
    for _ in range(pituus):
        p = seuraavan_jakauma(malli, np.array(jono, dtype=np.intp),
                              lampotila)
        jono.append(int(rng.choice(len(p), p=p)))
    return np.array(jono, dtype=np.intp)
# @loppu naytteistys
