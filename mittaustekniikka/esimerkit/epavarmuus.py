"""Mittausepävarmuuden laskenta GUM-oppaan periaattein.

Mittausmalli on funktio y = f(x1, ..., xn). Jokaisella tulosuureella on
arvio ja standardiepävarmuus. Moduuli laskee yhdistetyn epävarmuuden
kahdella tavalla: herkkyyskertoimilla (epävarmuuden kasautumislaki) ja
Monte Carlo -simuloinnilla. Ajettuna suoraan moduuli laskee pienen
esimerkin.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]
Malli = Callable[[Sequence[Taulukko]], Taulukko]


# @alku jakaumat
def suorakaide(a: float) -> float:
    """Standardiepävarmuus, kun arvo on tasaisesti välillä -a...+a."""
    return a / math.sqrt(3.0)


def kolmio(a: float) -> float:
    """Standardiepävarmuus, kun arvot kasautuvat välin -a...+a keskelle."""
    return a / math.sqrt(6.0)


def todistus(laajennettu: float, k: float = 2.0) -> float:
    """Todistuksen laajennettu epävarmuus standardiepävarmuudeksi."""
    return laajennettu / k
# @loppu jakaumat


# @alku suure
@dataclass(frozen=True)
class Suure:
    """Tulosuureen arvio, standardiepävarmuus ja jakauman muoto."""

    nimi: str
    arvo: float
    u: float
    jakauma: str = "normaali"      # tai "suorakaide"
# @loppu suure


# @alku yhdista
def laske(malli: Malli, arvot: Sequence[float]) -> float:
    """Mallin arvo yhdessä pisteessä."""
    return float(malli([np.array([a]) for a in arvot])[0])


def herkkyydet(malli: Malli, suureet: Sequence[Suure]) -> list[float]:
    """Osittaisderivaatat df/dx_i keskeisdifferenssillä."""
    arvot = [s.arvo for s in suureet]
    tulos = []
    for i, s in enumerate(suureet):
        h = s.u / 10.0 if s.u > 0.0 else 0.0
        if h == 0.0:
            tulos.append(0.0)
            continue
        ylos = [*arvot[:i], arvot[i] + h, *arvot[i + 1:]]
        alas = [*arvot[:i], arvot[i] - h, *arvot[i + 1:]]
        tulos.append((laske(malli, ylos) - laske(malli, alas)) / (2.0 * h))
    return tulos


def yhdista(malli: Malli,
            suureet: Sequence[Suure]) -> tuple[float, float, list[float]]:
    """Palauttaa tuloksen y, yhdistetyn standardiepävarmuuden u_c ja kunkin
    tulosuureen osuuden c_i * u_i. Tulosuureet oletetaan
    riippumattomiksi."""
    y = laske(malli, [s.arvo for s in suureet])
    osuudet = [c * s.u for c, s in zip(herkkyydet(malli, suureet), suureet,
                                       strict=True)]
    return y, math.sqrt(sum(o * o for o in osuudet)), osuudet
# @loppu yhdista


# @alku montecarlo
def monte_carlo(malli: Malli, suureet: Sequence[Suure], n: int,
                siemen: int) -> Taulukko:
    """Arpoo tulosuureet jakaumistaan ja palauttaa mallin n arvoa."""
    rng = np.random.default_rng(siemen)
    otokset = []
    for s in suureet:
        if s.jakauma == "suorakaide":
            a = s.u * math.sqrt(3.0)
            otokset.append(rng.uniform(s.arvo - a, s.arvo + a, n))
        else:
            otokset.append(rng.normal(s.arvo, s.u, n))
    return malli(otokset)
# @loppu montecarlo


# @alku ilmoita
def ilmoita(arvo: float, laajennettu: float, yksikko: str) -> str:
    """Tulos ja laajennettu epävarmuus: epävarmuus kahdella merkitsevällä
    numerolla ja arvo samalle desimaalille."""
    if laajennettu <= 0.0:
        return f"{arvo:g} {yksikko}"
    desimaalit = max(0, 1 - math.floor(math.log10(laajennettu)))
    return (f"({arvo:.{desimaalit}f} ± {laajennettu:.{desimaalit}f}) "
            f"{yksikko}")
# @loppu ilmoita


# @alku budjetti
def tulosta_budjetti(suureet: Sequence[Suure], osuudet: Sequence[float],
                     yksikko: str) -> None:
    """Epävarmuusbudjetti taulukkona: suurin osuus näkyy heti."""
    varianssi = sum(o * o for o in osuudet)
    print(f"  {'suure':<22}{'u(x)':>11}{'c*u [' + yksikko + ']':>14}"
          f"{'osuus':>8}")
    for s, o in zip(suureet, osuudet, strict=True):
        osuus = 100.0 * o * o / varianssi if varianssi > 0.0 else 0.0
        print(f"  {s.nimi:<22}{s.u:>11.3g}{abs(o):>14.4f}{osuus:>7.1f}%")
    print(f"  {'yhdistetty u_c':<22}{'':>11}{math.sqrt(varianssi):>14.4f}")
# @loppu budjetti


if __name__ == "__main__":
    # Vastus jännitteen ja virran osamääränä: R = U / I.
    def vastus(x: Sequence[Taulukko]) -> Taulukko:
        return x[0] / x[1]

    tulot = [Suure("jännite U [V]", 5.012, 0.004),
             Suure("virta I [A]", 0.01002, suorakaide(0.00003),
                   "suorakaide")]
    r, u_c, osat = yhdista(vastus, tulot)
    tulosta_budjetti(tulot, osat, "ohm")
    print("tulos:", ilmoita(r, 2.0 * u_c, "ohm"), "(k = 2)")
    y = monte_carlo(vastus, tulot, 200_000, siemen=1)
    print(f"Monte Carlo: keskiarvo {y.mean():.2f}, hajonta {y.std():.2f}")
