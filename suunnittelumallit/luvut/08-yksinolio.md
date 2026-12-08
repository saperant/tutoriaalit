# Yksinäisolio ja moduuli

**Yksinäisolio** varmistaa, että luokasta on olemassa vain yksi
ilmentymä, ja tarjoaa siihen globaalin pääsyn.

Käytä harkiten: yksinäisolio on käytännössä globaali muuttuja, joka
piilottaa riippuvuudet ja vaikeuttaa testausta. Usein moduuli tai
riippuvuuksien injektointi on parempi.

## Esimerkki: jaettu asetusolio

```{.python tiedosto="esimerkit/08-yksinolio.py"}
```

```{.tuloste tiedosto="esimerkit/08-yksinolio.odotettu"}
```

Pythonissa moduuli on luonnollinen yksinäisolio: se ladataan vain
kerran, ja kaikki `import` -kohdat jakavat saman olion. Moduulitason
olio `asetukset` on siis jo yksinäisolio ilman erillistä luokkaa.

## Milloin ei käytetä

Aina kun mahdollista. Jos tarvitset vain yhden arvon, moduulitason
vakio riittää. Jos tila täytyy nollata testien välissä, yksinäisolio
on ongelma, ei ratkaisu.

## Käytännössä

- `importlib.reload` luo moduulista uuden ilmentymän — älä käytä sitä
  tuotantokoodissa.
- Jos tarvitset todella yksinäisolion (esim. yhteysallas), toteuta se
  moduulitasolla äläkä `__new__`-kikkailulla.
- Testattavuus: välitä olio parametrinä sen sijaan, että haet sen
  globaalista rekisteristä.

## Itsearviointi

- Osaat selittää, miksi yksinäisolio on globaali tila ja miksi se
  vaikeuttaa testausta.
- Osaat käyttää Pythonin moduulia yksinäisoliona.
- Osaat valita moduulin, funktion tai parametrin yksinäisolion
  sijaan.
