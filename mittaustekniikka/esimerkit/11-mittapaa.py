"""Oskilloskoopin 10:1-mittapää: kompensointi ja kuormitus."""

import math

from spice import lopeta, simuloi, vertaa

C2 = 110e-12
tulos = simuloi("11-mittapaa.cir")

# @alku kompensointi
print("kanttiaallon reuna 10:1-mittapäällä (tulo 1 V):")
for c1, heti, lopuksi in zip((8e-12, 12.22e-12, 16e-12),
                             tulos.sarjat["heti"], tulos.sarjat["lopuksi"],
                             strict=True):
    # Reunalla jaon määräävät kondensaattorit, lopuksi vastukset.
    vertaa(f"C1 {1e12 * c1:.4g} pF", heti, c1 / (c1 + C2), "V", 0.02)
    tila = ("oikein" if abs(heti / lopuksi - 1) < 0.02 else
            "ylikompensoitu" if heti > lopuksi else "alikompensoitu")
    print(f"    reunan jälkeen {1e3 * heti:.0f} mV, lopuksi"
          f" {1e3 * lopuksi:.0f} mV: {tila}")
# @loppu kompensointi

# @alku kuormitus
print("mittapään kuorma 10 kohm:n lähteelle:")
for nimi, r, c in (("1:1", 1e6, 110e-12),
                   ("10:1", 10e6, 12.22e-12 * C2 / (12.22e-12 + C2))):
    kaista = 1.0 / (2 * math.pi * 10e3 * c)
    print(f"  {nimi:>5}: {r / 1e6:.0f} Mohm ja {1e12 * c:5.1f} pF,"
          f" kaista {kaista / 1e3:6.0f} kHz,"
          f" nousuaika {1e6 * 0.35 / kaista:5.2f} us")
# @loppu kuormitus

# @alku nousuaika
print("näytetty nousuaika 100 MHz:n oskilloskoopilla (oma 3,5 ns):")
for signaali in (1.0, 3.5, 10.0, 35.0):
    naytetty = math.hypot(signaali, 3.5)
    print(f"  signaali {signaali:5.1f} ns -> näyttö {naytetty:5.1f} ns"
          f" ({100 * (naytetty / signaali - 1):+.0f} %)")
# @loppu nousuaika
lopeta()
