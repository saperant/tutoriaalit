# Dekoraattori

**Dekoraattori** lisää oliolle tai funktiolle toiminnallisuutta
kietomalla sen toisen funktion tai olion sisään — dynaamisesti, ilman
aliluokkia.

Käytä, kun toiminnallisuutta (lokitus, välimuisti, oikeustarkistus,
mittaus) lisätään moniin olioihin samoin tavoin.

## Esimerkki: kutsulaskuri

```{.python tiedosto="esimerkit/04-dekorattori.py"}
```

```{.tuloste tiedosto="esimerkit/04-dekorattori.odotettu"}
```

Pythonin oma `@`-syntaksi on dekoraattori: `@laske_kutsut` on sama kuin
`tervehdi = laske_kutsut(tervehdi)`. `functools.wraps` säilyttää
alkuperäisen funktion nimen ja docstringin.

## Milloin ei käytetä

Jos toiminnallisuus kuuluu vain yhteen paikkaan, kirjoita se suoraan
sinne. Dekoraattori piilottaa, mikä funktio todella ajetaan — käytä
sitä vain kun kerros on aidosti jaettava.

## Käytännössä

- Dekoraattori voi ottaa myös argumentteja (kolme sisäkkäistä
  funktiota), kun käyttäytyminen pitää säätää.
- Luokankin voi dekoroida: luokkadekoraattori saa luokan ja palauttaa
  (mahdollisesti toisen) luokan.
- Pidä dekoraattori yksinkertaisena: yksi dekoraattori tekee yhden asian.

## Itsearviointi

- Osaat kirjoittaa dekoraattorin, joka toimii sekä funktioiden että
  metodien kanssa.
- Osaat selittää, mitä `functools.wraps` tekee ja miksi se tarvitaan.
- Osaat päättää, milloin dekoraattorin sijaan kannattaa periä tai
  koostaa.
