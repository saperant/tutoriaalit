"""Luenbergerin havaitsija: tila mittauksista ja mallista."""

import sys
from pathlib import Path

import numpy as np
from scipy import linalg, signal

HAKEMISTO = Path(__file__).resolve().parent
sys.path.insert(0, str(HAKEMISTO / "10-heiluri"))
sys.path.insert(0, str(HAKEMISTO / "03-saatopiiri"))
from heiluri import A, B, Taulukko, askel, asettumisaika  # noqa: E402
from saatopiiri import napateksti  # noqa: E402

DT = 0.002
C = np.array([[1.0, 0.0, 0.0, 0.0],      # mitataan vaunun asema
              [0.0, 0.0, 1.0, 0.0]])     # ja heilurin kulma

# @alku havaittavuus
def havaittavuuden_aste(c: Taulukko) -> int:
    """Havaittavuusmatriisin [C; CA; CA^2; CA^3] aste."""
    return int(np.linalg.matrix_rank(np.vstack(
        [c @ np.linalg.matrix_power(A, k) for k in range(4)])))


print("havaittavuusmatriisin aste: asema ja kulma",
      havaittavuuden_aste(C), "- vain asema", havaittavuuden_aste(C[:1]),
      "- vain kulma", havaittavuuden_aste(C[1:]))
# @loppu havaittavuus

# @alku suunnittelu
# Säädin: luvun 10 LQR (r = 0,1). Havaitsija: navat sijoitetaan
# duaalisuuden avulla, eli (A^T, C^T) käsitellään kuten (A, B).
P = linalg.solve_continuous_are(A, B.reshape(4, 1),
                                np.diag([10.0, 0.0, 100.0, 0.0]),
                                np.array([[0.1]]))
K: Taulukko = B @ P / 0.1


def havaitsijan_vahvistus(navat: list[float]) -> Taulukko:
    tulos = signal.place_poles(A.T, C.T, navat)
    return np.asarray(tulos.gain_matrix.T, dtype=np.float64)
# @loppu suunnittelu


# @alku havaitsija
class Havaitsija:
    """Estimaatti: x^' = A x^ + B F + L (y - C x^), Eulerin askelin."""

    def __init__(self, vahvistus: Taulukko) -> None:
        self.l = vahvistus
        self.tila: Taulukko = np.zeros(4)

    def askel(self, voima: float, mittaus: Taulukko) -> None:
        virhe = mittaus - C @ self.tila
        self.tila = self.tila + DT * (A @ self.tila + B * voima
                                      + self.l @ virhe)
# @loppu havaitsija


# @alku koe
def koe(navat: list[float] | None, kohina: Taulukko | None = None,
        kesto: float = 6.0) -> tuple[Taulukko, Taulukko, Taulukko, Taulukko]:
    """Heiluri 0,2 rad vinossa; havaitsija aloittaa nollasta.

    Ilman napoja säädin saa koko tilan suoraan. Palauttaa ajat, tilat,
    estimaatit ja voimat.
    """
    n = round(kesto / DT)
    t: Taulukko = np.asarray(DT * np.arange(n), dtype=np.float64)
    tilat, arviot, voimat = np.zeros((n, 4)), np.zeros((n, 4)), np.zeros(n)
    tila = np.array([0.0, 0.0, 0.2, 0.0])
    havaitsija = (None if navat is None
                  else Havaitsija(havaitsijan_vahvistus(navat)))
    for k in range(n):
        mittaus = C @ tila + (0.0 if kohina is None else kohina[k])
        arvio = tila if havaitsija is None else havaitsija.tila
        tilat[k], arviot[k] = tila, arvio
        voimat[k] = float(-K @ arvio)
        if havaitsija is not None:
            havaitsija.askel(float(voimat[k]), mittaus)
        tila = askel(tila, float(voimat[k]), DT)
    return t, tilat, arviot, voimat
# @loppu koe


HITAAT = [-8.0, -9.0, -10.0, -11.0]
NOPEAT = [-24.0, -27.0, -30.0, -33.0]

# @alku erotus
l_nopea = havaitsijan_vahvistus(NOPEAT)
b = B.reshape(4, 1)
koko = np.block([[A, -b @ K.reshape(1, 4)],
                 [l_nopea @ C, A - b @ K.reshape(1, 4) - l_nopea @ C]])
print("säätimen navat:  ", napateksti(np.linalg.eigvals(A - b * K), 1))
print("koko järjestelmä:", napateksti(np.linalg.eigvals(koko), 1))
# @loppu erotus

# @alku kohina
# Anturien kohina: asema 1 mm ja kulma 2 mrad (keskihajonta).
KOHINA = (np.random.default_rng(4).normal(size=(round(6.0 / DT), 2))
          * np.array([1e-3, 2e-3]))
AJOT = {"koko tila mitattu": koe(None),
        "hidas havaitsija": koe(HITAAT),
        "nopea havaitsija": koe(NOPEAT)}
for nimi, (t, tilat, _, voimat) in AJOT.items():
    rivi = (f"{nimi:18} suurin voima {np.max(np.abs(voimat)):5.1f} N,"
            f" asettuu {asettumisaika(t, tilat):.1f} s")
    if nimi != "koko tila mitattu":
        navat = HITAAT if nimi.startswith("hidas") else NOPEAT
        melu = koe(navat, KOHINA)[3][round(4.0 / DT):]
        rivi += f", voiman hajonta kohinassa {np.std(melu):.2f} N"
    print(rivi)
# @loppu kohina
