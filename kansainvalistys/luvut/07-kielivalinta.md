# Kielivalinta

Sovellus ei arvaa käyttäjän kieltä — se **neuvottelee** sen asiakkaan
kanssa. Selaimen pyynnössä on `Accept-Language`-otsake, jossa kielet
ovat toivejärjestyksessä q-arvoilla. Kielitunnisteet ovat BCP 47
-muotoa: `fi`, `fi-FI`, `sv-SE`, `zh-Hant`.

## Esimerkki: otsakkeen jäsennys

```{.python tiedosto="esimerkit/07-neuvottelu.py"}
```

```{.tuloste tiedosto="esimerkit/07-neuvottelu.odotettu"}
```

`valitse` käy kielet läpi q-arvojen mukaisessa järjestyksessä ja
palauttaa ensimmäisen, joka löytyy. Jos mikään ei sovi, käytetään
sovelluksen oletusta — ei virhettä.

## Käytännössä

- `fi-FI` ja `fi` ovat eri tarkkuustasoja: tarkka ensin, sitten
  pelkkä kieli (`split("-")[0]`).
- Älä päättele kieltä IP-osoitteesta tai oletuksesta yksin —
  anna käyttäjän vaihtaa kieli ja tallenna valinta (eväste tai
  profiili).
- URL voi kantaa kieltä (`/fi/...`), mutta silloin sama sisältö
  on kahdessa osoitteessa — kerro hakukoneille `hreflang`-merkinnöillä.
- `lang`-määrite HTML:ssä (ks. taito *HTML ja CSS*) kertoo
  ruudunlukijalle ja selaimelle sivun kielen.

## Itsearviointi

- Osaat jäsentää `Accept-Language`-otsakkeen q-arvoineen.
- Osaat valita saatavilla olevista kielistä oikean järjestyksen
  mukaan.
- Osaat selittää, miksi kieli pitää voida vaihtaa myös käsin.
