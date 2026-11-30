# Päivämäärät ja ajat

Älä muotoile päivämääriä käsin (`f"{p}.{k}.{v}"`), äläkä tallenna
aikoja merkkijonoina ilman aikavyöhykettä. Käytä ISO 8601 -muotoa
tallennuksessa ja `zoneinfo`-kirjastoa aikavyöhykkeisiin.

## Esimerkki: kesäaika

```{.python tiedosto="esimerkit/05-aika.py"}
```

```{.tuloste tiedosto="esimerkit/05-aika.odotettu"}
```

Helsinki on talvella UTC+2 ja kesällä UTC+3 — sama kellonaika tarkoittaa
siis eri UTC-hetkeä eri vuodenaikoina. Aikavyöhyketietokanta
(`Europe/Helsinki`) tietää siirtymät.

## Käytännössä

- Tallenna aina UTC tai täysi ISO 8601 -aikaleima
  (`2026-07-15T12:00:00+03:00`); näytä käyttäjälle hänen
  aikavyöhykkeessään.
- Älä laske päiviä tai kuukausia `timedelta`-kertolaskuilla —
  käytä kalenteritoimintoja, koska kuukaudet ja kesäaikasiirtymät
  vaihtelevat.
- Päivämäärän muoto (15.7.2026 / 7/15/2026 / 2026-07-15) on
  aluekohtainen; anna muotoilijan (ICU/`Intl.DateTimeFormat`) tehdä se.
- "Huomenna klo 9" tarkoittaa eri UTC-hetkeä eri päivinä —
  älä tallenna kellonaikaa yksinään.

## Itsearviointi

- Osaat selittää, miksi UTC+2 ja UTC+3 molemmat esiintyvät
  Helsingissä.
- Osaat muuntaa paikallisen ajan UTC:ksi ja takaisin.
- Osaat valita oikean tallennusmuodon päivämäärälle ja kellonajalle.
