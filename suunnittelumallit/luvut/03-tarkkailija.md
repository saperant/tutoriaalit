# Tarkkailija

**Tarkkailija** määrittelee yhden-moneen-riippuvuuden: kun kohde
muuttuu, kaikki rekisteröidyt tarkkailijat saavat ilmoituksen.

Käytä, kun yhden olion muutoksen on päivitettävä monia muita olioita
ja etukäteen ei tiedetä, montako niitä on (esim. mittari ja sen
lokittaja, hälytys ja näyttö).

## Esimerkki: lämpömittari

```{.python tiedosto="esimerkit/03-tarkkailija.py"}
```

```{.tuloste tiedosto="esimerkit/03-tarkkailija.odotettu"}
```

Mittari ei tunne tarkkailijoitaan — se vain kutsuu rekisteröityjä
funktioita. Uuden tarkkailijan lisääminen on yksi rivi.

## Milloin ei käytetä

Jos tarkkailijoita on aina tasan yksi ja suhde on kiinteä, suora
kutsu riittää. Tarkkailija voi myös tehdä virtausketjusta vaikean
seurata: joskus eksplisiittinen kutsu on selkeämpi.

## Käytännössä

- Anna tarkkailijan rekisteröityä ja poistua myös kesken ilmoituksen
  (tai ainakin dokumentoi, ettei se ole turvallista).
- Pythonissa tarkkailija voi olla pelkkä funktio (kuten esimerkissä)
  tai olio, jolla on `paivita`-metodi.
- Älä anna tarkkailijan muokata kohdetta ilmoituksen aikana — se
  johtaa helposti loputtomaan silmukkaan.

## Itsearviointi

- Osaat selittää yhden-moneen-riippuvuuden ja sen, miksi kohde ei
  saa tuntea tarkkailijoitaan.
- Osaat toteuttaa tarkkailijan Pythonin funktioilla.
- Osaat nimetä tilanteen, jossa tarkkailija on liiallinen.
