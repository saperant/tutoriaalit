"""Yleismittarin tarkkuuserittely: ±(% lukemasta + numeroa)."""

import math

import numpy as np


# @alku erittely
def raja(lukema: float, alue: float, prosentti: float, numeroa: int,
         laskentoja: int = 2000) -> float:
    """Virheraja mittarille, jonka näyttö on `laskentoja` askelta
    alueella `alue`: prosenttiosuus lukemasta ja kiinteä määrä viimeisen
    numeron askelia."""
    askel = alue / laskentoja
    return prosentti / 100.0 * lukema + numeroa * askel


print(f"{'lukema':>9}{'alue':>8}{'virheraja':>12}{'suhteellinen':>14}"
      f"{'u (suorakaide)':>17}")
for lukema, alue in ((1.5, 2.0), (1.5, 20.0), (0.15, 2.0), (0.15, 0.2)):
    a = raja(lukema, alue, 0.5, 2)
    print(f"{lukema:>7.3f} V{alue:>6.1f} V{1e3 * a:>9.2f} mV"
          f"{100 * a / lukema:>12.2f} %{1e3 * a / math.sqrt(3):>14.2f} mV")
# @loppu erittely

# @alku tehollisarvo
# Halpa mittari tasasuuntaa, mittaa keskiarvon ja kertoo sen sinin
# muotokertoimella 1,111. Muilla aaltomuodoilla tulos on väärä.
t = np.linspace(0.0, 1.0, 100_000, endpoint=False)
aallot = {
    "sini": np.sin(2 * np.pi * t),
    "kanttiaalto": np.sign(np.sin(2 * np.pi * t)),
    "kolmioaalto": 2 * np.abs(2 * (t - np.floor(t + 0.5))) - 1,
    "pulssi 10 %": np.where(t < 0.1, 1.0, 0.0),
}
print(f"{'aaltomuoto':<14}{'tehollisarvo':>14}{'keskiarvomittari':>18}"
      f"{'virhe':>9}")
for nimi, x in aallot.items():
    vaihto = x - x.mean()                     # vaihtojännitealue: vain AC
    tehollinen = float(np.sqrt(np.mean(vaihto**2)))
    naytto = float(np.mean(np.abs(vaihto)) * np.pi / (2 * np.sqrt(2)))
    print(f"{nimi:<14}{tehollinen:>12.3f} V{naytto:>16.3f} V"
          f"{round(100 * (naytto / tehollinen - 1), 1) + 0.0:>+8.1f} %")
# @loppu tehollisarvo
