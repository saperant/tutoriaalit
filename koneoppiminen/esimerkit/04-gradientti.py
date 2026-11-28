"""Gradienttimenetelmä neliöhäviölle: askelpituus ja skaalaus."""

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]


def aineisto(rng: np.random.Generator) -> tuple[Taulukko, Taulukko]:
    """Kaksi piirrettä eri mittakaavoissa: pinta-ala (m²) ja huoneluku."""
    n = 200
    ala = rng.uniform(20.0, 120.0, n)
    huoneet = np.clip(np.round(ala / 30 + rng.normal(0, 0.7, n)), 1, 6)
    y = 300.0 + 12.0 * ala + 40.0 * huoneet + rng.normal(0.0, 60.0, n)
    return np.column_stack([ala, huoneet]), y


# @alku gradientti
def havio(a: Taulukko, y: Taulukko, w: Taulukko) -> float:
    return float(np.mean((a @ w - y) ** 2) / 2)


def gradientti(a: Taulukko, y: Taulukko, w: Taulukko) -> Taulukko:
    """Neliöhäviön gradientti: (1/n) A^T (A w - y)."""
    return np.asarray(a.T @ (a @ w - y) / len(y))
# @loppu gradientti


# @alku laskeutuminen
def laskeudu(a: Taulukko, y: Taulukko, askel: float, raja: float,
             enintaan: int = 200_000) -> tuple[Taulukko, int]:
    """Toistaa w <- w - askel * gradientti, kunnes häviö on korkeintaan
    raja-arvon verran minimin yläpuolella. Palauttaa kierrosten määrän."""
    paras = havio(a, y, np.linalg.lstsq(a, y, rcond=None)[0])
    w = np.zeros(a.shape[1])
    for kierros in range(1, enintaan + 1):
        w = w - askel * gradientti(a, y, w)
        h = havio(a, y, w)
        if not np.isfinite(h) or h > 1e30:
            return w, -1                      # hajaantui
        if h - paras <= raja * paras:
            return w, kierros
    return w, enintaan
# @loppu laskeutuminen


def suurin_askel(a: Taulukko) -> float:
    """Hessen matriisin A^T A / n suurin ominaisarvo L antaa rajan 2/L."""
    return float(2 / np.linalg.eigvalsh(a.T @ a / len(a))[-1])


def main() -> None:
    rng = np.random.default_rng(11)
    x, y = aineisto(rng)
    ykkoset = np.ones((len(x), 1))
    # @alku askel
    vakioitu = np.hstack([ykkoset, (x - x.mean(axis=0)) / x.std(axis=0)])
    raja = suurin_askel(vakioitu)
    print(f"vakioidut piirteet: askeleen yläraja 2/L = {raja:.2f}")
    for kerroin in (0.05, 0.5, 0.95, 1.05):
        _, kierrokset = laskeudu(vakioitu, y, kerroin * raja, 1e-6)
        tulos = "hajaantuu" if kierrokset < 0 else f"{kierrokset} kierrosta"
        print(f"  askel {kerroin:4.2f} x raja: {tulos}")
    # @loppu askel
    # @alku skaalaus
    raaka = np.hstack([ykkoset, x])
    for nimi, a in (("raa'at piirteet", raaka), ("vakioidut", vakioitu)):
        ehtoluku = float(np.linalg.cond(a.T @ a))
        _, kierrokset = laskeudu(a, y, 0.5 * suurin_askel(a), 1e-6)
        maara = str(kierrokset) if kierrokset < 200_000 else "yli 200 000"
        print(f"{nimi:16s} ehtoluku {ehtoluku:8.0f}, kierroksia {maara}")
    # @loppu skaalaus


if __name__ == "__main__":
    main()
