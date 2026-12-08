# Kansainvälistys ja lokalisaatio

Kansainvälistys (i18n) ja lokalisaatio (l10n): Unicode ja normalisointi,
viestiluettelot, CLDR-monikot, ajat ja aikavyöhykkeet, luvut ja raha
sekä kielineuvottelu (`Accept-Language`, BCP 47). Valmis dokumentti:
[kansainvalistys.pdf](https://saperant.github.io/tutoriaalit/materiaalit/kansainvalistys.pdf),
pikaopas:
[kansainvalistys-pikaopas.pdf](https://saperant.github.io/tutoriaalit/materiaalit/kansainvalistys-pikaopas.pdf).

Esitiedot: taidot *Python* ja *Tietoverkot*.

## Sisältö

1. Johdanto – i18n vs l10n ja missä se näkyy
2. Unicode – UTF-8, normalisointi, kirjainkoko
3. Viestiluettelo – avaimet, parametrit, oletuskieli
4. Monikot – CLDR-säännöt kielikohtaisesti
5. Päivämäärät ja ajat – UTC, aikavyöhykkeet, kesäaika
6. Luvut ja raha – Decimal, aluekohtaiset muodot
7. Kielivalinta – Accept-Language, q-arvot, BCP 47
8. Lopuksi – nyrkkisäännöt, harjoitustehtävät ja lähteet

## Esimerkit

Hakemistossa `esimerkit/` yksi ajettava esimerkki lukuja kohden
(`02-unicode.py` … `07-neuvottelu.py`), jokaisella odotettu tuloste
(`.odotettu`-tiedosto):

```text
make -C kansainvalistys testaa                  # sama kuin CI
python3 kansainvalistys/esimerkit/07-neuvottelu.py
```

Lisenssi: CC BY-SA 4.0.
