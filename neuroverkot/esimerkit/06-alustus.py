"""Alustus ratkaisee, kulkeeko signaali syvän verkon läpi.

Mitataan aktivaatioiden hajonta eteenpäin ja gradientin suuruus
taaksepäin 30-kerroksisessa verkossa eri alkupainoilla. Lopuksi
näytetään, miksi kaikkia painoja ei voi alustaa samaan arvoon."""

import sys
from pathlib import Path

import numpy as np
import numpy.typing as npt

sys.path.insert(0, str(Path(__file__).resolve().parent / "04-pienverkko"))
from pienverkko import SGD, Tensori, neliovirhe  # noqa: E402

Taulukko = npt.NDArray[np.float64]

SYVYYS = 30
LEVEYS = 128


# @alku mittaus
def mittaa(aktivointi: str, kerroin: float
           ) -> tuple[list[float], list[float]]:
    """Rakentaa verkon, jonka painojen varianssi on kerroin / leveys.
    Palauttaa kerroksittain aktivaatioiden hajonnan ja häviön
    gradientin normin kerroksen ulostulon suhteen."""
    rng = np.random.default_rng(0)
    painot = [Tensori(rng.normal(0.0, np.sqrt(kerroin / LEVEYS),
                                 (LEVEYS, LEVEYS)))
              for _ in range(SYVYYS)]
    h = Tensori(rng.normal(size=(256, LEVEYS)))
    kerrokset = []
    for w in painot:
        z = h @ w
        h = z.relu() if aktivointi == "relu" else z.tanh()
        kerrokset.append(h)
    # Häviö on ulostulon lineaarinen funktio, joten viimeisen kerroksen
    # gradientti on sama kaikilla alustuksilla.
    suunta = Tensori(rng.normal(size=LEVEYS))
    (h * suunta).summa().taaksepain()
    hajonnat = [float(k.arvo.std()) for k in kerrokset]
    normit = [float(np.linalg.norm(k.grad)) for k in kerrokset]
    return hajonnat, normit
# @loppu mittaus


# @alku symmetria
def symmetria(alkuarvo: float | None) -> tuple[int, float]:
    """Opettaa verkon 1-8-1 sovittamaan sinikäyrän. Jos alkuarvo on
    annettu, kaikki painot alustetaan siihen. Palauttaa erilaisten
    piiloneuronien määrän ja lopullisen häviön."""
    rng = np.random.default_rng(1)
    x = np.linspace(-2.0, 2.0, 64).reshape(-1, 1)
    y = np.sin(2.0 * x)
    if alkuarvo is None:
        w1 = Tensori(rng.normal(0.0, 1.0, (1, 8)))
        w2 = Tensori(rng.normal(0.0, 0.35, (8, 1)))
    else:
        w1 = Tensori(np.full((1, 8), alkuarvo))
        w2 = Tensori(np.full((8, 1), alkuarvo))
    b1 = Tensori(np.zeros(8))
    optimoija = SGD([w1, b1, w2], askel=0.05)
    for _ in range(3000):
        optimoija.nollaa()
        havio = neliovirhe(((Tensori(x) @ w1 + b1).tanh()) @ w2, y)
        havio.taaksepain()
        optimoija.paivita()
    erilaisia = len(np.unique(np.round(w1.arvo, 6)))
    return erilaisia, float(havio.arvo)
# @loppu symmetria


def main() -> None:
    print("aktivointi  varianssi    hajonta kerroksessa     "
          "gradientti: kerros 1")
    print("                           1       10       30  "
          "suhteessa kerrokseen 30")
    for aktivointi, kerroin, nimi in (
            ("tanh", 0.5, "0.5/n"),
            ("tanh", 1.0, "1/n (Xavier)"),
            ("tanh", 4.0, "4/n"),
            ("relu", 1.0, "1/n"),
            ("relu", 2.0, "2/n (He)"),
            ("relu", 4.0, "4/n")):
        h, g = mittaa(aktivointi, kerroin)
        print(f"{aktivointi:<10}  {nimi:<12}"
              f"{h[0]:>6.2f} {h[9]:>8.1e} {h[29]:>8.1e}"
              f"  {g[0] / g[29]:>22.0e}")
    print()
    print("alustus          erilaisia piiloneuroneita  häviö")
    for nimi, alkuarvo in (("kaikki nollia", 0.0), ("kaikki 0.5", 0.5),
                           ("satunnainen", None)):
        erilaisia, havio = symmetria(alkuarvo)
        print(f"{nimi:<16} {erilaisia:>25}  {havio:.2f}")


if __name__ == "__main__":
    main()
