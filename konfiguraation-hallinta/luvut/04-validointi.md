# Validointi käynnistyksessä

Konfiguraatio pitää **validoida heti käynnistyksessä** (fail fast):
virheellinen portti tai loki pitää pysäyttää sovelluksen heti, ei
ensimmäisessä pyynnössä. Validointi tarkistaa tyypit, arvot ja
pakolliset kentät.

## Esimerkki: ehjä konfiguraatio

```{.python tiedosto="esimerkit/04-validointi.py"}
```

```{.tuloste tiedosto="esimerkit/04-validointi.odotettu"}
```

## Esimerkki: virheellinen konfiguraatio

```{.python tiedosto="esimerkit/04-virheellinen.kaatuu.py"}
```

Ajo päättyy virheeseen ja eri paluuarvoon:

```{.tuloste tiedosto="esimerkit/04-virheellinen.virhe"}
```

## Käytännössä

- Validoi skeema kerran käynnistyksessä; älä tarkista samoja ehtoja
  jokaisessa funktiossa.
- Virheilmoituksen pitää kertoa **mikä kenttä** ja **mikä arvo** oli
  väärin — ei vain "virheellinen konfiguraatio".
- Käytä skeemaa, joka tukee tyyppejä (esim. pydantic, JSON Schema)
  — käsin kirjoitettu validointi unohtuu helposti.

## Itsearviointi

- Osaat toteuttaa fail fast -validoinnin käynnistyksessä.
- Osaat kirjoittaa virheilmoituksen, josta näkee heti virheen syyn.
- Osaat erottaa validoinnin (skeema) ja oletusarvot.
