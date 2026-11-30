# Konfiguraation latausjärjestys

Kun konfiguraatiota on monessa paikassa, tarvitaan **kiinteä
järjestys**, jolla päällekkäiset arvot ratkaistaan. Tavallinen
järjestys heikoimmasta vahvimpaan:

1. oletusarvot koodissa (aina saatavilla, sovellus käynnistyy ilman
   mitään asetuksia),
2. konfiguraatiotiedosto (esim. `config.json`),
3. ympäristömuuttujat (käyttöönoton asetus, esim. `KONFIG_PORTTI`),
4. komentoriviargumentit (yksittäinen ohitus, esim. `portti=9000`).

## Esimerkki

```{.python tiedosto="esimerkit/03-lataus.py"}
```

Konfiguraatiotiedosto kehitykseen:

```{.json tiedosto="esimerkit/03-dev.json"}
```

Ajo komentorivillä `python3 03-lataus.py 03-dev.json portti=9000`:

```{.tuloste tiedosto="esimerkit/03-lataus.odotettu"}
```

Tiedosto asetti portin 8081 ja login debug; argumentti yliajoi portin
9000:ksi. Ympäristömuuttuja olisi ollut niiden välissä.

## Käytännössä

- Älä käytä `.env`-tiedostoa tuotannossa — se on kehityksen apuväline.
  Lataa kehityksessä `.env` automaattisesti (esim. `python-dotenv`),
  mutta älä commitoi sitä.
- Tulosta käynnistyksessä konfiguraatio **ilman salaisuuksia**
  (tai vain avainten nimet), jotta virheet löytyvät lokista.
- Sama järjestys pitää dokumentoida README:een: miten sovellus
  käynnistetään paikallisesti.

## Itsearviointi

- Osaat nimetä latausjärjestyksen ja perustella, miksi argumentti on
  vahvin.
- Osaat toteuttaa kerrostetun latauksen ilman toistoa.
- Osaat selittää, miksi `.env` ei kuulu tuotantoon.
