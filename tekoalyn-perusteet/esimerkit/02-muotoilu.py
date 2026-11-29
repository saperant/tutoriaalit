"""Ongelma tila-avaruutena: kahdeksan palan peli ja sokea haku."""

import sys
from collections import deque
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "kirjasto"))
from haku import (  # noqa: E402
    MAALI,
    Kahdeksanpeli,
    Lauta,
    leveyshaku,
    sekoita,
)


def piirra(tila: Lauta) -> str:
    rivit = [" ".join(str(p) if p else "." for p in tila[i:i + 3])
             for i in (0, 3, 6)]
    return "\n".join(rivit)


# @alku muotoilu
alku = sekoita(siirtoja=14, siemen=2)
peli = Kahdeksanpeli(alku)
print("alkutila:")
print(piirra(alku))
print("toiminnot ja seuraajatilat:")
for toiminto, tila, hinta in peli.seuraajat(alku):
    print(f"  {toiminto:6s} -> {''.join(map(str, tila))}  hinta {hinta:.0f}")
# @loppu muotoilu

# @alku ratkaisu
tulos = leveyshaku(peli)
assert tulos.polku is not None
print(f"lyhin ratkaisu: {len(tulos.polku)} siirtoa")
print(" ".join(tulos.polku))
# @loppu ratkaisu

# @alku kasvu
print("syvyys  laajennettu  muistissa")
for siirtoja, siemen in ((8, 1), (14, 2), (40, 5), (30, 4)):
    t = leveyshaku(Kahdeksanpeli(sekoita(siirtoja, siemen)))
    assert t.polku is not None
    print(f"{len(t.polku):6d}  {t.laajennettu:11d}  {t.muistissa:9d}")
# @loppu kasvu


# @alku avaruus
def koko_avaruus() -> tuple[int, int]:
    """Maalista saavutettavien tilojen määrä ja suurin etäisyys."""
    peli = Kahdeksanpeli(MAALI)
    etaisyys = {MAALI: 0}
    jono = deque([MAALI])
    while jono:
        tila = jono.popleft()
        for _, seuraava, _ in peli.seuraajat(tila):
            if seuraava not in etaisyys:
                etaisyys[seuraava] = etaisyys[tila] + 1
                jono.append(seuraava)
    return len(etaisyys), max(etaisyys.values())


tiloja, syvin = koko_avaruus()
print(f"tila-avaruus: {tiloja} tilaa, vaikein vaatii {syvin} siirtoa")
# @loppu avaruus
