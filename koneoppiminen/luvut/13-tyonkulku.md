# Työnkulku ja vastuu

Edelliset luvut käsittelivät menetelmiä yksi kerrallaan. Tässä luvussa
ne kootaan työnkuluksi, joka tuottaa mallin ja siitä rehellisen arvion.
Luvun toinen puoli käsittelee sitä, mitä keskiarvo jättää näkemättä ja
mistä mallin tekijä vastaa, kun mallin ennusteilla tehdään päätöksiä.

## Vaiheet

```{.dot otsikko="Koneoppimisprojektin vaiheet. Testijoukko erotetaan alussa ja sitä käytetään kerran. Käytön seuranta palauttaa takaisin dataan." leveys="92%"}
digraph {
  rankdir=LR; nodesep=0.25; ranksep=0.3;
  node [shape=box];
  tehtava [label="Tehtävä,\nmittari,\nperustaso"];
  data [label="Data ja\njako"];
  malli [label="Piirteet ja mallit\nristiinvalidoinnilla"];
  testi [label="Testi\n(kerran)", fillcolor="#C9D3D6"];
  kaytto [label="Käyttöönotto\nja seuranta"];
  tehtava -> data -> malli -> testi -> kaytto;
  kaytto -> data [style=dashed, constraint=false];
}
```

1. **Tehtävä ja mittari.** Mikä päätös ennusteella tehdään, mitä
   virheet maksavat ja millä luvulla onnistuminen mitataan? Mikä on
   nykyinen tapa, johon mallia verrataan? Usein tässä vaiheessa
   selviää, ettei koneoppimista tarvita: sääntö tai taulukko riittää.
2. **Data ja jako.** Mistä data tulee, ketä tai mitä se edustaa, ja
   onko jokainen piirre saatavilla ennustushetkellä? Testijoukko
   erotetaan nyt, käytön mukaisella jaolla (luku 8).
3. **Piirteet ja mallit.** Perustasosta ja lineaarisesta mallista
   alkaen, kaikki valinnat ristiinvalidoinnilla opetusdatan sisällä.
4. **Testi.** Valittu putki opetetaan koko opetusdatalla ja arvioidaan
   testijoukolla kerran, epävarmuuden kanssa.
5. **Käyttöönotto ja seuranta.** Syötteiden ja ennusteiden jakaumia
   seurataan, ja virhe mitataan aina, kun oikeita vastauksia saadaan.

## Putki alusta loppuun

Scikit-learnin `Pipeline` ketjuttaa esikäsittelyn ja mallin yhdeksi
olioksi. Kun putki ristiinvalidoidaan, jokainen vaihe sovitetaan vain
taitoksen opetusosaan, joten luvun 8 datavuoto ei ole mahdollinen.
Esimerkissä on rintasyöpäaineisto, jossa kasvain luokitellaan
hyvän- tai pahanlaatuiseksi 30 mitatusta piirteestä.

```{.python tiedosto="esimerkit/13-putki.py" osa="jako"}
```

Jako on ositettu (`stratify`), jotta luokkien osuudet ovat samat
molemmissa osissa. Ehdokkaita verrataan ristiinvalidoinnilla
opetusjoukon sisällä, ja mukana on perustaso.

```{.python tiedosto="esimerkit/13-putki.py" osa="ehdokkaat"}
```

```{.tuloste tiedosto="esimerkit/13-putki.odotettu" rivit="1-6"}
```

Yleisimmän luokan ennustaminen antaa 0,63, joten kaikki kolme mallia
ovat oppineet jotakin. Mallien väliset erot ovat samaa suuruusluokkaa
kuin taitosten hajonta, joten järjestykseen ei pidä lukea liikaa.
Jatkoon valitaan logistinen regressio, koska se on ehdokkaista
yksinkertaisin ja sen kertoimet voi tulkita. Sen regularisointi
haetaan ruudukosta:

```{.python tiedosto="esimerkit/13-putki.py" osa="haku"}
```

```{.python tiedosto="esimerkit/13-putki.py" osa="testi"}
```

```{.tuloste tiedosto="esimerkit/13-putki.odotettu" rivit="7-11"}
```

`GridSearchCV` sovittaa lopuksi parhaan putken koko opetusjoukkoon.
Testiosuvuus 0,965 on linjassa ristiinvalidoidun arvion 0,974 kanssa,
kun muistetaan, että 143 näytteen keskivirhe on noin 0,015.

Osuvuus ei kuitenkaan ole tämän tehtävän mittari. Sekaannusmatriisin
mukaan kaikki viisi virhettä ovat pahanlaatuisia kasvaimia, jotka malli
luokitteli hyvänlaatuisiksi. Se on virheistä kalliimpi. Kynnystä
kannattaa laskea:

```{.python tiedosto="esimerkit/13-putki.py" osa="kynnys"}
```

```{.tuloste tiedosto="esimerkit/13-putki.odotettu" rivit="12-14"}
```

Kynnyksellä 0,3 saanti nousee arvoon 0,98 viiden väärän hälytyksen
hinnalla. Kumpi kynnys on oikea, ei ole mallin tekijän päätös vaan
riippuu siitä, mitä jatkotutkimus maksaa ja mitä viivästynyt hoito
merkitsee. Mallin tekijän tehtävä on näyttää vaihtokauppa lukuina.
Esimerkissä kynnyksiä katsotaan testijoukosta havainnollisuuden
vuoksi. Oikeassa työssä kynnys valitaan validointidatalla ja testi
ajetaan valitulla kynnyksellä kerran.

Valmis putki tallennetaan yhtenä oliona (`joblib.dump`), jolloin
esikäsittely kulkee mallin mukana. Tallenteen kanssa kirjataan
kirjastojen versiot, opetusdatan tunniste ja satunnaissiemenet, koska
tallenne ei välttämättä lataudu toisella scikit-learnin versiolla.

## Keskiarvo peittää osaryhmät

Yksi kokonaisluku voi peittää sen, että malli toimii huonosti jollekin
osalle dataa. Esimerkissä laakerin vika tunnistetaan
värähtelylukemasta. Mittauksia tehdään kahdella anturimallilla, joista
B näyttää saman värähtelyn kaksi yksikköä suurempana. Anturia B on
aineistossa viisi prosenttia.

```{.python tiedosto="esimerkit/13-ryhmat.py" osa="erittely"}
```

```{.python tiedosto="esimerkit/13-ryhmat.py" osa="ajo"}
```

```{.tuloste tiedosto="esimerkit/13-ryhmat.odotettu" rivit="1-4"}
```

Pelkkää lukemaa käyttävän mallin osuvuus on 0,90, mikä näyttää
kelvolliselta. Eriteltynä anturin B mittauksista on oikein 43\ %, eli
vähemmän kuin kolikolla. Malli on sovittanut kynnyksensä enemmistöön,
ja vähemmistön virheet hukkuvat keskiarvoon. Kun anturimalli annetaan
piirteeksi, molemmat ryhmät saavat saman osuvuuden.

Sama piilevä heikkous muuttuu näkyväksi, kun käyttö muuttuu:

```{.tuloste tiedosto="esimerkit/13-ryhmat.odotettu" rivit="5-7"}
```

Kun anturia B asennetaan lisää, ensimmäisen mallin kokonaisosuvuus
putoaa arvosta 0,90 arvoon 0,68, vaikka malli ei ole muuttunut ja
kummankin ryhmän osuvuus on ennallaan. Vain ryhmien suhde vaihtui.
Tämä on luvun 8 jakauman muutos, ja ryhmittäinen erittely olisi
paljastanut sen etukäteen.

Kun havainnot koskevat ihmisiä, osaryhmä voi olla ikäryhmä, sukupuoli,
kieli tai asuinalue, ja kysymys on yhdenvertaisuudesta. Aineistossa
aliedustettu ryhmä saa huonompia ennusteita samasta syystä kuin anturi
B. Lisäksi historiallinen data sisältää aiempien päätösten vinoumat:
jos malli opetetaan ennustamaan aiempia rekrytointipäätöksiä, se oppii
toistamaan ne. Suojatun ominaisuuden poistaminen piirteistä ei riitä,
koska muut piirteet, kuten postinumero, voivat kertoa saman asian.
Tekninen ratkaisu ei yksin riitä, mutta vähimmäisvaatimus on tekninen:
tulokset eritellään ryhmittäin ja erot raportoidaan.

## Tekijän vastuu

Malli on ohjelmisto, jonka toiminta on johdettu datasta, ja sen
virheet ovat tilastollisia: se on osan ajasta väärässä, eikä
yksittäisestä ennusteesta näe, milloin. Tästä seuraa käytäntöjä, jotka
kuuluvat työhön samalla tavalla kuin testaus kuuluu ohjelmointiin.

- **Dokumentoi malli.** Mihin se on tarkoitettu ja mihin ei, millä
  datalla se on opetettu, mitkä ovat tulokset ryhmittäin ja mitkä
  tunnetut rajoitukset. Lyhyt mallikortti riittää.
- **Kerro epävarmuus.** Todennäköisyys tai luottamusväli on rehellisempi
  kuin pelkkä luokka, ja ”en tiedä” on käypä vastaus, kun syöte on
  kaukana opetusdatasta.
- **Suhteuta valvonta seurauksiin.** Musiikkisuositus saa olla väärässä.
  Lainapäätöksessä, diagnoosissa tai turvallisuuskriittisessä
  ohjauksessa mallin ennuste on yksi syöte ihmisen päätökseen tai
  varmistettuun järjestelmään, ei päätös.
- **Kunnioita datan lähdettä.** Henkilötietojen käyttö vaatii
  perusteen, ja malli voi paljastaa opetusdatansa yksityiskohtia. Kerää
  vain tarvittava ja selvitä, mihin käyttöön data on annettu.
- **Varmista toistettavuus.** Koodi, datan versio, siemenet ja
  ympäristö talteen niin, että tulos voidaan tuottaa uudelleen.
- **Suunnittele poistuminen.** Kuka huomaa, kun malli lakkaa toimimasta,
  ja mitä silloin tehdään?

Euroopan unionin tekoälyasetus ja tietosuoja-asetus asettavat osalle
käyttökohteista sitovia vaatimuksia muun muassa dokumentoinnista,
riskienhallinnasta ja ihmisen valvonnasta. Niiden soveltaminen on
tarkistettava käyttökohteen mukaan.

## Käytännössä

- **Kirjoita mittari, perustaso ja jakotapa ylös ennen ensimmäistä
  mallia.** Jälkikäteen valittu mittari on valittu tuloksen mukaan.
- **Rakenna ensin koko putki yksinkertaisimmalla mallilla** datasta
  tulokseen asti, ja paranna vasta sitten osia. Useimmat virheet ovat
  datan käsittelyssä, eivät mallissa.
- **Katso dataa.** Piirrä jakaumat, lue rivejä, laske puuttuvat arvot.
  Katso myös mallin pahimmat virheet yksitellen: niistä löytyvät
  merkintävirheet ja puuttuvat piirteet.
- **Erittele tulos ryhmittäin** kaikilla jaoilla, jotka ovat käytön
  kannalta merkityksellisiä: laite, toimipaikka, ajanjakso, käyttäjäryhmä.
- **Käytä `Pipeline`-oliota aina**, ja tallenna se kokonaisena.
- **Valitse yksinkertaisempi malli, kun ero on kohinan sisällä.** Se on
  helpompi selittää, ylläpitää ja valvoa.

## Itsearviointi

- Osaat kuvata koneoppimisprojektin vaiheet ja kertoa, missä vaiheessa
  testijoukko erotetaan ja milloin sitä käytetään.
- Osaat rakentaa scikit-learnin putken, verrata ehdokkaita
  ristiinvalidoinnilla ja hakea hyperparametrit ruudukosta.
- Osaat lukea tuloksen sekaannusmatriisista ja esittää kynnyksen
  vaihtokaupan päätöksentekijälle.
- Osaat eritellä mallin tuloksen osaryhmittäin ja selittää, miksi
  kokonaisosuvuus voi peittää ryhmän, jolle malli ei toimi.
- Osaat nimetä mallin tekijän vastuut: dokumentointi, epävarmuus,
  valvonta, tietosuoja ja toistettavuus.
