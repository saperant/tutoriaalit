# Tehdas

**Tehdas** siirtää olioiden luomisen erilliseen funktioon tai luokkaan,
joka valitsee konkreettisen luokan avaimen perusteella.

Käytä, kun luotava olio riippuu asetuksesta, pyynnöstä tai
ympäristöstä, ja haluat välttää if-ketjuja käyttävässä koodissa.

## Esimerkki: raportin muoto

```{.python tiedosto="esimerkit/05-tehdas.py"}
```

```{.tuloste tiedosto="esimerkit/05-tehdas.odotettu"}
```

Luokat rekisteröidään sanakirjaan, ja `luo_raportti` vain valitsee
avaimella. Uuden muodon lisääminen tarkoittaa uutta luokkaa ja yhtä
riviä rekisteriin — käyttävää koodia ei muuteta.

## Milloin ei käytetä

Jos luotava olio on aina sama, konstruktori riittää. Tehdas on
turha myös, jos "valinta" on aina sama suorituksen aikana.

## Käytännössä

- Rekisteri voi täyttyä myös automaattisesti (esim. luokan
  `__init_subclass__` tai dekoraattori, joka rekisteröi luokan).
- Heitä selkeä virhe tuntemattomalle avaimelle — hiljainen oletus
  (kuten `dict.get`) piilottaa kirjoitusvirheet.
- Tehdasmetodi (luokan metodi, joka luo olioita) sopii, kun
  aliluokat päättävät, mitä luodaan.

## Itsearviointi

- Osaat korvata if-ketjun tehdasrekisterillä.
- Osaat selittää eron tehdasmetodin ja abstraktin tehdasluokan
  välillä.
- Osaat nimetä tilanteen, jossa pelkkä konstruktori riittää.
