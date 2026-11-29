"""Syvä verkko kolmella tavalla: sellaisenaan, kerrosnormalisoinnilla
ja jäännöskytkennöillä.

Kaikissa on sama määrä kerroksia ja sama opetus. Mitataan, kuinka
suuri gradientti ensimmäiseen kerrokseen pääsee, kuinka paljon pieni
syötteen muutos kasvaa verkon läpi kulkiessaan ja oppiiko verkko."""

import sys
from pathlib import Path

import numpy as np
import numpy.typing as npt

sys.path.insert(0, str(Path(__file__).resolve().parent / "04-pienverkko"))
from aineistot import jaa, numerot  # noqa: E402
from pienverkko import (  # noqa: E402
    SGD,
    Lineaarinen,
    Tensori,
    erat,
    kerrosnormalisointi,
    osuvuus,
    ristientropia,
)

Taulukko = npt.NDArray[np.float64]

LEVEYS = 32


# @alku verkko
class SyvaVerkko:
    """Syöttökerros, joukko samanlevyisiä piilokerroksia ja lähtökerros."""

    def __init__(self, syvyys: int, normalisointi: bool, jaannos: bool,
                 rng: np.random.Generator) -> None:
        self.sisaan = Lineaarinen(64, LEVEYS, rng, "xavier")
        self.piilo = [Lineaarinen(LEVEYS, LEVEYS, rng, "xavier")
                      for _ in range(syvyys)]
        self.ulos = Lineaarinen(LEVEYS, 10, rng, "xavier")
        self.kertoimet = [Tensori(np.ones(LEVEYS)) for _ in range(syvyys)]
        self.siirrot = [Tensori(np.zeros(LEVEYS)) for _ in range(syvyys)]
        self.normalisointi = normalisointi
        self.jaannos = jaannos

    def piilotilat(self, x: Taulukko) -> list[Tensori]:
        """Esitys syöttökerroksen ja jokaisen piilokerroksen jälkeen."""
        h = self.sisaan(Tensori(x)).tanh()
        tilat = [h]
        for kerros, kerroin, siirto in zip(self.piilo, self.kertoimet,
                                           self.siirrot, strict=True):
            sisaan = h
            if self.normalisointi:
                sisaan = kerrosnormalisointi(sisaan, kerroin, siirto)
            f = kerros(sisaan).tanh()
            # Jäännöskytkentä: kerros oppii muutoksen, ei koko kuvausta.
            h = h + f if self.jaannos else f
            tilat.append(h)
        return tilat

    def __call__(self, x: Taulukko) -> Tensori:
        return self.ulos(self.piilotilat(x)[-1])

    def parametrit(self) -> list[Tensori]:
        p = self.sisaan.parametrit() + self.ulos.parametrit()
        for kerros in self.piilo:
            p += kerros.parametrit()
        if self.normalisointi:
            p += self.kertoimet + self.siirrot
        return p
# @loppu verkko


# @alku hairio
def hairion_kasvu(verkko: SyvaVerkko, x: Taulukko) -> list[float]:
    """Syötettä muutetaan hyvin vähän ja mitataan esitysten suhteellinen
    ero jokaisen kerroksen jälkeen. Tulos on suhteessa ensimmäiseen
    kerrokseen: yli 1 tarkoittaa, että verkko suurentaa eroa."""
    rng = np.random.default_rng(9)
    muutettu = x + 1e-4 * rng.normal(size=x.shape)
    erot = [float(np.linalg.norm(a.arvo - b.arvo) / np.linalg.norm(a.arvo))
            for a, b in zip(verkko.piilotilat(x),
                            verkko.piilotilat(muutettu), strict=True)]
    return [ero / erot[0] for ero in erot]
# @loppu hairio


# @alku koe
def koe(syvyys: int, normalisointi: bool, jaannos: bool,
        epookit: int = 5, askel: float = 0.005
        ) -> tuple[float, float, list[float], float]:
    """Palauttaa ensimmäisen kerroksen gradientin normin ja häiriön
    kasvun verkon läpi ennen opetusta sekä opetushäviön epookeittain ja
    testiosuvuuden."""
    x, y = numerot()
    opetus, testi = jaa(len(y), 0.75, np.random.default_rng(0))
    verkko = SyvaVerkko(syvyys, normalisointi, jaannos,
                        np.random.default_rng(1))
    kasvu = hairion_kasvu(verkko, x[opetus[:200]])[-1]
    optimoija = SGD(verkko.parametrit(), askel=askel, momentti=0.9)
    optimoija.nollaa()
    ristientropia(verkko(x[opetus]), y[opetus]).taaksepain()
    alussa = float(np.linalg.norm(verkko.sisaan.w.grad))
    rng = np.random.default_rng(2)
    kayra = []
    for _ in range(epookit):
        for i in erat(len(opetus), 32, rng):
            optimoija.nollaa()
            ristientropia(verkko(x[opetus[i]]), y[opetus[i]]).taaksepain()
            optimoija.paivita()
        kayra.append(float(ristientropia(verkko(x[opetus]),
                                         y[opetus]).arvo))
    return alussa, kasvu, kayra, osuvuus(verkko(x[testi]), y[testi])
# @loppu koe


def main() -> None:
    print("kerroksia  rakenne          gradientti  häiriön kasvu  "
          "häviö   osuvuus")
    for syvyys in (3, 30):
        for nimi, normalisointi, jaannos in (
                ("sellaisenaan", False, False),
                ("normalisointi", True, False),
                ("jäännöskytkentä", False, True),
                ("molemmat", True, True)):
            alussa, kasvu, kayra, tarkkuus = koe(syvyys, normalisointi,
                                                 jaannos)
            # Verkko, joka ei opi, jää arvauksen tasolle (ln 10 = 2.30),
            # ja sen tarkat luvut ovat sattumaa.
            havio = f"{kayra[-1]:.2f}" if kayra[-1] < 2.0 else "yli 2"
            osuus = f"{tarkkuus:.2f}" if tarkkuus > 0.2 else "alle 0.2"
            print(f"{syvyys:>9}  {nimi:<15}  {alussa:>10.0e}  "
                  f"{kasvu:>13.1f}  {havio:>5}  {osuus:>8}")
    print()
    # @alku pieniaskel
    _, _, kayra, tarkkuus = koe(30, True, False, epookit=15, askel=0.0002)
    print("30 kerrosta, normalisointi, askel 0.0002 ja 15 epookkia:")
    print("  häviö alle 1.6:", "kyllä" if kayra[-1] < 1.6 else "ei")
    print("  osuvuus yli 0.5:", "kyllä" if tarkkuus > 0.5 else "ei")
    # @loppu pieniaskel


if __name__ == "__main__":
    main()
