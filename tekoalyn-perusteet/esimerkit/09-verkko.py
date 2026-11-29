"""Bayes-verkko: hitaan palvelimen syyt ja havainnot."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "kirjasto"))
from bayes import kysy, palvelinverkko, yhteis  # noqa: E402

verkko = palvelinverkko()

# @alku koko
# Verkko tarvitsee 1 + 1 + 4 + 2 + 2 lukua, täysi yhteisjakauma 2^5 - 1.
lukuja = sum(len(taulu) for taulu in verkko.taulut.values())
print(f"verkon parametreja {lukuja}, täydessä taulussa {2 ** 5 - 1}")
tilanne = {"kuorma": False, "levyvika": True, "hidas": True,
           "halytys": True, "lokivirhe": True}
print(f"P(ei kuormaa, levyvika, hidas, hälytys, lokivirhe)"
      f" = {yhteis(verkko, tilanne):.6f}")
# @loppu koko

# @alku kyselyt
print(f"{'havainnot':34s} {'P(kuorma)':>10s} {'P(levyvika)':>12s}")
KYSELYT: list[tuple[str, dict[str, bool]]] = [
    ("ei havaintoja", {}),
    ("hälytys", {"halytys": True}),
    ("hälytys ja lokivirhe", {"halytys": True, "lokivirhe": True}),
    ("hälytys, ei lokivirhettä", {"halytys": True, "lokivirhe": False}),
    ("hälytys ja kuormapiikki", {"halytys": True, "kuorma": True}),
]
for nimi, havainnot in KYSELYT:
    kuorma = (1.0 if havainnot.get("kuorma") else
              kysy(verkko, "kuorma", havainnot))
    levy = kysy(verkko, "levyvika", havainnot)
    print(f"{nimi:34s} {kuorma:10.3f} {levy:12.3f}")
# @loppu kyselyt

# @alku riippumattomuus
# Syyt ovat riippumattomia, kunnes yhteinen seuraus havaitaan.
print("\nP(levyvika | kuorma)          ="
      f" {kysy(verkko, 'levyvika', {'kuorma': True}):.3f}")
print("P(levyvika | hidas)           ="
      f" {kysy(verkko, 'levyvika', {'hidas': True}):.3f}")
print("P(levyvika | hidas, kuorma)   ="
      f" {kysy(verkko, 'levyvika', {'hidas': True, 'kuorma': True}):.3f}")
# Hälytys riippuu levyviasta vain hitauden kautta.
print("P(hälytys | hidas)            ="
      f" {kysy(verkko, 'halytys', {'hidas': True}):.3f}")
print("P(hälytys | hidas, levyvika)  ="
      f" {kysy(verkko, 'halytys', {'hidas': True, 'levyvika': True}):.3f}")
# @loppu riippumattomuus
