"""Säätöpiirin simulointi: prosessimallit, perus-PID ja tunnusluvut.

Tutoriaalin esimerkit käyttävät tätä pientä kirjastoa. Prosessi on
lineaarinen siirtofunktio, jossa voi olla viive, ja säädin on olio,
jota kutsutaan kerran näytevälissä kuten oikeassa ohjelmassa.
"""

import math
from collections import deque
from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol

import numpy as np
import numpy.typing as npt
from scipy import signal

Taulukko = npt.NDArray[np.float64]
Kompleksit = npt.NDArray[np.complex128]
Signaali = Callable[[float], float]


# @alku malli
@dataclass(frozen=True)
class Malli:
    """Prosessi G(s) = osoittaja(s) / nimittaja(s) * exp(-viive * s).

    Kertoimet ovat korkeimmasta potenssista alkaen.
    """

    osoittaja: tuple[float, ...]
    nimittaja: tuple[float, ...]
    viive: float = 0.0

    def vaste(self, w: Taulukko) -> Kompleksit:
        """Taajuusvaste G(jw) kulmataajuuksilla w (rad/s)."""
        s = 1j * w
        tulos: Kompleksit = (np.polyval(self.osoittaja, s)
                             / np.polyval(self.nimittaja, s)
                             * np.exp(-self.viive * s))
        return tulos

    def vahvistus(self) -> float:
        """Staattinen vahvistus G(0)."""
        return self.osoittaja[-1] / self.nimittaja[-1]
# @loppu malli


# @alku prosessi
class Prosessi:
    """Mallin simulointi askel kerrallaan.

    Diskretointi on tarkka, kun ohjaus pysyy vakiona askeleen ajan
    (nollannen kertaluvun pito). Viive on jono, jossa ohjaus odottaa.
    """

    def __init__(self, malli: Malli, dt: float) -> None:
        a, b, c, d = signal.tf2ss(malli.osoittaja, malli.nimittaja)
        ad, bd, _, _, _ = signal.cont2discrete((a, b, c, d), dt)
        self._a: Taulukko = np.asarray(ad, dtype=np.float64)
        self._b: Taulukko = np.asarray(bd, dtype=np.float64)[:, 0]
        self._c: Taulukko = np.asarray(c, dtype=np.float64)[0]
        self._x: Taulukko = np.zeros(len(self._a))
        self._jono: deque[float] = deque([0.0] * round(malli.viive / dt))

    def askel(self, ohjaus: float) -> float:
        """Vie prosessia yhden askeleen eteenpäin ja palauttaa lähdön."""
        self._jono.append(ohjaus)
        viivastetty = self._jono.popleft()
        self._x = self._a @ self._x + self._b * viivastetty
        return float(self._c @ self._x)
# @loppu prosessi


class Saadin(Protocol):
    """Säädin saa asetusarvon ja mittauksen ja palauttaa ohjauksen."""

    def askel(self, asetus: float, mittaus: float) -> float: ...


# @alku pid
class Pid:
    """Oppikirjan PID: u = Kp * (e + 1/Ti * integraali(e) + Td * de/dt)."""

    def __init__(self, kp: float, ti: float = math.inf, td: float = 0.0,
                 *, dt: float) -> None:
        self.kp, self.ti, self.td, self.dt = kp, ti, td, dt
        self._integraali = 0.0
        self._edellinen: float | None = None

    def askel(self, asetus: float, mittaus: float) -> float:
        e = asetus - mittaus
        self._integraali += e * self.dt
        derivaatta = (0.0 if self._edellinen is None
                      else (e - self._edellinen) / self.dt)
        self._edellinen = e
        return self.kp * (e + self._integraali / self.ti
                          + self.td * derivaatta)
# @loppu pid


# @alku kompensaattori
class Kompensaattori:
    """Säädin C(s) = osoittaja / nimittaja erosuureesta ohjaukseen.

    Diskretoidaan Tustinin menetelmällä (luku 12) ja lasketaan
    differenssiyhtälönä suoralla muodolla II (transponoitu).
    """

    def __init__(self, osoittaja: tuple[float, ...],
                 nimittaja: tuple[float, ...], dt: float) -> None:
        b, a, _ = signal.cont2discrete(
            (np.array(osoittaja), np.array(nimittaja)), dt,
            method="bilinear")
        self._b: Taulukko = np.asarray(b, dtype=np.float64).ravel()
        self._a: Taulukko = np.asarray(a, dtype=np.float64).ravel()
        self._tila: Taulukko = np.zeros(len(self._a) - 1)

    def askel(self, asetus: float, mittaus: float) -> float:
        e = asetus - mittaus
        u = float(self._b[0] * e + self._tila[0])
        self._tila = np.append(self._tila[1:], 0.0)
        self._tila += self._b[1:] * e - self._a[1:] * u
        return u
# @loppu kompensaattori


def pid_vaste(kp: float, ti: float, td: float, w: Taulukko) -> Kompleksit:
    """Oppikirjan PID:n taajuusvaste C(jw)."""
    s = 1j * w
    return np.asarray(kp * (1.0 + (1.0 / ti) / s + td * s),
                      dtype=np.complex128)


def napateksti(navat: npt.ArrayLike, desimaalit: int = 2) -> str:
    """Navat tekstinä: reaaliset sellaisinaan, kompleksiparit a ± bj."""
    osat = []
    for z in np.sort_complex(np.asarray(navat, dtype=np.complex128)):
        re = round(float(z.real), desimaalit) + 0.0
        if abs(z.imag) < 1e-6 * max(1.0, abs(z)):
            osat.append(f"{re:.{desimaalit}f}")
        elif z.imag > 0.0:
            osat.append(f"{re:.{desimaalit}f} ± {z.imag:.{desimaalit}f}j")
    return ", ".join(osat)


def askel(hetki: float, korkeus: float = 1.0) -> Signaali:
    """Askelsignaali: nolla ennen hetkeä, sen jälkeen korkeus."""
    return lambda t: korkeus if t >= hetki else 0.0


# @alku simuloi
@dataclass(frozen=True)
class Ajo:
    """Simulaation tulos näytteinä."""

    t: Taulukko
    asetus: Taulukko
    lahto: Taulukko
    ohjaus: Taulukko


def simuloi(malli: Malli, saadin: Saadin, kesto: float, dt: float,
            asetus: Signaali, hairio: Signaali | None = None,
            kohina: Taulukko | None = None) -> Ajo:
    """Suljettu silmukka: säädin -> (+ häiriö) -> prosessi -> mittaus.

    Häiriö summautuu prosessin tuloon (kuormitushäiriö) ja kohina
    mittaukseen. Säädin näkee lähdön vasta seuraavalla askeleella.
    """
    prosessi = Prosessi(malli, dt)
    n = round(kesto / dt)
    t: Taulukko = np.asarray(dt * np.arange(n), dtype=np.float64)
    r, y, u = np.zeros(n), np.zeros(n), np.zeros(n)
    lahto = 0.0
    for k in range(n):
        r[k], y[k] = asetus(float(t[k])), lahto
        mittaus = lahto + (0.0 if kohina is None else float(kohina[k]))
        u[k] = saadin.askel(float(r[k]), mittaus)
        kuorma = 0.0 if hairio is None else hairio(float(t[k]))
        lahto = prosessi.askel(float(u[k]) + kuorma)
    return Ajo(t, r, y, u)
# @loppu simuloi


# @alku tunnusluvut
@dataclass(frozen=True)
class Tunnusluvut:
    """Askelvasteen tunnusluvut."""

    nousuaika: float       # 10 % -> 90 % muutoksesta (s)
    ylitys: float          # prosenttia muutoksesta
    asettumisaika: float   # viimeinen poistuminen 2 %:n kaistasta (s)
    pysyva_virhe: float    # asetusarvo - loppuarvo


def tunnusluvut(ajo: Ajo, hetki: float = 0.0, loppu: float = math.inf,
                kaista: float = 0.02) -> Tunnusluvut:
    """Tunnusluvut hetkellä `hetki` tehdylle asetusarvon askeleelle.

    Vastetta tarkastellaan hetkeen `loppu` asti.
    """
    alku = int(np.searchsorted(ajo.t, hetki))
    raja = int(np.searchsorted(ajo.t, loppu))
    t, y = ajo.t[alku:raja] - hetki, ajo.lahto[alku:raja]
    y0 = float(y[0])
    arvo = float(np.mean(y[-max(1, len(y) // 50):]))
    muutos = arvo - y0
    suhde = (y - y0) / muutos
    t10 = float(t[np.argmax(suhde >= 0.1)])
    t90 = float(t[np.argmax(suhde >= 0.9)])
    ulkona = np.nonzero(np.abs(suhde - 1.0) > kaista)[0]
    if len(ulkona) == 0:
        asettuu = 0.0
    elif ulkona[-1] + 1 < len(t):
        asettuu = float(t[ulkona[-1] + 1])
    else:
        asettuu = math.inf      # ei asetu simuloinnin aikana
    ylitys = max(0.0, 100.0 * (float(np.max(suhde)) - 1.0))
    return Tunnusluvut(t90 - t10, ylitys, asettuu,
                       float(ajo.asetus[raja - 1]) - arvo)


def iae(ajo: Ajo, alku: float = 0.0) -> float:
    """Erosuureen itseisarvon integraali hetkestä `alku` eteenpäin."""
    valinta = ajo.t >= alku
    dt = float(ajo.t[1] - ajo.t[0])
    return float(np.sum(np.abs(ajo.asetus - ajo.lahto)[valinta]) * dt)
# @loppu tunnusluvut


# @alku varat
@dataclass(frozen=True)
class Varat:
    """Silmukan L(jw) stabiilisuusvarat."""

    vahvistusvara: float   # kerroin, jolla vahvistusta voi kasvattaa
    vaihevara: float       # astetta
    w_c: float             # rajataajuus, jolla |L| = 1 (rad/s)
    w_180: float           # taajuus, jolla vaihe on -180 astetta
    ms: float              # herkkyysfunktion huippu max |1 / (1 + L)|


def _leikkaus(w: Taulukko, arvo: Taulukko, taso: float) -> float:
    """Ensimmäinen kohta, jossa laskeva `arvo` alittaa tason."""
    alla = np.nonzero((arvo[:-1] > taso) & (arvo[1:] <= taso))[0]
    if len(alla) == 0:
        return math.inf
    i = int(alla[0])
    osa = (arvo[i] - taso) / (arvo[i] - arvo[i + 1])
    return float(w[i] * (w[i + 1] / w[i]) ** osa)


def varat(silmukka: Callable[[Taulukko], Kompleksit], w_alku: float,
          w_loppu: float, pisteita: int = 20000) -> Varat:
    """Laskee varat silmukan taajuusvasteesta tiheällä ruudukolla."""
    w = np.geomspace(w_alku, w_loppu, pisteita)
    vaste = silmukka(w)
    itseisarvo = np.abs(vaste)
    vaihe = np.unwrap(np.angle(vaste))
    w_c = _leikkaus(w, np.log(itseisarvo), 0.0)
    w_180 = _leikkaus(w, vaihe, -math.pi)
    vahvistusvara = (math.inf if math.isinf(w_180) else
                     1.0 / float(np.interp(w_180, w, itseisarvo)))
    vaihevara = (math.inf if math.isinf(w_c) else
                 180.0 + math.degrees(float(np.interp(w_c, w, vaihe))))
    ms = float(np.max(1.0 / np.abs(1.0 + vaste)))
    return Varat(vahvistusvara, vaihevara, w_c, w_180, ms)
# @loppu varat


# --- Tutoriaalin esimerkkiprosessit --------------------------------------

# @alku prosessit
# Uuni: lämmitysteho (%) -> lämpötilan nousu ympäristön yläpuolelle (°C).
# Lämmitysvastuksen ja uunin ilman aikavakiot sekä anturin viive.
UUNI = Malli((2.0,), (100.0 * 20.0, 100.0 + 20.0, 1.0), viive=5.0)

# Uunista askelkokeella tunnistettu yksinkertainen malli (luku 3):
# ensimmäinen kertaluku ja viive.
UUNI_MALLI = Malli((2.0,), (106.0, 1.0), viive=20.0)

# Tasavirtamoottori: jännite (V) -> kulmanopeus (rad/s). Sähköinen
# aikavakio 0,5 ms ja mekaaninen 40 ms; asema saadaan integroimalla.
MOOTTORI = Malli((20.0,), (0.0005 * 0.04, 0.04, 1.0))
MOOTTORI_ASEMA = Malli((20.0,), (0.0005 * 0.04, 0.04, 1.0, 0.0))
# @loppu prosessit
