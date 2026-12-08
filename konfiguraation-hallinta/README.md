# Sovelluksen konfiguraation hallinta

Konfiguraatio erillään koodista ja salaisuuksista (12-factor):
latausjärjestys, validointi käynnistyksessä (fail fast), ympäristöt ja
konfiguraation versiointi. Valmis dokumentti:
[konfiguraation-hallinta.pdf](https://saperant.github.io/tutoriaalit/materiaalit/konfiguraation-hallinta.pdf),
pikaopas:
[konfiguraation-hallinta-pikaopas.pdf](https://saperant.github.io/tutoriaalit/materiaalit/konfiguraation-hallinta-pikaopas.pdf).

Esitiedot: taito *Taustapalvelut*.

## Sisältö

1. Johdanto – mikä on konfiguraatio ja 12-factor
2. Koodi, konfiguraatio ja salaisuudet – kolme erittelyä
3. Latausjärjestys – oletus < tiedosto < env < argumentti
4. Validointi käynnistyksessä – fail fast
5. Ympäristöt ja ominaisuusliput
6. Versiointi ja muutosten tarkistus
7. Lopuksi – nyrkkisäännöt, harjoitustehtävät ja lähteet

## Esimerkit

Hakemistossa `esimerkit/` ajettavat Python-esimerkit odotetuilla
tulosteilla (`.odotettu`):

```text
make -C konfiguraation-hallinta testaa          # sama kuin CI
python3 konfiguraation-hallinta/esimerkit/03-lataus.py \
    konfiguraation-hallinta/esimerkit/03-dev.json portti=9000
```

Lisenssi: CC BY-SA 4.0.
