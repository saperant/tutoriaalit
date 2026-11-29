# Neuroverkot ja syväoppiminen. Kohteet: ks. ../yhteiset/paketti.mk.
NIMI    := neuroverkot
KIELI   := python
RAKENNE := taito
include ../yhteiset/paketti.mk

# Kuvat tuotetaan skriptillä kuvat/piirra.py; kuvat commitoidaan.
.PHONY: kuvat
kuvat:
	PYTHONDONTWRITEBYTECODE=1 python3 kuvat/piirra.py kuvat
