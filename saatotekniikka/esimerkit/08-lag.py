"""Vaihejättökompensaattori: lisää vahvistusta pienille taajuuksille."""

import sys
from functools import partial
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent / "03-saatopiiri"))
from saatopiiri import (  # noqa: E402
    MOOTTORI_ASEMA,
    Kompensaattori,
    Kompleksit,
    Taulukko,
    simuloi,
    varat,
)

DT, KP, W_C = 2e-4, 1.07, 17.5     # P-säädin, jolla vaihevara on 55°
Kertoimet = tuple[tuple[float, ...], tuple[float, ...]]


# @alku lag
def lag(kp: float, kerroin: float, nolla: float) -> Kertoimet:
    """C(s) = Kp (s + z) / (s + z / kerroin)."""
    return (kp, kp * nolla), (1.0, nolla / kerroin)


SAATIMET: dict[str, Kertoimet] = {
    "P": ((KP,), (1.0,)),
    "P ja jättö": lag(KP, 10.0, W_C / 10.0),
    "10-kertainen P": ((10.0 * KP,), (1.0,)),
}
# @loppu lag


def vaste(c: Kertoimet, w: Taulukko) -> Kompleksit:
    s = 1j * w
    return np.asarray(np.polyval(c[0], s) / np.polyval(c[1], s)
                      * MOOTTORI_ASEMA.vaste(w), dtype=np.complex128)


# Asetusarvo on ramppi 10 rad/s; seurantavirhe luetaan kokeen lopusta.
AJOT = {nimi: simuloi(MOOTTORI_ASEMA, Kompensaattori(c[0], c[1], DT),
                      8.0, DT, lambda t: 10.0 * t)
        for nimi, c in SAATIMET.items()}

print(f"{'':16}{'Kv':>6}{'vaihevara':>11}{'seurantavirhe':>15}")
for nimi, c in SAATIMET.items():
    v = varat(partial(vaste, c), 0.01, 1e5)
    kv = 20.0 * c[0][-1] / c[1][-1]
    ajo = AJOT[nimi]
    print(f"{nimi:16}{kv:>6.0f}{v.vaihevara:>9.0f}°"
          f"{1e3 * (ajo.asetus[-1] - ajo.lahto[-1]):>10.0f} mrad")
