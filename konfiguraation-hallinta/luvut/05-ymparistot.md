# Ympäristöt ja ominaisuusliput

Sama sovellus ajetaan eri ympäristöissä (kehitys, testi, tuotanto), ja
konfiguraatio valitsee ympäristön. Ympäristön pitää vaikuttaa
konfiguraatioon, ei **koodihaaroihin**: "jos tuotanto" ei kuulu
koodiin if-lauseena.

## Esimerkki

```{.python tiedosto="esimerkit/05-ymparisto.py"}
```

```{.tuloste tiedosto="esimerkit/05-ymparisto.odotettu"}
```

Tuotannossa uusi ominaisuus ei ole käytössä ilman erillistä
ominausuuslippua — ominaisuuslippujen julkaisu ja hallinta on taidossa
*Jatkuva integraatio ja toimitus*, luku 7.

## Käytännössä

- Ympäristö asetetaan käyttöönotossa (env `KONFIG_YMPARISTO`), ei
  buildissa — sama artefakti kulkee kaikkien ympäristöjen läpi.
- Kirjoita lokiin käynnistyksessä käytössä oleva ympäristö ja
  konfiguraation versio (ks. seuraava luku).
- Testaa konfiguraatio: "käynnistyykö sovellus jokaisella
  ympäristön konfiguraatiolla" kuuluu CI:hin.

## Itsearviointi

- Osaat erottaa ympäristökohtaisen konfiguraation koodihaarasta.
- Osaat toteuttaa oletusympäristön ja tuntemattoman ympäristön
  käsittelyn.
- Osaat selittää, miksi sama build kulkee kaikkiin ympäristöihin.
