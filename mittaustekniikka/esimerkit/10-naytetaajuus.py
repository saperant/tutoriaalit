"""Näytetaajuuden valinta: verkkohurina laskostuu hitaaseen mittaukseen."""

import math

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]
FS = 10.0                # Hz, mittauksen näytetaajuus
HURINA = 20e-3           # V, verkkohurinan amplitudi
KESTO = 60.0             # s


# @alku nayte
def naytteet(verkko: float, integrointi: float, rc: float) -> Taulukko:
    """Tasajännite 1 V ja hurina näytteistettynä taajuudella FS.
    Ennen näytteenottoa voi olla RC-suodin (aikavakio rc) ja jokainen
    näyte voi olla keskiarvo ajalta `integrointi`."""
    t = np.arange(0.0, KESTO, 1.0 / FS)
    w = 2 * math.pi * verkko
    amplitudi = HURINA / math.sqrt(1.0 + (w * rc) ** 2)
    if integrointi > 0.0:
        x = math.pi * verkko * integrointi
        amplitudi *= abs(math.sin(x) / x)
    return np.asarray(1.0 + amplitudi * np.sin(w * t + 0.7))
# @loppu nayte


# @alku laskostuminen
def kuvaile(nimi: str, x: Taulukko) -> None:
    """Näytesarjan keskiarvon virhe ja vaihtelun suurin taajuuskomponentti."""
    spektri = np.abs(np.fft.rfft(x - x.mean()))
    taajuus = np.fft.rfftfreq(x.size, 1.0 / FS)[int(spektri.argmax())]
    vaihtelu = 1e3 * (x.max() - x.min()) / 2.0
    if vaihtelu < 0.01:
        taajuus = 0.0
    print(f"  {nimi:<28}{round(1e3 * (x.mean() - 1.0), 2) + 0.0:>+8.2f} mV"
          f"{vaihtelu:>9.2f} mV{taajuus:>8.2f} Hz")


print(f"  {'':<28}{'keskiarvon':>11}{'vaihtelun':>12}{'vaihtelun':>11}")
print(f"  {'':<28}{'virhe':>11}{'amplitudi':>12}{'taajuus':>11}")
kuvaile("verkko 50,00 Hz", naytteet(50.0, 0.0, 0.0))
kuvaile("verkko 50,05 Hz", naytteet(50.05, 0.0, 0.0))
kuvaile("50,05 Hz, RC-suodin 1,6 Hz", naytteet(50.05, 0.0, 0.1))
kuvaile("50,05 Hz, integrointi 20 ms", naytteet(50.05, 0.020, 0.0))
kuvaile("50,05 Hz, molemmat", naytteet(50.05, 0.020, 0.1))
# @loppu laskostuminen
