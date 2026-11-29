"""Kirjaston pikatarkistus: jokaisesta moduulista yksi pieni ajo."""

import random

from bayes import kysy, palvelinverkko
from csp import Mittarit, karttavaritys, ratkaise
from haku import Kahdeksanpeli, a_tahti, manhattan, sekoita
from logiikka import lauseke, seuraa
from mdp import Ruudukkomaailma, arvoiteraatio
from pelit import Laskuri, Ristinolla, alfabeeta, uct_siirto

# @alku haku
lauta = sekoita(30, siemen=1)
print("haku:     A* ratkaisi kahdeksan palan pelin siirroin",
      int(a_tahti(Kahdeksanpeli(lauta), manhattan).hinta))
# @loppu haku

peli = Ristinolla()
print("pelit:    ristinollan arvo",
      f"{alfabeeta(peli, peli.alku(), Laskuri()):+.0f},",
      "UCT avaa ruutuun", uct_siirto(peli, peli.alku(), 2000,
                                      random.Random(1)))

varitys = ratkaise(karttavaritys(4), Mittarit())
assert varitys is not None
print("csp:      kartta värittyi", len(set(varitys.values())), "värillä")

kanta = [lauseke("-sataa", "märkä"), lauseke("sataa")]
print("logiikka: märkä seuraa kannasta:", seuraa(kanta, "märkä"))

print("bayes:    P(levyvika | hälytys) =",
      f"{kysy(palvelinverkko(), 'levyvika', {'halytys': True}):.3f}")

arvot, _ = arvoiteraatio(Ruudukkomaailma(["..+", ".#-"]))
print(f"mdp:      alkuruudun arvo {arvot[1, 0]:.3f}")
