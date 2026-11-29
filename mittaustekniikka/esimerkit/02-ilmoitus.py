"""Mittaustuloksen ilmoittaminen: arvo, epävarmuus ja yksikkö."""

from epavarmuus import ilmoita

# @alku ilmoitus
TULOKSET = [(150.0234871, 0.3618, "°C"),
            (4.99871234, 0.00042, "V"),
            (1234.5678, 23.4, "ohm"),
            (0.000123456, 0.0000061, "A")]
for arvo, laajennettu, yksikko in TULOKSET:
    print(f"laskimesta {arvo!r:>14} ± {laajennettu!r:<8} ->"
          f" {ilmoita(arvo, laajennettu, yksikko)}")
# @loppu ilmoitus
