"""Linearisointi hakutaulukolla: AD-muuntimen koodista lämpötilaksi."""

import numpy as np
import numpy.typing as npt
from anturit import ntc_lampotila, ntc_vastus, pt100_lampotila, pt100_vastus

Taulukko = npt.NDArray[np.float64]
BITIT = 12
SARJAVASTUS = 10e3          # ohm, jännitteenjaon ylempi vastus


# @alku taulukko
def koodi_lampotilasta(t: float) -> float:
    """NTC jännitteenjaon alahaarassa: muuntimen koodi lämpötilassa t."""
    r = float(ntc_vastus(t))
    return (1 << BITIT) * r / (r + SARJAVASTUS)


def tee_taulukko(pisteita: int) -> tuple[Taulukko, Taulukko]:
    """Tasavälinen taulukko koodista lämpötilaan alueelle 0–100 °C."""
    koodit = np.linspace(koodi_lampotilasta(100.0), koodi_lampotilasta(0.0),
                         pisteita)
    vastukset = SARJAVASTUS * koodit / (2**BITIT - koodit)
    return koodit, ntc_lampotila(vastukset)
# @loppu taulukko


# @alku virhe
tarkat = np.linspace(0.0, 100.0, 1001)
koodit = np.array([koodi_lampotilasta(float(t)) for t in tarkat])
print("NTC ja jännitteenjako, lineaarinen interpolointi:")
for pisteita in (5, 9, 17, 33, 65):
    taulukon_koodit, taulukon_lampotilat = tee_taulukko(pisteita)
    arvio = np.interp(koodit, taulukon_koodit, taulukon_lampotilat)
    print(f"  {pisteita:>3} pistettä: suurin virhe"
          f" {np.abs(arvio - tarkat).max():6.3f} °C")
# @loppu virhe

# @alku pt100
print("Pt100, taulukko resistanssista lämpötilaan:")
tarkat = np.linspace(-50.0, 400.0, 2001)
vastukset = pt100_vastus(tarkat)
for askel in (100.0, 50.0, 10.0):
    solmut = np.arange(-50.0, 400.0 + askel, askel)
    arvio = np.interp(vastukset, pt100_vastus(solmut), solmut)
    print(f"  askel {askel:>5.0f} °C: suurin virhe"
          f" {np.abs(arvio - tarkat).max():6.3f} °C")
virhe = np.abs(pt100_lampotila(vastukset) - tarkat).max()
print("  käänteiskaava: suurin virhe",
      "alle 1e-9 °C" if virhe < 1e-9 else f"{virhe:.1e} °C")
# @loppu pt100
