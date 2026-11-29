"""Opettaa merkkitason kielimallin pienellä tekstillä ja tuottaa
sillä uutta tekstiä eri lämpötiloilla. Lopuksi opetusta jatketaan,
kunnes malli osaa opetustekstinsä ulkoa."""

import numpy as np
import numpy.typing as npt
from kielimalli import (
    Kielimalli,
    havio,
    jatka,
    koodaa,
    lue_teksti,
    opeta,
    seuraavan_jakauma,
)
from pienverkko import Adam

Indeksit = npt.NDArray[np.intp]


# @alku vertailu
def bigrammin_havio(opetus: Indeksit, testi: Indeksit,
                    merkkeja: int) -> float:
    """Vertailumalli: seuraava merkki ennustetaan pelkästä edellisestä
    merkistä, todennäköisyydet lasketaan esiintymiskerroista."""
    laskuri = np.ones((merkkeja, merkkeja))          # +1: ei nollia
    np.add.at(laskuri, (opetus[:-1], opetus[1:]), 1.0)
    p = laskuri / laskuri.sum(axis=1, keepdims=True)
    return float(-np.log(p[testi[:-1], testi[1:]]).mean())
# @loppu vertailu


# @alku ulkoa
def pisin_lainaus(tuotettu: str, opetusteksti: str) -> int:
    """Pisimmän sellaisen tuotetun tekstin pätkän pituus, joka löytyy
    opetustekstistä merkilleen samana."""
    pisin = 0
    for alku in range(len(tuotettu)):
        while (alku + pisin < len(tuotettu)
               and tuotettu[alku:alku + pisin + 1] in opetusteksti):
            pisin += 1
    return pisin
# @loppu ulkoa


class Koe:
    """Aineisto, malli ja opetuksen tila. Sama olio palvelee tätä
    ohjelmaa ja kuvien piirtoa."""

    def __init__(self) -> None:
        self.teksti, self.merkisto = lue_teksti()
        data = koodaa(self.teksti, self.merkisto)
        raja = int(0.9 * len(data))
        self.opetus, self.validointi = data[:raja], data[raja:]
        self.malli = Kielimalli(len(self.merkisto),
                                np.random.default_rng(1))
        self.optimoija = Adam(self.malli.parametrit(), askel=0.003,
                              vaimennus=0.01)
        self.rng = np.random.default_rng(2)

    def opeta(self, askelia: int) -> list[float]:
        return opeta(self.malli, self.optimoija, self.opetus, askelia,
                     self.rng)

    def haviot(self) -> tuple[float, float]:
        return (havio(self.malli, self.opetus),
                havio(self.malli, self.validointi))

    def tuota(self, lampotila: float, pituus: int = 60) -> str:
        jono = jatka(self.malli, koodaa("aamulla ", self.merkisto), pituus,
                     lampotila, np.random.default_rng(7))
        return "".join(self.merkisto[i] for i in jono).replace("\n", " ")


def main() -> None:
    koe = Koe()
    merkkeja = len(koe.merkisto)
    maara = sum(p.arvo.size for p in koe.malli.parametrit())
    print(f"merkkejä {len(koe.teksti)}, merkistö {merkkeja},"
          f" parametreja {maara}")
    print(f"häviö ennen opetusta {koe.haviot()[0]:.2f}"
          f" (tasainen arvaus: ln {merkkeja} = {np.log(merkkeja):.2f})")
    bigrammi = bigrammin_havio(koe.opetus, koe.validointi, merkkeja)
    print(f"bigrammimalli: validointi {bigrammi:.2f}")
    print()
    koe.opeta(300)
    opetus, validointi = koe.haviot()
    print(f"300 askelta: opetus {opetus:.1f}, validointi {validointi:.1f}")
    alku = koodaa("aurinko nou", koe.merkisto)
    p = seuraavan_jakauma(koe.malli, alku)
    paras = int(np.argmax(p))
    print(f"todennäköisin merkki tekstin 'aurinko nou' jälkeen:"
          f" '{koe.merkisto[paras]}'")
    lainaus = 0
    for lampotila in (0.3, 0.8, 1.5):
        tuotettu = koe.tuota(lampotila)
        print(f"lämpötila {lampotila}: {tuotettu}")
        if lampotila == 0.3:
            lainaus = pisin_lainaus(tuotettu, koe.teksti)
    print()
    koe.opeta(900)
    opetus, validointi = koe.haviot()
    print(f"1200 askelta: opetus {opetus:.1f}, validointi {validointi:.1f}")
    tuotettu = koe.tuota(0.3)
    print(f"lämpötila 0.3: {tuotettu}")
    print(f"pisin opetustekstistä löytyvä pätkä: 300 askeleen jälkeen"
          f" {lainaus} merkkiä,")
    print(f"  1200 askeleen jälkeen "
          f"{pisin_lainaus(tuotettu, koe.teksti)} merkkiä")


if __name__ == "__main__":
    main()
