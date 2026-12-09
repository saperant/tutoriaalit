"""Wheatstonen silta: pieni resistanssin muutos jännitteeksi."""

from spice import lopeta, simuloi, vertaa

VEX = 5.0
R = 350.0
LISAT = (0.0, 0.07, 0.35, 0.7, 3.5, 35.0)      # ohm, kuten netlistassa


# @alku kaavat
def neljannes(x: float) -> float:
    """Yksi aktiivinen haara, x = dR/R: lähtö ei ole aivan lineaarinen."""
    return VEX * x / (2.0 * (2.0 + x))


def puoli(x: float) -> float:
    """Kaksi aktiivista haaraa vastakkaisin merkein: tarkasti lineaarinen."""
    return VEX * x / 2.0


def koko(x: float) -> float:
    """Neljä aktiivista haaraa: suurin herkkyys ja lineaarinen."""
    return VEX * x
# @loppu kaavat


# @alku simulointi
tulos = simuloi("06-silta.cir")
print("neljännessilta, simuloitu ja laskettu:")
for lisa, simuloitu in zip(LISAT[1:], tulos.sarjat["ulos"][1:], strict=True):
    vertaa(f"dR {lisa:g} ohm", simuloitu, neljannes(lisa / R), "V")
# @loppu simulointi

# @alku lineaarisuus
print(f"{'dR/R':>8}{'neljännes':>12}{'lin. likiarvo':>15}{'virhe':>8}"
      f"{'puoli':>10}{'koko':>10}")
for lisa in LISAT[1:]:
    x = lisa / R
    tarkka, likiarvo = neljannes(x), VEX * x / 4.0
    print(f"{100 * x:>6.2f} %{1e3 * tarkka:>9.3f} mV"
          f"{1e3 * likiarvo:>12.3f} mV{100 * (likiarvo / tarkka - 1):>7.2f}%"
          f"{1e3 * puoli(x):>7.2f} mV{1e3 * koko(x):>7.2f} mV")
# @loppu lineaarisuus
lopeta()
