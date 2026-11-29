"""NTC-termistorin kalibrointi: beeta-malli kahdesta pisteestä ja
Steinhartin ja Hartin yhtälö kolmesta."""

import numpy as np
import numpy.typing as npt
from anturit import T0, ntc_lampotila, steinhart_hart

Taulukko = npt.NDArray[np.float64]


# @alku totuus
def termistori(t: npt.ArrayLike) -> Taulukko:
    """Simulaation "oikea" termistori: 10 kohm, jonka käyrässä on myös
    toisen asteen termi. Resistanssi haetaan puolittamalla."""
    kelvin = np.asarray(t, dtype=np.float64) + T0
    ala, yla = np.full_like(kelvin, 4.0), np.full_like(kelvin, 14.0)
    for _ in range(60):
        x = (ala + yla) / 2.0
        liian_pieni = (1.200414e-3 + 2.3540e-4 * x - 1.0e-6 * x**2
                       + 9.0e-8 * x**3) < 1.0 / kelvin
        ala = np.where(liian_pieni, x, ala)
        yla = np.where(liian_pieni, yla, x)
    return np.asarray(np.exp((ala + yla) / 2.0))
# @loppu totuus


# @alku beeta
def beeta_kahdesta(t1: float, t2: float) -> tuple[float, float]:
    """Beeta ja R25 kahdesta kalibrointipisteestä."""
    r1, r2 = float(termistori(t1)), float(termistori(t2))
    beeta = np.log(r1 / r2) / (1.0 / (t1 + T0) - 1.0 / (t2 + T0))
    r25 = r1 * np.exp(beeta * (1.0 / 298.15 - 1.0 / (t1 + T0)))
    return float(beeta), float(r25)
# @loppu beeta


# @alku kolme
def steinhart_kolmesta(pisteet: tuple[float, float, float]) -> Taulukko:
    """Kertoimet a, b ja c kolmesta pisteestä: lineaarinen yhtälöryhmä."""
    ln_r = np.log(termistori(pisteet))
    matriisi = np.column_stack([np.ones(3), ln_r, ln_r**3])
    return np.linalg.solve(matriisi, 1.0 / (np.array(pisteet) + T0))
# @loppu kolme


# @alku virheet
lampotilat = np.linspace(0.0, 100.0, 201)
vastukset = termistori(lampotilat)
print(f"R(25 °C) = {float(termistori(25.0)):.0f} ohm")

beeta, r25 = beeta_kahdesta(25.0, 85.0)
virhe_b = ntc_lampotila(vastukset, r25, beeta) - lampotilat
print(f"beeta-malli pisteistä 25 ja 85 °C: B = {beeta:.0f} K")
print(f"  virhe 0...100 °C: {virhe_b.min():+.2f} ... {virhe_b.max():+.2f} °C")

a, b, c = steinhart_kolmesta((0.0, 50.0, 100.0))
virhe_s = steinhart_hart(vastukset, a, b, c) - lampotilat
print(f"Steinhart–Hart pisteistä 0, 50 ja 100 °C:"
      f" a = {a:.4e}, b = {b:.4e}, c = {c:.3e}")
print(f"  virhe 0...100 °C: {virhe_s.min():+.3f} ... {virhe_s.max():+.3f} °C")
# @loppu virheet
