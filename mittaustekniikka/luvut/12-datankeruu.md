# Datankeruu ja tulosten esittäminen

Mittaus ei pääty siihen, kun AD-muunnin on tuottanut luvun. Luvut
pitää tallentaa niin, että niistä selviää myöhemmin, mitä ne ovat;
niistä pitää tunnistaa häiriöt ja ryömintä; ja tulos pitää esittää
niin, että lukija näkee sekä arvon että sen luotettavuuden. Tämä luku
kokoaa käytännöt, jotka tekevät mittaussarjasta käyttökelpoisen vielä
silloin, kun mittaaja ei ole enää paikalla selittämässä.

## Mitä tallennetaan

Mittaustiedoston tärkein ominaisuus on, että sen voi tulkita ilman
muuta tietoa. Kolme periaatetta auttaa:

- **Tallenna raakadata.** AD-muuntimen koodit tai jännitteet ovat
  havaintoja; lämpötilat ja paineet ovat niistä laskettuja tulkintoja.
  Jos kalibrointikerroin osoittautuu vääräksi, raakadatasta tulos
  lasketaan uudelleen, lasketuista arvoista ei.
- **Liitä yksiköt ja aikaleimat.** Sarakkeen nimessä on suure ja
  yksikkö. Aikaleima on yksiselitteinen: ISO 8601 -muoto ja
  UTC-aika, ei paikallista aikaa, joka hyppää kesäaikaan siirryttäessä.
- **Tallenna taustatiedot datan viereen.** Mikä anturi, mikä
  mittalaite ja alue, milloin kalibroitu, missä olosuhteissa ja millä
  ohjelmalla data on kerätty.

Aikaleimoissa on kaksi kelloa, joilla on eri tehtävä. Seinäkelloaika
kertoo, milloin mittaus tehtiin, ja sitä tarvitaan, kun dataa verrataan
muihin tapahtumiin. Se voi kuitenkin hypätä, kun järjestelmän kello
synkronoidaan. Näytteiden väliset ajat otetaan siksi tasaisesti
etenevästä kellosta tai näytelaskurista: jos näytteet otetaan
laitteistoajastimella, näytteen numero ja näytetaajuus kertovat ajan
tarkemmin kuin mikään ohjelmassa otettu aikaleima.

Kun kanavat mitataan vuorotellen yhdellä AD-muuntimella, niiden
näytteet eivät ole samalta hetkeltä, ja kanavanvaihdon jälkeen tulon
pitää ehtiä asettua ennen muunnosta (luku 10).

## Poikkeavat havainnot ja ryömintä

Ennen kuin sarjasta lasketaan keskiarvo, se piirretään ja sitä
katsotaan. Kaksi ilmiötä rikkoo luvun 3 oletuksen riippumattomista,
samoin jakautuneista lukemista: yksittäiset häiriöpiikit ja hidas
ryömintä. Esimerkin sarjassa on molempia:

```{.python tiedosto="esimerkit/12-poikkeavat.py" osa="sarja"}
```

Keskiarvo ja keskihajonta ovat herkkiä poikkeaville havainnoille, koska
yksi suuri arvo vaikuttaa niihin rajatta. Mediaani ja mediaanipoikkeama
(MAD, poikkeamien itseisarvojen mediaani) eivät ole: puolet havainnoista
saa olla mitä tahansa ennen kuin ne liikkuvat. Kerroin 1,4826 muuttaa
mediaanipoikkeaman keskihajonnan arvioksi normaalijakautuneelle datalle.

```{.python tiedosto="esimerkit/12-poikkeavat.py" osa="robusti"}
```

Ryömintä tunnistetaan sovittamalla sarjaan suora ajan funktiona. Jos
kulmakerroin poikkeaa nollasta enemmän kuin epävarmuutensa verran,
suure tai mittari on muuttunut mittauksen aikana.

```{.python tiedosto="esimerkit/12-poikkeavat.py" osa="ryominta"}
```

```{.tuloste tiedosto="esimerkit/12-poikkeavat.odotettu"}
```

![Vasemmalla mittaussarja: kolme poikkeavaa havaintoa ovat asteikon
ulkopuolella ja ne on merkitty rasteilla kuvan reunaan, ja sovitettu
ryömintä on piirretty viivalla. Oikealla sama data
kahdenkymmenen lukeman ryhmien keskiarvoina virhepalkein ($k = 2$):
ryhmien erot ovat palkkeja suurempia, joten muutos on
todellinen.](kuvat/datankeruu.png){width=100%}

Kolme piikkiä kahdensadan lukeman joukossa viisinkertaistaa
keskihajonnan ja siirtää keskiarvoa. Robustit tunnusluvut eivät niistä
välitä, ja niiden avulla piikit löytyvät: havainto on poikkeava, jos se
on yli viiden robustin hajonnan päässä mediaanista.

Poikkeavan havainnon poistaminen on päätös, joka pitää pystyä
perustelemaan. Piikille, jonka syy tunnetaan (rele kytki, ovi avattiin),
poisto on oikein. Tuntemattomasta syystä poikkeava havainto voi olla
mittauksen kiinnostavin tulos. Kummassakin tapauksessa poisto ja sen
peruste kirjataan, ja alkuperäinen data säilytetään.

Ryömintä on tässä 0,019 °C minuutissa, ja sen epävarmuus on noin kymmenesosa
siitä, joten se on todellinen. Sen poistaminen pienentää hajonnan
0,074 asteesta 0,048 asteeseen, joka on lukemien oikea kohina. Ilman
tarkistusta ryömintä olisi tulkittu satunnaiseksi vaihteluksi, ja
keskiarvon epävarmuus $s/\sqrt{n}$ olisi ollut merkityksetön luku:
keskiarvo riippuu siitä, kuinka kauan mitattiin.

## Kuvaajat ja taulukot

Kuvaaja on mittaustuloksen tiivein esitys, ja siksi siinä on helppo
luvata liikaa. Muutama sääntö pitää esityksen rehellisenä:

- Akseleilla on suure ja yksikkö. Asteikko valitaan niin, että
  kiinnostava vaihtelu näkyy, mutta nollasta katkaistu akseli
  mainitaan.
- Mittauspisteet piirretään pisteinä. Viiva pisteiden välissä väittää
  tietoa, jota ei ole mitattu; malli tai sovite piirretään viivana ja
  nimetään.
- Epävarmuus näytetään *virhepalkeilla*, ja kuvatekstissä kerrotaan,
  mitä ne ovat: keskihajonta, keskiarvon epävarmuus vai laajennettu
  epävarmuus kertoimella $k = 2$. Nämä eroavat toisistaan
  moninkertaisesti.
- Kaksi tulosta eroavat merkitsevästi vasta, kun niiden ero on selvästi
  suurempi kuin erotuksen epävarmuus. Kuvan oikeassa paneelissa näin
  on, ja siksi ryömintää voi pitää todellisena.
- Taulukossa saman sarakkeen luvuissa on sama määrä desimaaleja, ja
  desimaalien määrä vastaa epävarmuutta (luku 2).

## Mittauspöytäkirja

Mittaus on toistettava, jos toinen ihminen voi tehdä sen uudelleen
pelkän dokumentaation perusteella ja saada epävarmuuden rajoissa saman
tuloksen. *Mittauspöytäkirja* sisältää siihen tarvittavat tiedot:

- mittaussuure ja kohde: mitä mitattiin ja mistä kohdasta
- aika, paikka ja mittaaja
- laitteet tyyppeineen ja sarjanumeroineen sekä niiden kalibrointitiedot
- kytkentä ja asetukset: alueet, näytetaajuus, suodatus, integrointiaika
- ympäristöolosuhteet, jos ne vaikuttavat tulokseen
- raakadata tai viittaus siihen
- laskenta: kaavat tai ohjelma ja sen versio
- tulos, epävarmuus ja kattavuuskerroin
- poikkeamat suunnitelmasta ja poistetut havainnot perusteluineen.

Kun mittaus tehdään ohjelmallisesti, suurin osa tästä voidaan kirjoittaa
automaattisesti. Esimerkki tallentaa lukemat CSV-tiedostoon ja
taustatiedot JSON-tiedostoon sen viereen:

```{.python tiedosto="esimerkit/12-poytakirja.py" osa="tallenna"}
```

Tulos lasketaan erillisellä funktiolla, joka lukee vain tiedostot.
Näin varmistuu, että tiedostoissa on kaikki, mitä tuloksen laskemiseen
tarvitaan:

```{.python tiedosto="esimerkit/12-poytakirja.py" osa="laske"}
```

```{.tuloste tiedosto="esimerkit/12-poytakirja.odotettu"}
```

Tyypin B epävarmuus on taustatiedoissa, koska se on peräisin luvun 3
budjetista eikä tästä lukemasarjasta. Tulos, (150,03 ± 0,58) °C, on
sama kuin budjetissa, koska anturin toleranssi hallitsee.

Laskennan toistettavuus on ohjelmoijalle tuttu asia. Analyysi tehdään
ohjelmalla, joka on versionhallinnassa, ei käsin taulukkolaskennassa.
Satunnaislukuja käyttävä analyysi, kuten Monte Carlo, saa kiinteän
siemenluvun. Kuvat tuotetaan samalla ohjelmalla samasta datasta kuin
luvut, kuten tämän tutoriaalin esimerkeissä.

## Käytännössä

- Katso raakadataa kuvaajana ennen kuin lasket siitä mitään.
- Tallenna raakadata, yksiköt, UTC-aikaleimat ja taustatiedot samaan
  paikkaan.
- Käytä mediaania ja mediaanipoikkeamaa, kun datassa voi olla
  häiriöpiikkejä. Kirjaa jokainen poistettu havainto.
- Tarkista ryömintä sovittamalla suora ajan funktiona. Jos sitä on,
  selvitä syy ennen kuin keskiarvoistat.
- Automatisoi pöytäkirja: keruuohjelma kirjoittaa myös asetukset.

## Itsearviointi

- Osaat luetella, mitä mittaustiedostoon tallennetaan lukemien lisäksi.
- Osaat tunnistaa poikkeavat havainnot robusteilla tunnusluvuilla ja
  perustella niiden käsittelyn.
- Osaat tunnistaa ryöminnän mittaussarjasta ja kertoa, miksi se
  mitätöi keskiarvon epävarmuuden kaavan.
- Osaat piirtää mittaustulokset virhepalkein ja päätellä, eroavatko
  kaksi tulosta merkitsevästi.
- Osaat laatia mittauspöytäkirjan, jonka perusteella mittaus voidaan
  toistaa.
