# Mittaustekniikka. Kohteet: ks. ../yhteiset/paketti.mk.
NIMI    := mittaustekniikka
KIELI   := python
RAKENNE := taito
include ../yhteiset/paketti.mk

# Kuvat (piirikaaviot schemdrawilla ja kuvaajat esimerkkien funktioista
# ja ngspicen tuloksista) tuotetaan skriptillä kuvat/piirra.py; kuvat
# commitoidaan.
.PHONY: kuvat
kuvat:
	python3 kuvat/piirra.py kuvat
