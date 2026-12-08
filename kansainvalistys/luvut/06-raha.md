# Luvut ja raha

Rahalle käytetään **desimaalilukua, ei liukulukua**: `0.1 + 0.2` ei
ole `0.3`. Desimaalipilkku ja -väli ovat aluekohtaisia (1 234,56 vs
1,234.56), ja valuutta näytetään joko koodilla (EUR) tai merkillä (€),
ei molemmilla.

## Esimerkki: ALV-lasku

```{.python tiedosto="esimerkit/06-raha.py"}
```

```{.tuloste tiedosto="esimerkit/06-raha.odotettu"}
```

`Decimal` laskee tarkasti; `quantize` pyöristää halutulla säännöllä
(tässä `ROUND_HALF_UP`, "puolesta ylöspäin").

## Käytännössä

- Tallenna summat aina sentteinä (kokonaisluku) tai
  `Decimal`-tyyppisenä — ei koskaan `float`-tyyppisenä.
- Muotoile luvut ja valuutat käyttäjän alueen mukaan
  (`Intl.NumberFormat` selaimessa, ICU/CLDR palvelimella); älä
  kirjoita muotoa käsin.
- Prosentit ja yksiköt (km, °C) kuuluvat samaan muotoiluun kuin luku.
- Pyöristä vasta näyttövaiheessa, ei jokaisen laskutoimituksen
  välissä.

## Itsearviointi

- Osaat selittää, miksi `0.1 + 0.2 != 0.3` liukuluvuilla.
- Osaat laskea rahasumman `Decimal`-tyypillä ja pyöristää oikein.
- Osaat valita, milloin summa tallennetaan sentteinä.
