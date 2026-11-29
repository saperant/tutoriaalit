"""Bittileveydet: arvoalueanalyysi ja johtojen kavennus.

Kielen tyyppi kertoo, missä lausekkeen arvo katkaistaan. Arvoalue
kertoo, mitä arvoja johdossa voi todella olla: silmukkalaskuri käy
vain välin 0 ... N - 1 ja vakiolla kerrottu arvo kasvaa vain vakion
verran. Valitsin --kavenna asettaa johdon leveydeksi kapeimman tyypin,
johon arvoalue mahtuu.
"""

from __future__ import annotations

from dataclasses import dataclass

from .dfg import (VERTAILUT, Dfg, Operandi, Silmukkatieto, Solmu, Vakaa,
                  Vakio, Viite)
from .muunnokset import Lehti
from .puu import BITTI, Funktio, Tyyppi
from .raportti import kuvaus
from .tyypit import pienin_tyyppi

Vali = tuple[int, int]


def tyypin_vali(t: Tyyppi) -> Vali:
    return t.pienin, t.suurin


def laskurin_vali(alku: int, askel: int, kierrokset: int) -> Vali:
    loppu = alku + askel * (kierrokset - 1)
    return min(alku, loppu), max(alku, loppu)


def laskurin_tyyppi(u: Silmukkatieto) -> Tyyppi:
    """Ulomman silmukan laskurirekisteri: etumerkillinen, koska askel
    voi olla negatiivinen."""
    pienin, suurin = laskurin_vali(u.alku, u.askel, u.kierrokset)
    return pienin_tyyppi(min(pienin, -1), suurin)


# @alku vali
def laskun_vali(laji: str, a: Vali, b: Vali) -> Vali:
    """Tuloksen arvoalue, kun operandit ovat väleillä a ja b
    (intervalliaritmetiikka). Tulon ääriarvo on jokin päätepisteiden
    neljästä tulosta."""
    if laji == "+":
        return a[0] + b[0], a[1] + b[1]
    if laji == "-":
        return a[0] - b[1], a[1] - b[0]
    tulot = [x * y for x in a for y in b]
    return min(tulot), max(tulot)
# @loppu vali


@dataclass
class Analyysi:
    """Yhden lehden arvoalueet."""
    f: Funktio
    lehti: Lehti
    ulommat: dict[str, Silmukkatieto]
    g: Dfg

    def operandi(self, o: Operandi) -> Vali:
        if isinstance(o, Vakio):
            return o.arvo, o.arvo
        if isinstance(o, Viite):
            alue = self.g.solmut[o.solmu].alue
            assert alue is not None
            return alue
        u = self.ulommat.get(o.nimi.removeprefix("m_"))
        if u is not None:
            return laskurin_vali(u.alku, u.askel, u.kierrokset)
        return tyypin_vali(self.f.tyyppi(o.nimi))

    def solmu(self, s: Solmu) -> Vali:
        """Solmun arvoalue operandien arvoalueista. Jos tarkka tulos ei
        mahdu kielen tyyppiin, arvo voi pyörähtää ympäri, ja alueeksi
        jää koko tyyppi."""
        x = [self.operandi(o) for o in s.syotteet]
        koko = tyypin_vali(s.kieli)
        match s.laji:
            case "iteraatio":
                vali = laskurin_vali(self.lehti.alku, self.lehti.askel,
                                     self.lehti.kierrokset)
            case "muuttuja" | "lataa":
                # Rekisterin ja muistin sisältöä ei seurata: ilmoitettu
                # tyyppi on ainoa tieto.
                vali = tyypin_vali(self.f.tyyppi(s.kohde))
            case "sovita" | "laajenna" | "kirjoita" | "palauta":
                vali = x[0]
            case "tallenna" | "kirjoita_virta":
                vali = x[-1]
            case "+" | "-" | "*":
                vali = laskun_vali(s.laji, x[0], x[1])
            case "valinta":
                vali = (min(x[1][0], x[2][0]), max(x[1][1], x[2][1]))
            case "<<" if x[1][0] == x[1][1] and 0 <= x[1][0] < 64:
                vali = (x[0][0] << x[1][0], x[0][1] << x[1][0])
            case ">>" if x[1][0] >= 0:
                # Suurin siirto vie kohti nollaa (tai lukua -1).
                vali = (min(x[0][0] >> x[1][0], x[0][0] >> min(x[1][1], 64)),
                        max(x[0][1] >> x[1][0], x[0][1] >> min(x[1][1], 64)))
            case "&" if x[0][0] >= 0 and x[1][0] >= 0:
                vali = (0, min(x[0][1], x[1][1]))
            case "&" if x[0][0] >= 0 or x[1][0] >= 0:
                # Ei-negatiivinen operandi nollaa ylimmät bitit.
                vali = (0, x[0][1] if x[0][0] >= 0 else x[1][1])
            case "|" | "^" if x[0][0] >= 0 and x[1][0] >= 0:
                bitit = max(x[0][1].bit_length(), x[1][1].bit_length())
                vali = (0, (1 << bitit) - 1)
            case _ if s.laji in VERTAILUT:
                vali = (0, 1)
            case _:
                vali = koko
        if vali[0] < koko[0] or vali[1] > koko[1]:
            return koko
        return vali


def arvoalueet(f: Funktio, lehti: Lehti, ulommat: list[Silmukkatieto],
               g: Dfg) -> None:
    """Laskee jokaisen solmun arvoalueen (kenttä alue)."""
    a = Analyysi(f, lehti, {u.muuttuja: u for u in ulommat}, g)
    for i in sorted(g.solmut):
        g.solmut[i].alue = a.solmu(g.solmut[i])


# @alku kavenna
def kavenna(g: Dfg) -> None:
    """Johdon tyypiksi kapein tyyppi, johon solmun arvoalue mahtuu.
    Muuttujien rekisterit, muistit ja portit säilyttävät ilmoitetun
    tyyppinsä: niiden leveys on suunnittelijan päätös."""
    for s in g.solmut.values():
        if s.laji in ("kirjoita", "palauta", "tallenna", "kirjoita_virta",
                      "muuttuja", "lataa", "lue_virta") or s.tyyppi == BITTI:
            continue
        assert s.alue is not None
        s.tyyppi = pienin_tyyppi(*s.alue)
# @loppu kavenna


def operandin_leveys(g: Dfg, f: Funktio, o: Operandi, kavennettu: bool,
                     vakaat: dict[str, Tyyppi]) -> int:
    if isinstance(o, Viite):
        return g.solmut[o.solmu].leveys
    if isinstance(o, Vakio):
        if kavennettu or not o.tyyppi.c:
            return pienin_tyyppi(min(o.arvo, 0), max(o.arvo, 0)).leveys
        return o.tyyppi.leveys
    if isinstance(o, Vakaa) and o.nimi in vakaat:
        return vakaat[o.nimi].leveys
    return f.tyyppi(o.nimi).leveys


def merkitse_leveydet(g: Dfg, f: Funktio, kavennettu: bool,
                      vakaat: dict[str, Tyyppi]) -> None:
    """Operandien leveydet solmuihin viivemallia varten."""
    for s in g.solmut.values():
        s.syoteleveydet = tuple(operandin_leveys(g, f, o, kavennettu, vakaat)
                                for o in s.syotteet)


# --- raportti ---------------------------------------------------------
def vali_tekstina(vali: Vali) -> str:
    return f"{vali[0]} ... {vali[1]}"


def laajennus(g: Dfg, s: Solmu) -> bool:
    """Muunnos leveämpään tyyppiin, jossa mikään arvo ei muutu."""
    o = s.syotteet[0] if s.laji == "sovita" else None
    if not isinstance(o, Viite):
        return False
    lahde = g.solmut[o.solmu].kieli
    return s.kieli.pienin <= lahde.pienin and lahde.suurin <= s.kieli.suurin


def raportti(g: Dfg) -> list[str]:
    """Jokaisen arvon kielen tyyppi, arvoalue ja johdon leveys.
    Tallennukset ja pelkät laajennukset jätetään pois."""
    rivit = [f"{'operaatio':<24}{'tyyppi':<11}{'arvoalue':<28}{'johto':>9}"]
    for _, s in sorted(g.solmut.items()):
        if s.laji in ("kirjoita", "palauta", "tallenna",
                      "kirjoita_virta") or laajennus(g, s):
            continue
        assert s.alue is not None
        rivit.append(f"{kuvaus(s):<24}{s.kieli!s:<11}"
                     f"{vali_tekstina(s.alue):<28}{s.tyyppi!s:>9}")
    return rivit
