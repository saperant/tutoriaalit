"""PI-säädin kokonaisluvuilla: kvantisointi ja integraattorin tarkkuus."""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent / "03-saatopiiri"))
from saatopiiri import UUNI, Prosessi  # noqa: E402

H, KESTO = 1.0, 3000.0
KP, TI = 1.3, 106.0
ADC, PWM = 0.25, 0.1          # mittauksen (°C) ja ohjauksen (%) askel
ASETUS = round(100.0 / ADC)   # asetusarvo mittauksen askelina


# @alku kokonaisluku
class KokonaislukuPi:
    """PI-säädin, jonka kaikki suureet ovat kokonaislukuja.

    Virhe on mittauksen askelina ja ohjaus PWM-askelina. Kertoimet ovat
    kiinteän pilkun lukuja, joissa on `bitit` murto-osan bittiä. Jos
    `tarkka` on tosi, myös integraattorissa on murtobitit; muuten
    jokainen lisäys katkaistaan kokonaisiksi PWM-askeliksi.
    """

    def __init__(self, bitit: int, tarkka: bool = True) -> None:
        skaala = (ADC / PWM) * (1 << bitit)
        self.bitit, self.tarkka = bitit, tarkka
        self.kp = round(KP * skaala)
        self.ki = round(KP * H / TI * skaala)
        self.integraali = 0

    def askel(self, asetus: int, mittaus: int) -> int:
        virhe = asetus - mittaus
        if self.tarkka:
            self.integraali += self.ki * virhe
        else:
            self.integraali += (self.ki * virhe >> self.bitit) << self.bitit
        ohjaus = (self.kp * virhe + self.integraali) >> self.bitit
        return min(max(ohjaus, 0), round(100.0 / PWM))
# @loppu kokonaisluku


def koe(bitit: int, tarkka: bool = True) -> tuple[float, float, int]:
    """Palauttaa keskivirheen ja vaihteluvälin (°C) sekä kertoimen Ki."""
    uuni, saadin = Prosessi(UUNI, H), KokonaislukuPi(bitit, tarkka)
    lampo, historia = 0.0, []
    for _ in range(round(KESTO / H)):
        historia.append(lampo)
        ohjaus = saadin.askel(ASETUS, round(lampo / ADC))
        lampo = uuni.askel(ohjaus * PWM)
    loppu = np.array(historia[-500:])
    return (100.0 - float(np.mean(loppu)), float(np.ptp(loppu)), saadin.ki)


for bitit, tarkka in ((4, True), (8, True), (16, True), (16, False)):
    virhe, vaihtelu, ki = koe(bitit, tarkka)
    nimi = f"{bitit} murtobittiä" + ("" if tarkka else ", katkaisu")
    print(f"{nimi:24} Ki = {ki:4d},"
          f" keskivirhe {round(virhe, 2) + 0.0:5.2f} °C,"
          f" vaihtelu {vaihtelu:.2f} °C")
