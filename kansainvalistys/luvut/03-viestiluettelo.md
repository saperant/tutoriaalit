# Viestiluettelo

Käyttöliittymän tekstit eivät kuulu koodiin. Ne ovat **viestiluettelossa**
(message catalog): jokaisella viestillä on avain, ja jokaisella kielellä
on oma käännöksensä. Koodi pyytää viestin avaimella ja antaa parametrit
erikseen, joten käännös voi vaihtaa sanajärjestystä.

## Esimerkki: kolmen kielen luettelo

```{.python tiedosto="esimerkit/03-luettelo.py"}
```

```{.tuloste tiedosto="esimerkit/03-luettelo.odotettu"}
```

Huomaa: `kaanna("de", ...)` palauttaa englannin — puuttuva kieli
**palaa aina oletuskieleen**, ei virheeseen eikä avaimeen.

## Käytännössä

- Avaimen pitää olla stabiili (esim. `menu.file.open`), ei
  käännettävä teksti. Teksti avaimena rikkoutuu heti kun käännös
  muuttuu.
- Parametrit (`{nimi}`, `{maara}`) eivät saa sisältää kielioppia:
  älä kirjoita suomeksi "{nimi} on paikalla" ja englanniksi "{nimi}
  is here" eri lauseilla — käytä kokonaisia viestejä.
- Puuttuva avain pitää näkyä kehityksessä (logi tai virhe), mutta
  tuotannossa käytä oletusta.
- Todellisissa projekteissa luettelot ovat erillisissä tiedostoissa
  (`.po`/`.mo` gettextissä, JSON/TS-tiedostot selainpuolella), ei
  koodissa kuten esimerkissä.

## Itsearviointi

- Osaat erottaa avaimen ja käännöksen ja selittää, miksi teksti ei
  kelpaa avaimeksi.
- Osaat toteuttaa oletuskielen varauksen puuttuvalle käännökselle.
- Osaat välttää kieliopin koodissa parametrien avulla.
