"""Jakauman muutos: malli toimii vain siellä, mistä se on nähnyt dataa."""

import numpy as np
import numpy.typing as npt
from scipy.stats import ks_2samp

Taulukko = npt.NDArray[np.float64]


def lampopumppu(lampo: Taulukko, rng: np.random.Generator) -> Taulukko:
    """Lämpöpumpun sähköteho (kW) ulkolämpötilan funktiona: hyötysuhde
    heikkenee pakkasella, joten riippuvuus on käyrä."""
    return np.asarray(2.0 - 0.12 * lampo + 0.006 * lampo ** 2
                      + rng.normal(0.0, 0.15, len(lampo)))


def main() -> None:
    rng = np.random.default_rng(51)
    # @alku koe
    syksy = rng.uniform(0.0, 15.0, 300)           # opetusaineisto
    w = np.polyfit(syksy, lampopumppu(syksy, rng), 1)
    print("jakso         lämpötilat      RMSE (kW)  KS-testin p-arvo")
    for nimi, ala, yla in (("syksy (uusi)", 0.0, 15.0),
                           ("alkutalvi", -8.0, 8.0),
                           ("pakkasjakso", -25.0, -10.0)):
        lampo = rng.uniform(ala, yla, 300)
        virhe = np.polyval(w, lampo) - lampopumppu(lampo, rng)
        p = float(ks_2samp(syksy, lampo).pvalue)
        print(f"{nimi:13s} {ala:5.0f} ... {yla:3.0f} °C  "
              f"{float(np.sqrt(np.mean(virhe ** 2))):8.2f}"
              f"  {'< 0.001' if p < 0.001 else f'{p:.2f}'}")
    # @loppu koe


if __name__ == "__main__":
    main()
