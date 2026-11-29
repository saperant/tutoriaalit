"""Maasilmukka: maiden välinen häiriöjännite yksipäisessä ja
differentiaalisessa mittauksessa."""

from spice import simuloi

tulos = simuloi("09-maasilmukka.cir").sarjat

# @alku silmukka
print(f"{'mittaus':<18}{'signaali 10 mV':>16}{'häiriö 100 mV':>16}"
      f"{'häiriö/signaali':>18}")
for nimi, solmu in (("yksipäinen", "v(ina)"), ("differentiaalinen",
                                               "v(ub)")):
    signaali, hairio = tulos[solmu]
    print(f"{nimi:<18}{1e3 * signaali:>13.3f} mV{1e3 * hairio:>13.3f} mV"
          f"{100 * abs(hairio / signaali):>16.1f} %")
# @loppu silmukka
