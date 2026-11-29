"""Anturin virhelähteitä: itselämpeneminen, kuormitus ja hystereesi."""

import numpy as np
from anturit import pt100_vastus

# @alku itselampo
# Mittausvirta lämmittää anturia: P = I^2 R. Datalehti ilmoittaa, montako
# astetta anturi lämpenee milliwattia kohden (tässä 0,2 °C/mW ilmassa).
LAMPENEMA = 0.2          # °C/mW
KOHINA = 2e-6            # V, jännitemittauksen kohina
r = float(pt100_vastus(100.0))
herkkyys = float(pt100_vastus(100.5) - pt100_vastus(99.5))   # ohm/°C
print(f"{'virta':>7}{'teho':>10}{'lämpenemä':>11}{'kohina':>10}")
for virta in (0.1e-3, 1e-3, 5e-3, 10e-3):
    teho_mw = 1e3 * virta**2 * r
    kohina_asteina = KOHINA / (virta * herkkyys)
    print(f"{1e3 * virta:>5.1f} mA{teho_mw:>7.3f} mW"
          f"{LAMPENEMA * teho_mw:>8.3f} °C{kohina_asteina:>7.3f} °C")
# @loppu itselampo

# @alku kuormitus
# Anturin lähtöresistanssi ja mittarin tuloresistanssi muodostavat
# jännitteenjaon: lukema on aina liian pieni.
print(f"{'lähde':>12}{'mittari':>12}{'virhe':>10}")
for lahde, mittari in ((100.0, 10e6), (10e3, 10e6), (1e6, 10e6),
                       (10e3, 100e3)):
    virhe = mittari / (lahde + mittari) - 1.0
    print(f"{lahde / 1e3:>7.1f} kohm{mittari / 1e6:>7.1f} Mohm"
          f"{100 * virhe:>8.3f} %")
# @loppu kuormitus

# @alku hystereesi
# Hystereesi: lukema riippuu siitä, kummasta suunnasta pisteeseen tultiin.
# Malli: lähtö seuraa tuloa vasta, kun muutos ylittää välyksen.
VALYS = 0.4              # % täydestä asteikosta
ylos = np.linspace(0.0, 100.0, 11)
tulo = np.concatenate([ylos, ylos[-2::-1]])
lahto = np.empty_like(tulo)
tila = 0.0
for i, x in enumerate(tulo):
    tila = min(max(tila, x - VALYS / 2), x + VALYS / 2)
    lahto[i] = tila
keskella_ylos = float(lahto[5])
keskella_alas = float(lahto[15])
print(f"50 %:n kohdalla noustessa {keskella_ylos:.2f} %, laskiessa"
      f" {keskella_alas:.2f} %, ero {keskella_alas - keskella_ylos:.2f} %")
# @loppu hystereesi
