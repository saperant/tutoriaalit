"""Sama luokittelutehtävä lineaarisella mallilla ja pienellä verkolla.

Kaksi lomittaista kaarta: suora ei erota luokkia, mutta verkko, jossa
on yksi kahdeksan neuronin piilokerros, erottaa. Verkon gradientti on
tässä kirjoitettu auki käsin. Luku 3 johtaa sen."""

import sys
from pathlib import Path

import numpy as np
import numpy.typing as npt

sys.path.insert(0, str(Path(__file__).resolve().parent / "04-pienverkko"))
from aineistot import kaaret  # noqa: E402

Taulukko = npt.NDArray[np.float64]


def sigmoidi(z: Taulukko) -> Taulukko:
    return np.asarray(1.0 / (1.0 + np.exp(-z)))


# @alku lineaarinen
def opeta_lineaarinen(x: Taulukko, y: Taulukko, askel: float,
                      kierrokset: int) -> tuple[Taulukko, float]:
    """Logistinen regressio gradienttimenetelmällä."""
    w, b = np.zeros(x.shape[1]), 0.0
    for _ in range(kierrokset):
        virhe = sigmoidi(x @ w + b) - y        # dL/dz
        w -= askel * x.T @ virhe / len(y)
        b -= askel * float(virhe.mean())
    return w, b
# @loppu lineaarinen


# @alku verkko
def ennusta(x: Taulukko, p: dict[str, Taulukko]) -> Taulukko:
    """Verkko: piilokerros (tanh) ja sen päällä logistinen regressio."""
    h = np.tanh(x @ p["W1"] + p["b1"])
    return sigmoidi(h @ p["w2"] + p["b2"])


def opeta_verkko(x: Taulukko, y: Taulukko, piilo: int, askel: float,
                 kierrokset: int,
                 rng: np.random.Generator) -> dict[str, Taulukko]:
    p = {"W1": rng.normal(0.0, 1.0, (x.shape[1], piilo)),
         "b1": np.zeros(piilo),
         "w2": rng.normal(0.0, 1.0, piilo) / np.sqrt(piilo),
         "b2": np.zeros(1)}
    for _ in range(kierrokset):
        h = np.tanh(x @ p["W1"] + p["b1"])
        virhe = (sigmoidi(h @ p["w2"] + p["b2"]) - y) / len(y)
        # Virhe viedään piilokerroksen läpi taaksepäin (ketjusääntö).
        piilovirhe = np.outer(virhe, p["w2"]) * (1.0 - h * h)
        p["w2"] -= askel * h.T @ virhe
        p["b2"] -= askel * virhe.sum()
        p["W1"] -= askel * x.T @ piilovirhe
        p["b1"] -= askel * piilovirhe.sum(axis=0)
    return p
# @loppu verkko


def osuvuus(p: Taulukko, y: Taulukko) -> float:
    return float(np.mean((p > 0.5) == (y > 0.5)))


def aineisto() -> tuple[Taulukko, Taulukko, Taulukko, Taulukko]:
    rng = np.random.default_rng(1)
    x, luokka = kaaret(400, 0.15, rng)
    y = luokka.astype(np.float64)
    return x[:300], y[:300], x[300:], y[300:]


# @alku ajo
def main() -> None:
    x, y, x_testi, y_testi = aineisto()
    w, b = opeta_lineaarinen(x, y, askel=0.5, kierrokset=2000)
    p = opeta_verkko(x, y, piilo=8, askel=0.5, kierrokset=2000,
                     rng=np.random.default_rng(2))
    lin = osuvuus(sigmoidi(x_testi @ w + b), y_testi)
    verkko = osuvuus(ennusta(x_testi, p), y_testi)
    print("malli                 parametreja  osuvuus (testi)")
    print(f"logistinen regressio  {w.size + 1:>11}  {lin:.2f}")
    maara = sum(a.size for a in p.values())
    print(f"verkko, 8 piiloneur.  {maara:>11}  {verkko:.2f}")
# @loppu ajo


if __name__ == "__main__":
    main()
