# Dekorattori

**Dekorattori** lisää oliolle tai funktiolle toiminnallisuutta
kietomalla sen toisen funktion tai olion sisään — dynaamisesti, ilman
aliluokkia.

Käytä, kun toiminnallisuutta (lokitus, välimuisti, oikeustarkistus,
mittaus) lisätään moniin olioihin samoin tavoin.

## Esimerkki: kutsulaskuri

```{.python tiedosto="esimerkit/04-dekorattori.py"}
```

```{.tuloste tiedosto="esimerkit/04-dekorattori.odotettu"}
```

Pythonin oma `@`-syntaksi on dekorattori: `@laske_kutsut` on sama kuin
`tervehdi = laske_kutsut(tervehdi)`. `functools.wraps` säilyttää
alkuperäisen funktion nimen ja docstringin.

## Milloin ei käytetä

Jos toiminnallisuus kuuluu vain yhteen paikkaan, kirjoita se suoraan
sinne. Dekorattori piilottaa, mikä funktio todella ajetaan — käytä
sitä vain kun kerros on aidosti jaettava.

## Käytännössä

- Dekorattori voi ottaa myös argumentteja (kolme sisäkkäistä
  funktiota), kun käyttäytyminen pitää säätää.
- Luokkakin voi dekoratoida: luokkadekorattori saa luokan ja palauttaa
  (mahdollisesti toisen) luokan.
- Pidä dekorattori yksinkertaisena: yksi dekorattori tekee yhden asian.

## Itsearviointi

- Osaat kirjoittaa dekorattorin, joka toimii sekä funktioiden että
  metodien kanssa.
- Osaat selittää, mitä `functools.wraps` tekee ja miksi se tarvitaan.
- Osaat päättää, milloin dekorattorin sijaan kannattaa periä tai
  koostaa.
