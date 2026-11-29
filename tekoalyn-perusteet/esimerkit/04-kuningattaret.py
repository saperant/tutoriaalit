"""Paikallinen haku: kahdeksan kuningatarta mäenkiipeilyllä ja
simuloidulla jäähdytyksellä."""

import math
import random

N = 8
Tila = list[int]                 # tila[sarake] = kuningattaren rivi


# @alku energia
def uhkia(tila: Tila) -> int:
    """Toisiaan uhkaavien kuningatarparien määrä (0 = ratkaisu)."""
    return sum(1 for a in range(N) for b in range(a + 1, N)
               if tila[a] == tila[b] or abs(tila[a] - tila[b]) == b - a)
# @loppu energia


# @alku kiipeily
def kiipea(tila: Tila, rng: random.Random, sivuaskelia: int = 0
           ) -> tuple[Tila, int]:
    """Jyrkin lasku: siirretään yhtä kuningatarta sarakkeessaan sinne,
    missä uhkia jää vähiten. Palauttaa lopputilan ja askelten määrän.

    sivuaskelia sallii siirtymän yhtä hyvään tilaan (tasangon ylitys)."""
    askelia = sivuja = 0
    while True:
        nyt = uhkia(tila)
        if nyt == 0:
            return tila, askelia
        parhaat: list[tuple[int, int]] = []
        paras = math.inf
        for sarake in range(N):
            for rivi in range(N):
                if rivi == tila[sarake]:
                    continue
                naapuri = tila[:sarake] + [rivi] + tila[sarake + 1:]
                arvo = uhkia(naapuri)
                if arvo < paras:
                    paras, parhaat = arvo, [(sarake, rivi)]
                elif arvo == paras:
                    parhaat.append((sarake, rivi))
        if paras > nyt or (paras == nyt and sivuja >= sivuaskelia):
            return tila, askelia         # paikallinen minimi tai tasanko
        sivuja = sivuja + 1 if paras == nyt else 0
        sarake, rivi = rng.choice(parhaat)
        tila = tila[:sarake] + [rivi] + tila[sarake + 1:]
        askelia += 1
# @loppu kiipeily


# @alku jaahdytys
def jaahdyta(tila: Tila, rng: random.Random, alkulampo: float = 2.0,
             jaahdytys: float = 0.995, askelia: int = 3000
             ) -> tuple[Tila, list[int]]:
    """Simuloitu jäähdytys: huonompikin siirto hyväksytään
    todennäköisyydellä exp(-muutos / lämpötila)."""
    energia = uhkia(tila)
    jalki = [energia]
    lampo = alkulampo
    for _ in range(askelia):
        if energia == 0:
            break
        sarake, rivi = rng.randrange(N), rng.randrange(N)
        naapuri = tila[:sarake] + [rivi] + tila[sarake + 1:]
        muutos = uhkia(naapuri) - energia
        if muutos <= 0 or rng.random() < math.exp(-muutos / lampo):
            tila, energia = naapuri, energia + muutos
        lampo *= jaahdytys
        jalki.append(energia)
    return tila, jalki
# @loppu jaahdytys


def satunnainen(rng: random.Random) -> Tila:
    return [rng.randrange(N) for _ in range(N)]


# @alku koe
KOKEITA = 300
rng = random.Random(4)
print("menetelmä                 onnistui  askelia (ka.)")
for nimi, sivuaskelia in (("mäenkiipeily", 0),
                          ("+ 100 sivuaskelta", 100)):
    tulokset = [kiipea(satunnainen(rng), rng, sivuaskelia)
                for _ in range(KOKEITA)]
    onnistui = sum(1 for tila, _ in tulokset if uhkia(tila) == 0)
    askelia = sum(a for _, a in tulokset) / KOKEITA
    print(f"{nimi:24s} {onnistui / KOKEITA:8.0%} {askelia:10.1f}")

ajot = [jaahdyta(satunnainen(rng), rng) for _ in range(KOKEITA)]
onnistui = sum(1 for tila, _ in ajot if uhkia(tila) == 0)
askelia = sum(len(jalki) - 1 for _, jalki in ajot) / KOKEITA
print(f"{'simuloitu jäähdytys':24s} {onnistui / KOKEITA:8.0%}"
      f" {askelia:10.1f}")
# @loppu koe

# @alku uudelleen
# Uudelleenkäynnistys: yritetään alusta, kunnes kiipeily onnistuu.
yrityksia = []
for _ in range(KOKEITA):
    n = 1
    while uhkia(kiipea(satunnainen(rng), rng)[0]) != 0:
        n += 1
    yrityksia.append(n)
print(f"uudelleenkäynnistyksillä: aina ratkaisu, yrityksiä keskimäärin"
      f" {sum(yrityksia) / KOKEITA:.1f}")
# @loppu uudelleen
