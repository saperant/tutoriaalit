"""Yhteismuotoinen häiriö erovahvistimessa: vastusten sovitus ratkaisee."""

import math

from spice import simuloi

tulos = simuloi("07-yhteismuoto.cir").sarjat

# @alku cmrr
print(f"{'kytkentä':<22}{'A_ero':>8}{'A_yht':>10}{'CMRR':>9}"
      f"{'1 V hurina näkyy kuin':>24}")
for nimi, solmu in (("sovitetut vastukset", "v(u1)"),
                    ("R4 +1 %", "v(u2)"),
                    ("lähteessä 100 ohm", "v(u3)")):
    ero, yhteinen = tulos[solmu]
    a_ero = ero / 10e-3
    a_yht = abs(yhteinen) / 1.0
    # Ihanteellisessa piirissä A_yht on nolla; rajataan näytettävä arvo.
    cmrr = min(120.0, 20 * math.log10(a_ero / max(a_yht, 1e-12)))
    merkki = ">" if cmrr >= 120.0 else " "
    print(f"{nimi:<22}{a_ero:>8.3f}{a_yht:>10.5f}{merkki:>3}{cmrr:>4.0f} dB"
          f"{1e3 * a_yht / a_ero:>17.2f} mV ero")
# @loppu cmrr
print(f"nyrkkisääntö (1 + G) / toleranssi: "
      f"{20 * math.log10(11 / 0.01):.0f} dB")
