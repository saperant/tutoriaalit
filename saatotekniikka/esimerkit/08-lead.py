"""Vaihejohtokompensaattorin suunnittelu moottorin asemasäätöön."""

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent / "03-saatopiiri"))
from saatopiiri import (  # noqa: E402
    MOOTTORI_ASEMA,
    Ajo,
    Kompensaattori,
    Kompleksit,
    Taulukko,
    askel,
    simuloi,
    tunnusluvut,
    varat,
)

DT = 1e-4
Kertoimet = tuple[tuple[float, ...], tuple[float, ...]]


def vaste(c: Kertoimet, w: Taulukko) -> Kompleksit:
    """Silmukan C(jw) G(jw) taajuusvaste."""
    s = 1j * w
    return np.asarray(np.polyval(c[0], s) / np.polyval(c[1], s)
                      * MOOTTORI_ASEMA.vaste(w), dtype=np.complex128)


# @alku lead
def p_saadin(w_c: float) -> Kertoimet:
    """P-säädin, jolla rajataajuus on w_c."""
    kp = 1.0 / abs(MOOTTORI_ASEMA.vaste(np.array([w_c]))[0])
    return (kp,), (1.0,)


def lead(w_c: float, vaihevara: float) -> Kertoimet:
    """C(s) = K (tau s + 1) / (alfa tau s + 1): rajataajuus ja vaihevara."""
    g = MOOTTORI_ASEMA.vaste(np.array([w_c]))[0]
    puuttuu = math.radians(vaihevara) - (math.pi + float(np.angle(g)))
    alfa = (1.0 - math.sin(puuttuu)) / (1.0 + math.sin(puuttuu))
    tau = 1.0 / (w_c * math.sqrt(alfa))
    k = math.sqrt(alfa) / abs(g)       # johdon vahvistus w_c:llä 1/sqrt(alfa)
    return (k * tau, k), (alfa * tau, 1.0)
# @loppu lead


def koe(c: Kertoimet) -> Ajo:
    """Asetusarvon askel 1 rad ja kuormitushäiriö -1 V hetkellä 0,5 s."""
    return simuloi(MOOTTORI_ASEMA, Kompensaattori(c[0], c[1], DT), 1.0, DT,
                   askel(0.0), hairio=askel(0.5, -1.0))


def rivi(nimi: str, c: Kertoimet) -> str:
    v = varat(lambda w: vaste(c, w), 0.1, 1e5)
    ajo = koe(c)
    luvut = tunnusluvut(ajo, 0.0, 0.5)
    hairio = 1e3 * float(np.max(np.abs(1.0 - ajo.lahto[5000:])))
    hiljaa = simuloi(MOOTTORI_ASEMA, Kompensaattori(c[0], c[1], DT), 1.0,
                     DT, askel(0.0, 0.0), kohina=KOHINA)
    melu = 1e3 * float(np.std(hiljaa.ohjaus))
    return (f"{nimi:18}{v.w_c:>5.0f}{v.vaihevara:>7.0f}°"
            f"{1e3 * luvut.nousuaika:>7.0f} ms{luvut.ylitys:>6.0f} %"
            f"{hairio:>7.0f} mrad{melu:>7.0f} mV")


# Asema-anturin kohina: keskihajonta 1 mrad.
KOHINA = np.random.default_rng(3).normal(0.0, 1e-3, round(1.0 / DT))
SAATIMET = {"P": p_saadin(60.0), "johto": lead(60.0, 55.0)}
AJOT = {nimi: koe(c) for nimi, c in SAATIMET.items()}

if __name__ == "__main__":
    (k_tau, k), (alfa_tau, _) = SAATIMET["johto"]
    tau, alfa = k_tau / k, alfa_tau / k_tau * k
    print(f"johto: K = {k:.2f}, tau = {1e3 * tau:.1f} ms, alfa = {alfa:.3f}")
    otsikko = (f"{'':18}{'w_c':>5}{'vara':>8}{'nousu':>10}{'ylitys':>8}"
               f"{'häiriö':>12}{'melu':>10}")
    print(otsikko)
    for nimi, c in SAATIMET.items():
        print(rivi(f"{nimi}, w_c = 60", c))
    print("sama suunnittelu eri rajataajuuksilla:")
    print(otsikko)
    # @alku kaista
    for w_c in (30.0, 60.0, 120.0, 240.0):
        print(rivi(f"johto, w_c = {w_c:.0f}", lead(w_c, 55.0)))
    # @loppu kaista
