"""Kalibrointikäyrä pienimmän neliösumman sovitteena ja sen epävarmuus."""

import numpy as np
import numpy.typing as npt
from paineanturi import todellinen

Taulukko = npt.NDArray[np.float64]
rng = np.random.default_rng(3)

# @alku mittaus
# Kuusi vertailupainetta, kussakin kolme lukemaa. Lukemissa on 2 mV:n
# kohina; vertailumittarin epävarmuus käsitellään erikseen.
vertailu = np.repeat(np.linspace(0.0, 10.0, 6), 3)
jannite = todellinen(vertailu) + rng.normal(0.0, 2e-3, vertailu.size)
# @loppu mittaus


# @alku sovita
def sovita(aste: int) -> tuple[Taulukko, Taulukko, float]:
    """Sovittaa paineen jännitteen polynomina. Palauttaa kertoimet,
    niiden kovarianssimatriisin ja jäännösten keskihajonnan."""
    kertoimet, kovarianssi = np.polyfit(jannite, vertailu, aste, cov=True)
    jaannokset = vertailu - np.polyval(kertoimet, jannite)
    hajonta = float(np.sqrt(np.sum(jaannokset**2)
                            / (vertailu.size - aste - 1)))
    return kertoimet, kovarianssi, hajonta


def ennusteen_u(u: float, kovarianssi: Taulukko) -> float:
    """Sovitekäyrän standardiepävarmuus kohdassa u: v^T C v."""
    aste = kovarianssi.shape[0] - 1
    v = np.array([u ** (aste - i) for i in range(aste + 1)])
    return float(np.sqrt(v @ kovarianssi @ v))
# @loppu sovita


# @alku vertailu
for aste, nimi in ((1, "suora"), (2, "toisen asteen polynomi")):
    kertoimet, kovarianssi, hajonta = sovita(aste)
    print(f"{nimi}: jäännösten keskihajonta {1e3 * hajonta:.1f} mbar")
    for paine in (5.0, 10.0, 12.0):
        u = float(todellinen(paine))
        arvio = float(np.polyval(kertoimet, u))
        huomio = "  (alueen ulkopuolella)" if paine > 10.0 else ""
        print(f"  {paine:4.1f} bar: virhe {1e3 * (arvio - paine):+6.1f} mbar,"
              f" sovitteen u {1e3 * ennusteen_u(u, kovarianssi):4.1f} mbar"
              f"{huomio}")
# @loppu vertailu
