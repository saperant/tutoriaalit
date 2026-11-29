"""Suhdemittaus: sillan herätteen ryömintä kumoutuu, kun AD-muuntimen
referenssi otetaan samasta jännitteestä."""

BITIT = 16
HERKKYYS = 2e-3          # V/V täydellä kuormalla (voima-anturin arvo)
VAHVISTUS = 100.0


# @alku suhde
def koodi(kuorma: float, herate: float, referenssi: float) -> int:
    """AD-muuntimen tulos, kun kuorma on osuus täydestä asteikosta."""
    jannite = kuorma * HERKKYYS * herate * VAHVISTUS
    return round(jannite / referenssi * (1 << BITIT))


print(f"{'heräte':>8}{'kiinteä 2,5 V':>15}{'virhe':>8}"
      f"{'referenssi = heräte / 2':>26}{'virhe':>8}")
nimellinen = koodi(0.5, 5.0, 2.5)
for herate in (5.000, 4.950, 5.100):
    kiintea = koodi(0.5, herate, 2.5)
    suhde = koodi(0.5, herate, herate / 2.0)
    print(f"{herate:>6.3f} V{kiintea:>15}"
          f"{100 * (kiintea / nimellinen - 1):>7.2f}%{suhde:>26}"
          f"{100 * (suhde / nimellinen - 1):>7.2f}%")
# @loppu suhde
