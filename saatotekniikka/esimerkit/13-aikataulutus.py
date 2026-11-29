"""Vahvistuksen aikataulutus: kartiosäiliön pinnankorkeuden säätö."""

import math

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]

DT, KESTO = 0.05, 300.0
ALA, VIRTAUS, VENTTIILI, LAMBDA = 0.5, 0.01, 3.0, 3.0


# @alku sailio
def pinta_ala(h: float) -> float:
    """Kartiosäiliön nestepinnan ala (m^2) korkeudella h (m)."""
    return ALA * h * h


def ulosvirtaus(h: float) -> float:
    """Virtaus pohjan aukosta (m^3/s) Torricellin lain mukaan."""
    return VIRTAUS * math.sqrt(h)
# @loppu sailio


# @alku koe
def viritys(h: float, lam: float = LAMBDA) -> tuple[float, float]:
    """Lambda-viritys tasolla h linearisoidulle mallille.

    Vahvistus K = 2 sqrt(h) / c ja aikavakio T = A(h) K; venttiilin
    aikavakio käsitellään viiveenä.
    """
    aikavakio = pinta_ala(h) * 2.0 * math.sqrt(h) / VIRTAUS
    return (pinta_ala(h) / (lam + VENTTIILI),
            min(aikavakio, 4.0 * (lam + VENTTIILI)))


def koe(h0: float, aikataulutus: bool) -> Taulukko:
    """Asetusarvo nousee 5 cm tasolta h0. PI-säädin ohjaa tulovirtausta."""
    h, tulo = h0, ulosvirtaus(h0)
    integraali = tulo            # säädin aloittaa tasapainosta
    asetus = h0 + 0.05
    korkeus = np.zeros(round(KESTO / DT))
    for k in range(len(korkeus)):
        korkeus[k] = h
        kp, ti = viritys(h if aikataulutus else 1.0)
        integraali += kp * DT / ti * (asetus - h)
        ohjaus = max(0.0, kp * (asetus - h) + integraali)
        tulo += DT / VENTTIILI * (ohjaus - tulo)
        h += DT * (tulo - ulosvirtaus(h)) / pinta_ala(h)
    return korkeus
# @loppu koe


def luvut(korkeus: Taulukko, h0: float) -> tuple[float, float]:
    """Ylitys (%) ja asettumisaika (s) 5 %:n kaistaan."""
    suhde = (korkeus - h0) / 0.05
    ulkona = np.nonzero(np.abs(suhde - 1.0) > 0.05)[0]
    return (max(0.0, 100.0 * (float(np.max(suhde)) - 1.0)),
            DT * float(ulkona[-1] + 1))


TASOT = (0.4, 1.0, 2.0)
AJOT = {(h0, tapa): koe(h0, tapa) for h0 in TASOT for tapa in (False, True)}
print(f"{'taso':>6}{'kiinteä viritys':>24}{'aikataulutettu':>24}")
for h0 in TASOT:
    rivi = f"{h0:>4.1f} m"
    for tapa in (False, True):
        ylitys, aika = luvut(AJOT[h0, tapa], h0)
        rivi += f"{ylitys:>10.0f} %, {aika:>5.0f} s    "
    print(rivi.rstrip())
