"""Heuristiikan laatu ratkaisee: kahdeksan palan peli A*-haulla."""

import sys
from collections import deque
from collections.abc import Callable
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "kirjasto"))
from haku import (  # noqa: E402
    MAALI,
    Kahdeksanpeli,
    Lauta,
    a_tahti,
    ida_tahti,
    manhattan,
    sekoita,
    tasahintainen,
    vaarin,
)

TAPAUKSET = ((8, 1), (14, 2), (40, 5), (30, 4))

# @alku vertailu
print("syvyys   h=0    h1     h2   (laajennetut solmut)")
for siirtoja, siemen in TAPAUKSET:
    peli = Kahdeksanpeli(sekoita(siirtoja, siemen))
    nolla = tasahintainen(peli)
    h1 = a_tahti(peli, vaarin)
    h2 = a_tahti(peli, manhattan)
    assert nolla.hinta == h1.hinta == h2.hinta   # kaikki optimaalisia
    print(f"{nolla.hinta:6.0f} {nolla.laajennettu:6d} {h1.laajennettu:6d}"
          f" {h2.laajennettu:6d}")
# @loppu vertailu


# @alku etaisyydet
def etaisyydet() -> dict[Lauta, int]:
    """Todellinen etäisyys maaliin jokaisesta tilasta. Yksi leveyshaku
    maalista riittää, koska jokaisen siirron voi perua."""
    peli = Kahdeksanpeli(MAALI)
    matka = {MAALI: 0}
    jono = deque([MAALI])
    while jono:
        tila = jono.popleft()
        for _, seuraava, _ in peli.seuraajat(tila):
            if seuraava not in matka:
                matka[seuraava] = matka[tila] + 1
                jono.append(seuraava)
    return matka


TODELLINEN = etaisyydet()
# @loppu etaisyydet


# @alku ehdot
def tarkista(nimi: str, h: Callable[[Lauta], float]) -> None:
    """Hyväksyttävyys ja johdonmukaisuus jokaisessa tilassa."""
    peli = Kahdeksanpeli(MAALI)
    yliarvioita = rikkeita = 0
    for tila, matka in TODELLINEN.items():
        arvio = h(tila)
        if arvio > matka:
            yliarvioita += 1
        for _, seuraava, askel in peli.seuraajat(tila):
            if arvio > askel + h(seuraava):
                rikkeita += 1
    print(f"{nimi}: yliarvioi {yliarvioita} tilassa,"
          f" johdonmukaisuusrikkeitä {rikkeita}")


def tupla(tila: Lauta) -> float:
    return 2 * manhattan(tila)


print(f"tiloja {len(TODELLINEN)}")
tarkista("h1 (väärät palat)", vaarin)
tarkista("h2 (Manhattan)", manhattan)
tarkista("2 x h2", tupla)
# @loppu ehdot

# @alku painotettu
print("paino  hinta  laajennettu")
peli = Kahdeksanpeli(sekoita(30, 4))
for paino in (1.0, 1.5, 2.0, 5.0):
    t = a_tahti(peli, manhattan, paino)
    print(f"{paino:5.1f} {t.hinta:6.0f} {t.laajennettu:12d}")
# @loppu painotettu

# @alku muisti
print("haku   hinta  laajennettu  muistissa")
for nimi, t in (("A*", a_tahti(peli, manhattan)),
                ("IDA*", ida_tahti(peli, manhattan))):
    print(f"{nimi:5s} {t.hinta:6.0f} {t.laajennettu:12d} {t.muistissa:10d}")
# @loppu muisti
