# Unicode ja tekstin käsittely

Kaikki teksti ohjelmassa on Unicodea (UTF-8-tallennuksessa).
Suurin osa bugeista tulee siitä, että sama merkki voi olla
**eri tavalla koodattu**: `é` voi olla yksi merkki (U+00E9) tai
`e` + yhdistävä aksentti (U+0065 U+0301). Vertailu `==` erottaa nämä,
ellei tekstiä ensin normalisoida.

## Normalisointi

```{.python tiedosto="esimerkit/02-unicode.py"}
```

```{.tuloste tiedosto="esimerkit/02-unicode.odotettu"}
```

`unicodedata.normalize("NFC", ...)` yhdistää merkin ja yhdistävän
merkin yhdeksi; NFD purkaa päinvastoin. **Vertaa aina normalisoitua
tekstiä** (yleensä NFC), tai tee haku/avain aina samassa muodossa.

## Kirjainkoko ja merkkien määrä

Älä käytä `lower()`- tai `upper()`-muunnoksia käyttäjän syötteiden
vertailuun: `casefold()` on tarkoitettu juuri siihen. Turkkilainen `İ`
casefold-muodossa on kaksi merkkiä (`i` + piste), ja `ß`.upper() on
`SS` — molemmat yllättävät, jos olettaa yhden merkin yhdeksi.

`len()` laskee merkit, ei tavut: UTF-8:ssa `é` vie kaksi tavua.

## Käytännössä

- Tallenna ja välitä kaikki UTF-8:lla; määritä `encoding="utf-8"`
  aina, kun avaat tiedoston.
- Normalisoi (NFC) rajalla, jossa teksti tulee sisään (lomake, API).
- Älä leikkaa merkkijonoja tavuilla tai indekseillä ilman
  huolta yhdistävistä merkeistä.
- Järjestäminen on kielikohtaista (suomessa ä ja ö ovat aakkosten
  lopussa, ei a:n ja o:n vieressä); ilman kielikohtaista
  lajittelukirjastoa (ICU) älä lupaa "oikeaa" järjestystä.

## Itsearviointi

- Osaat selittää NFC:n ja NFD:n eron ja valita normalisointimuodon.
- Osaat käyttää `casefold()` käyttäjän syötteen vertailuun.
- Osaat selittää, miksi `len()` ja tavumäärä voivat erota.
