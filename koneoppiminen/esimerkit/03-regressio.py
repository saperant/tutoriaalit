"""Lineaarinen regressio usealla piirteellä: oma ratkaisu ja kirjasto."""

import numpy as np
import numpy.typing as npt
from sklearn.linear_model import LinearRegression

Taulukko = npt.NDArray[np.float64]


# @alku data
def talot(n: int, rng: np.random.Generator) -> tuple[Taulukko, Taulukko]:
    """Piirteet: pinta-ala (m²), rakennusvuosi, sisälämpötila (°C).
    Vaste: lämmitysenergia (kWh vuodessa)."""
    ala = rng.uniform(60.0, 220.0, n)
    vuosi = rng.uniform(1950.0, 2020.0, n)
    sisa = rng.uniform(19.0, 24.0, n)
    energia = (2000.0 + 95.0 * ala - 60.0 * (vuosi - 1950.0)
               + 900.0 * (sisa - 21.0) + rng.normal(0.0, 1500.0, n))
    return np.column_stack([ala, vuosi, sisa]), energia
# @loppu data


# @alku sovitus
def sovita(x: Taulukko, y: Taulukko) -> Taulukko:
    """Palauttaa kertoimet [vakio, w1, ..., wd], jotka minimoivat
    neliöhäviön. Vakiotermi on ykkösten sarake piirrematriisissa."""
    a = np.column_stack([np.ones(len(x)), x])
    return np.asarray(np.linalg.lstsq(a, y, rcond=None)[0])


def ennusta(w: Taulukko, x: Taulukko) -> Taulukko:
    return np.asarray(w[0] + x @ w[1:], dtype=np.float64)
# @loppu sovitus


def selitysaste(ennuste: Taulukko, y: Taulukko) -> float:
    return float(1 - np.sum((y - ennuste) ** 2)
                 / np.sum((y - np.mean(y)) ** 2))


def main() -> None:
    rng = np.random.default_rng(3)
    x, y = talot(200, rng)
    x_testi, y_testi = talot(1000, rng)
    # @alku tulos
    w = sovita(x, y)
    print(f"kertoimet: ala {w[1]:.0f} kWh/m², vuosi {w[2]:.0f} kWh/v,"
          f" lämpö {w[3]:.0f} kWh/°C")
    virhe = float(np.sqrt(np.mean((ennusta(w, x_testi) - y_testi) ** 2)))
    print(f"testijoukko: RMSE {virhe:.0f} kWh,"
          f" selitysaste {selitysaste(ennusta(w, x_testi), y_testi):.2f}")
    # @loppu tulos
    # @alku kirjasto
    malli = LinearRegression().fit(x, y)
    ero = float(np.max(np.abs(malli.coef_ - w[1:]) / np.abs(w[1:])))
    print(f"scikit-learn: sama ratkaisu (suhteellinen ero < 1e-8:"
          f" {'kyllä' if ero < 1e-8 else 'ei'})")
    # @loppu kirjasto
    # @alku vakiointi
    # Kertoimia voi verrata keskenään vasta, kun piirteet ovat samassa
    # mittakaavassa: vähennetään keskiarvo ja jaetaan keskihajonnalla.
    ka, haj = x.mean(axis=0), x.std(axis=0)
    v = sovita((x - ka) / haj, y)
    print(f"vakioituina: ala {v[1]:.0f}, vuosi {v[2]:.0f},"
          f" lämpö {v[3]:.0f} kWh keskihajontaa kohden")
    # @loppu vakiointi


if __name__ == "__main__":
    main()
