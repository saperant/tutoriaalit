# Strategia

**Strategia** kapseloi vaihtoehtoiset algoritmit omiksi olioikseen ja
vaihtaa niitä ajonaikaisesti. Käyttäjä ei näe algoritmien eroja, vain
yhteisen rajapinnan.

Käytä, kun sama tehtävä tehdään eri tavalla tilanteesta riippuen
(esim. maksutapa, reititysalgoritmi, pakkausstrategia) ja valinta
tapahtuu tai voi tapahtua ajon aikana.

## Esimerkki: maksutapa

```{.python tiedosto="esimerkit/02-strategia.py"}
```

```{.tuloste tiedosto="esimerkit/02-strategia.odotettu"}
```

`Maksutapa` on protokolla eli rajapinta, jonka kaikki maksutavat
toteuttavat. `kassa` ei tunne konkreettisia maksutapoja, joten uuden
lisääminen ei muuta käyttävää koodia lainkaan.

## Milloin ei käytetä

Jos vaihtoehtoja on vain kaksi ja ne eivät koskaan vaihdu ajossa,
ehtolauseke riittää. Protokolla ja erilliset luokat maksavat
ylimääräisen kerroksen.

## Käytännössä

- Määritä rajapinta käyttäjän tarpeen mukaan, ei toteutuksen mukaan.
- Strategiaolio voi olla tilaton; jos se tarvitsee tilaa, jaa tila
  huolella.
- Pythonissa strategia voi olla pelkkä funktio, jos olio ei tarvitse
  tilaa — protokolla toimii myös funktioiden kanssa.

## Itsearviointi

- Osaat selittää, mikä ero on strategialla ja if-ketjulla.
- Osaat toteuttaa uuden strategian lisäämättä käyttävään koodiin
  yhtään riviä.
- Osaat päättää, milloin yksinkertainen ehtolauseke riittää.
