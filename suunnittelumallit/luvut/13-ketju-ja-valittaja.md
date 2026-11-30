# Chain of responsibility ja mediator

**Chain of responsibility** välittää pyynnön ketjussa eteenpäin,
kunnes joku käsittelijä ottaa siitä kopin. **Mediator** keskittää
olioiden välisen viestinnän yhteen välikappaleeseen, jotta oliot eivät
tuntisi toisiaan.

Käytä ketjua, kun käsittelijä ei ole etukäteen tiedossa (tukipyynnöt,
HTTP-välikerrokset, validointi). Käytä välittäjää, kun monen olion
väliset suhteet muodostavat verkon, joka on vaikea seurata.

## Esimerkki: tukiketju

```{.python tiedosto="esimerkit/13-ketju.py"}
```

```{.tuloste tiedosto="esimerkit/13-ketju.odotettu"}
```

Jokainen käsittelijä päättää vain, voiko se hoitaa pyynnön; muuten
se välittää sen eteenpäin. Uuden käsittelijän voi lisätä ketjuun
muuttamatta muita.

## Esimerkki: keskusteluhuone

```{.python tiedosto="esimerkit/13-valittaja.py"}
```

```{.tuloste tiedosto="esimerkit/13-valittaja.odotettu"}
```

Osallistujat eivät tunne toisiaan — vain välittäjän. Kun sääntöjä
(t esim. moderointi, salaus) lisätään, ne menevät yhteen paikkaan.

## Milloin ei käytetä

Ketju voi piilottaa, kuka lopulta käsitteli pyynnön — älä käytä sitä,
kun vastaus pitää tietää. Välittäjä voi kasvaa "jumbo-olioksi", joka
tietää kaiken — pidä se kapeana.

## Käytännössä

- Ketjussa käsittelijä voi myös muokata pyyntöä ennen välitystä
  (esim. HTTP-otsakkeiden lisäys).
- Välittäjä sopii myös tapahtumajärjestelmäksi (event bus).
- Molemmissa: älä rakenna dynaamista ketjua, jos staattinen
  kompositio riittää.

## Itsearviointi

- Osaat rakentaa käsittelijäketjun, jossa kukaan ei tunne koko
  ketjua.
- Osaat siirtää olioiden välisen viestinnän välittäjään.
- Osaat nimetä tilanteen, jossa ketju tai välittäjä on liiallinen.
