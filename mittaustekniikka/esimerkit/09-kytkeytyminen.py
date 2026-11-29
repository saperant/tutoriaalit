"""Häiriön kytkeytyminen: sähkökenttä hajakapasitanssin ja magneettikenttä
silmukan pinta-alan kautta."""

import math

from spice import lopeta, muotoile, simuloi, vertaa

tulos = simuloi("09-kytkeytyminen.cir")

# @alku kapasitiivinen
print("kapasitiivinen kytkeytyminen, 230 V ja 10 pF:")
OMEGA = 2 * math.pi * 50
for rs, simuloitu in zip((100.0, 10e3, 1e6, 100e6), tulos.sarjat["hurina"],
                         strict=True):
    # Jännitteenjako: Ck sarjassa, rinnan Rs, Rin ja Cin.
    r = 1.0 / (1.0 / rs + 1.0 / 10e6)
    z = r / complex(1.0, OMEGA * r * 100e-12)
    laskettu = 230.0 * abs(z / (z + 1.0 / complex(0.0, OMEGA * 10e-12)))
    vertaa(f"Rs {muotoile(rs, 'ohm')}", simuloitu, laskettu, "V")
print("suojatulla kaapelilla, Rs 1 Mohm:",
      muotoile(tulos.arvot["suojattu"], "V"))
# @loppu kapasitiivinen

# @alku induktiivinen
print("induktiivinen kytkeytyminen, 10 A:n virta 10 cm:n päässä:")
MYY0 = 4e-7 * math.pi
vuontiheys = MYY0 * 10.0 / (2 * math.pi * 0.10)          # B = u0 I / 2 pi r
for nimi, ala in (("johtimet 1 cm erillään, 1 m", 1e-2 * 1.0),
                  ("kierretty pari, jäännös 1 %", 1e-4 * 1.0)):
    jannite = OMEGA * vuontiheys * ala                    # U = w B A
    print(f"  {nimi:<30} {muotoile(jannite, 'V')}")
# @loppu induktiivinen
lopeta()
