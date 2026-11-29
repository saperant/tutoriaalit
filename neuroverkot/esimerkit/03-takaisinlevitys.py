"""Monikerrosverkko ja takaisinlevitys matriisimuodossa.

Kaikki derivaatat on kirjoitettu auki. Gradientti tarkistetaan
numeerisesti ennen kuin verkkoa opetetaan."""

import sys
from pathlib import Path

import numpy as np
import numpy.typing as npt

sys.path.insert(0, str(Path(__file__).resolve().parent / "04-pienverkko"))
from aineistot import kaaret  # noqa: E402

Taulukko = npt.NDArray[np.float64]
Indeksit = npt.NDArray[np.intp]


def softmax(z: Taulukko) -> Taulukko:
    e = np.exp(z - z.max(axis=1, keepdims=True))
    return np.asarray(e / e.sum(axis=1, keepdims=True))


# @alku verkko
class Verkko:
    """Täysin kytketty verkko: tanh-piilokerrokset ja softmax-lähtö."""

    def __init__(self, koot: list[int], rng: np.random.Generator) -> None:
        self.w = [rng.normal(0.0, 1.0 / np.sqrt(a), (a, b))
                  for a, b in zip(koot, koot[1:], strict=False)]
        self.b = [np.zeros(b) for b in koot[1:]]

    def eteen(self, x: Taulukko) -> list[Taulukko]:
        """Palauttaa kaikkien kerrosten ulostulot: a[0] on syöte ja
        a[-1] luokkien todennäköisyydet."""
        a = [x]
        for w, b in zip(self.w[:-1], self.b[:-1], strict=True):
            a.append(np.tanh(a[-1] @ w + b))
        a.append(softmax(a[-1] @ self.w[-1] + self.b[-1]))
        return a

    def havio(self, x: Taulukko, y: Indeksit) -> float:
        p = self.eteen(x)[-1]
        return float(-np.log(p[np.arange(len(y)), y]).mean())
# @loppu verkko

    # @alku taakse
    def gradientti(self, x: Taulukko, y: Indeksit
                   ) -> tuple[list[Taulukko], list[Taulukko]]:
        """Takaisinlevitys: häviön derivaatat painojen ja vakiotermien
        suhteen kerros kerrallaan, viimeisestä ensimmäiseen."""
        a = self.eteen(x)
        n = len(y)
        delta = a[-1].copy()               # dL/dZ viimeisessä kerroksessa
        delta[np.arange(n), y] -= 1.0      # softmax + ristientropia: P - Y
        delta /= n
        dw: list[Taulukko] = []
        db: list[Taulukko] = []
        for k in reversed(range(len(self.w))):
            dw.insert(0, a[k].T @ delta)           # dL/dW = A^T delta
            db.insert(0, delta.sum(axis=0))        # dL/db = rivien summa
            if k > 0:
                da = delta @ self.w[k].T           # dL/dA = delta W^T
                delta = da * (1.0 - a[k] ** 2)     # tanh'(z) = 1 - a^2
        return dw, db
    # @loppu taakse


# @alku tarkistus
def suurin_suhteellinen_virhe(verkko: Verkko, x: Taulukko,
                              y: Indeksit, eps: float = 1e-6) -> float:
    """Vertaa takaisinlevityksen gradienttia keskeisdifferenssiin
    jokaisen painon ja vakiotermin kohdalla."""
    dw, db = verkko.gradientti(x, y)
    pahin = 0.0
    for parametri, analyyttinen in zip(verkko.w + verkko.b, dw + db,
                                       strict=True):
        for i in np.ndindex(*parametri.shape):
            alkuperainen = float(parametri[i])
            parametri[i] = alkuperainen + eps
            ylos = verkko.havio(x, y)
            parametri[i] = alkuperainen - eps
            alas = verkko.havio(x, y)
            parametri[i] = alkuperainen
            numeerinen = (ylos - alas) / (2 * eps)
            ero = abs(numeerinen - float(analyyttinen[i]))
            mitta = max(abs(numeerinen), abs(float(analyyttinen[i])), 1e-8)
            pahin = max(pahin, ero / mitta)
    return pahin
# @loppu tarkistus


# @alku opetus
def opeta(verkko: Verkko, x: Taulukko, y: Indeksit, askel: float,
          epookit: int, era: int, rng: np.random.Generator) -> list[float]:
    """Mini-erien stokastinen gradienttimenetelmä. Palauttaa häviön
    koko opetusjoukossa jokaisen epookin jälkeen."""
    kayra = []
    for _ in range(epookit):
        jarjestys = rng.permutation(len(y))
        for alku in range(0, len(y), era):
            i = jarjestys[alku:alku + era]
            dw, db = verkko.gradientti(x[i], y[i])
            for k in range(len(verkko.w)):
                verkko.w[k] -= askel * dw[k]
                verkko.b[k] -= askel * db[k]
        kayra.append(verkko.havio(x, y))
    return kayra
# @loppu opetus


def osuvuus(verkko: Verkko, x: Taulukko, y: Indeksit) -> float:
    return float(np.mean(verkko.eteen(x)[-1].argmax(axis=1) == y))


def main() -> None:
    rng = np.random.default_rng(1)
    x, y = kaaret(400, 0.15, rng)
    x_opetus, y_opetus, x_testi, y_testi = x[:300], y[:300], x[300:], y[300:]

    verkko = Verkko([2, 16, 16, 2], np.random.default_rng(2))
    virhe = suurin_suhteellinen_virhe(verkko, x_opetus[:20], y_opetus[:20])
    maara = sum(p.size for p in verkko.w + verkko.b)
    print(f"parametreja: {maara}")
    print("gradientin suurin suhteellinen virhe alle 1e-6:",
          "kyllä" if virhe < 1e-6 else "ei")
    print()
    kayra = opeta(verkko, x_opetus, y_opetus, askel=0.3, epookit=200,
                  era=32, rng=np.random.default_rng(3))
    print("epookki  häviö (opetus)")
    for epookki in (1, 10, 50, 200):
        print(f"{epookki:>7}  {kayra[epookki - 1]:.2f}")
    print(f"osuvuus: opetus {osuvuus(verkko, x_opetus, y_opetus):.2f},"
          f" testi {osuvuus(verkko, x_testi, y_testi):.2f}")


if __name__ == "__main__":
    main()
