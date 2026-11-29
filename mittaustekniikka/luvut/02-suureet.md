# Suureet, yksiköt ja mittaustulos

Ennen kuin mittauksen hyvyydestä voi puhua, pitää sopia sanoista.
Arkikielen "tarkkuus" tarkoittaa milloin näytön desimaaleja, milloin
lukemien toistuvuutta ja milloin sitä, kuinka lähellä totuutta ollaan.
Nämä ovat eri ominaisuuksia, ja mittari voi olla yhdessä hyvä ja
toisessa huono. Tässä luvussa määritellään käsitteet, joita loppu
tutoriaali käyttää, ja sovitaan, miten mittaustulos kirjoitetaan.

## Suure, lukuarvo ja yksikkö

*Suure* on ilmiön tai kappaleen ominaisuus, jolle voidaan antaa
suuruus: pituus, massa, lämpötila, jännite. Suureen arvo on lukuarvon ja
yksikön tulo. Merkintä $U = 4{,}7\ \text{V}$ tarkoittaa, että jännite on
4,7 kertaa niin suuri kuin yksikkö voltti. Ilman yksikköä luku ei ole
mittaustulos, ja väärä yksikkö on yhtä paha virhe kuin väärä luku.

*Mittaussuure* on se suure, joka on tarkoitus mitata. Sen määrittely on
mittauksen ensimmäinen työvaihe ja usein vaikeampi kuin miltä näyttää.
"Uunin lämpötila" voi tarkoittaa ilman lämpötilaa uunin keskellä,
seinämän lämpötilaa tai kappaleen sisälämpötilaa, ja ne voivat erota
kymmeniä asteita. Jos mittaussuure on määritelty löysästi, tulokseen jää
epävarmuutta, jota mikään mittalaite ei poista.

Kansainvälinen yksikköjärjestelmä SI rakentuu seitsemästä
perusyksiköstä: sekunti, metri, kilogramma, ampeeri, kelvin, mooli ja
kandela. Muut yksiköt johdetaan niistä: voltti on W/A eli
$\text{kg}\,\text{m}^2\,\text{s}^{-3}\,\text{A}^{-1}$. Vuodesta 2019 perusyksiköt on määritelty kiinnittämällä
seitsemän luonnonvakion lukuarvot, muun muassa cesiumatomin
siirtymätaajuus, valon nopeus, Planckin vakio, alkeisvaraus ja
Boltzmannin vakio. Yhtäkään yksikköä ei enää määritä esine, joten
yksikön voi periaatteessa toteuttaa missä tahansa riittävän hyvin
varustetussa laboratoriossa.

Kirjoitusasussa on muutama sääntö, jotka kannattaa pitää myös
ohjelmien tulosteissa ja dokumenteissa:

- Lukuarvon ja yksikön väliin tulee väli: 4,7 V, 25 °C, 10 kΩ.
  Poikkeus ovat kulman aste, minuutti ja sekunti (90°).
- Etuliite kuuluu yksikköön: mV on millivoltti, MV megavoltti. Kirjainkoko
  on merkitsevä.
- Suureen tunnus kursivoidaan ja yksikkö ei: $U$ = 4,7 V.
- Taulukon sarakkeen otsikkoon kirjoitetaan suure ja yksikkö, esimerkiksi
  "*t* [°C]" tai "*t* / °C", jolloin sarakkeessa on pelkkiä lukuja.

## Jäljitettävyys

Voltti on määritelty luonnonvakioilla, mutta työpöydän yleismittari ei
mittaa luonnonvakioita. Sen lukema on luotettava vain, jos mittaria on
verrattu parempaan mittariin, sitä vielä parempaan ja niin edelleen,
kunnes ketjun päässä on yksikön toteutus. Tätä katkeamatonta
vertailujen ketjua kutsutaan *jäljitettävyydeksi*.

```{.dot otsikko="Jäljitettävyysketju. Jokainen vertailu on kalibrointi, jolla on oma epävarmuutensa, ja epävarmuus kasvaa ketjua alaspäin."}
digraph {
  rankdir=LR;
  nodesep=0.3; ranksep=0.3;
  si [label="SI-yksikön\nmääritelmä"];
  kansallinen [label="kansallinen\nmitta-\nnormaali"];
  laboratorio [label="akkreditoitu\nkalibrointi-\nlaboratorio"];
  vertailu [label="yrityksen\nvertailu-\nmittari"];
  kaytto [label="käyttömittari"];
  tulos [shape=plaintext, style="", label="mittaus-\ntulos"];
  si -> kansallinen -> laboratorio -> vertailu -> kaytto -> tulos;
}
```

Suomessa kansallisia mittanormaaleja ylläpitää VTT MIKES.
Akkreditoidut kalibrointilaboratoriot kalibroivat yritysten
vertailumittarit, ja yritys kalibroi niillä omat käyttömittarinsa.
Jokaisesta kalibroinnista saadaan *kalibrointitodistus*, jossa
ilmoitetaan mittarin poikkeamat ja niiden epävarmuus. Ketjun jokainen
lenkki lisää epävarmuutta, joten käyttömittarin epävarmuus on aina
suurempi kuin sen yläpuolella olevien.

Jäljitettävyys on tuloksen ominaisuus, ei laitteen. Kalibroitu mittari
ei tee tuloksesta jäljitettävää, jos mittaus tehdään kalibrointialueen
ulkopuolella, eri olosuhteissa tai tavalla, jonka virheitä ei ole
arvioitu.

## Mittaustulos on arvo ja epävarmuus

Mittaussuureella ajatellaan olevan todellinen arvo, mutta sitä ei saada
tietää. Mittauksen *virhe* on mittaustuloksen ja todellisen arvon erotus,
ja koska todellista arvoa ei tunneta, virhettäkään ei tunneta. Jos se
tunnettaisiin, tulos korjattaisiin.

*Mittausepävarmuus* on arvio siitä, kuinka laajalla alueella todellinen
arvo uskottavasti on. Se on tietoa mittauksen laadusta, ei tunnustus
huonosta työstä. Täydellinen mittaustulos sisältää kolme asiaa:

$$
t = (150{,}00 \pm 0{,}58)\ {}^\circ\text{C}, \qquad k = 2.
$$

Arvo on paras arvio mittaussuureesta, ± -merkin jälkeinen luku on
epävarmuus ja $k$ kertoo, kuinka kattavasta välistä on kyse; luku 3
selittää sen. Tulos ilman epävarmuutta on puolikas: lukija ei voi
päätellä, onko 150,00 °C eri asia kuin 150,5 °C vai sama.

Virheet jaetaan perinteisesti kahteen lajiin:

- *Satunnainen virhe* vaihtelee lukemasta toiseen ennustamattomasti:
  kohina, värähtelyt, lukeman pyöristyminen. Se pienenee, kun lukemia
  keskiarvoistetaan.
- *Systemaattinen virhe* pysyy samana tai muuttuu ennustettavasti:
  mittarin nollavirhe, johdinresistanssi, väärä kalibrointikerroin. Se
  ei pienene toistamalla.

Tunnettu systemaattinen virhe poistetaan *korjauksella*. Korjauskaan ei
ole tarkka, joten sen epävarmuus jää tulokseen. Epävarmuuslaskennassa
kumpaakin lajia käsitellään samalla tavalla, hajontana; ero on vain
siinä, mistä hajonnan suuruus saadaan.

## Oikeellisuus, täsmällisyys ja erottelukyky

Metrologian sanasto (VIM) erottaa ominaisuudet, jotka arkikieli niputtaa
tarkkuudeksi:

| Käsite | Englanniksi | Merkitys |
|----------------|--------------|--------------------------------------------------|
| harha | bias | lukemien keskiarvon ja vertailuarvon erotus |
| oikeellisuus | trueness | harhan pienuus: keskiarvo osuu kohdalleen |
| täsmällisyys | precision | lukemien keskinäinen yhtäpitävyys |
| toistettavuus | repeatability | täsmällisyys, kun sama mittaaja toistaa mittauksen heti samalla laitteella |
| uusittavuus | reproducibility | täsmällisyys, kun mittaaja, laite, paikka tai aika vaihtuu |
| mittaustarkkuus | accuracy | yksittäisen tuloksen läheisyys todelliseen arvoon: vaatii sekä oikeellisuutta että täsmällisyyttä |
| erottelukyky | resolution | pienin muutos, joka näkyy lukemassa |
| herkkyys | sensitivity | lähdön muutos jaettuna tulon muutoksella |

Mittaustarkkuus on sanaston mukaan laadullinen käsite: mittaus on
tarkempi tai epätarkempi, mutta sille ei anneta lukuarvoa. Lukuarvo
annetaan epävarmuudelle. Kun datalehti lupaa "tarkkuuden ±0,5 %", se
tarkoittaa yleensä virherajaa, jonka sisällä laitteen virhe
valmistajan mukaan pysyy.

Ohjelma havainnollistaa eroja neljällä kuvitteellisella lämpömittarilla,
jotka mittaavat samaa 25,000 °C:n kylpyä:

```{.python tiedosto="esimerkit/02-kasitteet.py" rivit="9-14"}
```

```{.python tiedosto="esimerkit/02-kasitteet.py" osa="mittarit"}
```

```{.tuloste tiedosto="esimerkit/02-kasitteet.odotettu"}
```

![Neljän mittarin 50 lukemaa. Katkoviiva on todellinen arvo. B on
täsmällinen mutta harhainen, C on oikeellinen mutta epätäsmällinen ja D
näyttää aina samaa lukemaa, koska sen erottelukyky on kohinaa
karkeampi.](kuvat/kasitteet.png){width=92%}

Mittari B on täsmällinen: sen lukemat ovat yhtä tiiviissä nipussa kuin
A:n. Silti jokainen niistä on 0,4 °C liian suuri. Harha ei näy
mittarin omista lukemista mitenkään, vaan vasta vertailussa
parempaan mittariin eli kalibroinnissa. Mittari C on päinvastainen:
yksittäinen lukema voi olla yli puoli astetta pielessä, mutta keskiarvo
on lähellä oikeaa ja paranee, kun lukemia otetaan lisää.

Mittari D on salakavalin. Sen näyttö etenee puolen asteen askelin, ja
kaikki 50 lukemaa ovat samat. Hajonta nolla ei tarkoita, että mittaus
olisi täydellinen; se tarkoittaa, että erottelukyky peittää vaihtelun.
Lukeman 25,0 takana voi olla mikä tahansa arvo väliltä 24,75–25,25 °C.
Luvussa 7 nähdään sama ilmiö AD-muuntimessa: jos kohinaa on vähemmän
kuin yksi askel, keskiarvoistaminen ei auta.

Erottelukyky ei siis ole tarkkuutta. Kuusinumeroinen näyttö kertoo,
kuinka pieniä muutoksia laite erottaa, ei sitä, kuinka oikeassa se on.
Halvan mittarin viimeiset numerot ovat usein pelkkää erottelukykyä.

## Tuloksen ilmoittaminen

Laskin ja ohjelma tuottavat niin monta numeroa kuin liukuluvussa on.
Tulokseen niistä kuuluu vain osa, ja epävarmuus kertoo, mikä osa:

- Epävarmuus ilmoitetaan enintään kahdella merkitsevällä numerolla.
  Epävarmuuden oma epävarmuus on harvoin alle kymmenen prosentin, joten
  enemmät numerot eivät tarkoita mitään.
- Arvo pyöristetään samaan desimaaliin kuin epävarmuus.
- Kattavuuskerroin $k$ tai kattavuustodennäköisyys ilmoitetaan aina.
- Välituloksissa pidetään kaikki numerot. Pyöristys tehdään vasta
  lopputulokselle, muuten pyöristysvirheet kasautuvat.

Moduulin `epavarmuus.py` funktio `ilmoita` tekee pyöristyksen:

```{.python tiedosto="esimerkit/epavarmuus.py" osa="ilmoita"}
```

```{.python tiedosto="esimerkit/02-ilmoitus.py" osa="ilmoitus"}
```

```{.tuloste tiedosto="esimerkit/02-ilmoitus.odotettu"}
```

Viimeinen rivi näyttää, miksi etuliitteet ovat olemassa: tulos
(123,5 ± 6,1) µA on luettavampi kuin rivi nollia. Etuliite valitaan
niin, että lukuarvo on välillä 0,1–1000.

Kun epävarmuutta ei ilmoiteta erikseen, lukija tulkitsee viimeisen
numeron epävarmaksi. Merkintä 4,70 V väittää enemmän kuin 4,7 V: se
väittää, että sadasosatkin tunnetaan. Taulukoissa ja lokitiedostoissa
tämä hiljainen sopimus on usein ainoa tieto tuloksen laadusta, joten
desimaaleja ei pidä kirjoittaa enempää kuin mittaus kantaa.

## Käytännössä

- Määrittele mittaussuure ennen kuin valitset laitteen: mistä kohdasta,
  missä olosuhteissa ja minkä ajan keskiarvona.
- Kirjoita yksikkö jokaiseen muuttujaan tai sarakkeeseen, joka sisältää
  mittaustuloksen. Ohjelmakoodissa yksikön voi liittää nimeen
  (`paine_bar`) tai kommenttiin.
- Lukemien pieni hajonta ei todista mitään harhasta. Harha selviää vain
  vertaamalla tunnettuun arvoon.
- Älä päättele mittarin hyvyyttä näytön numeroiden määrästä. Katso
  datalehden virherajat.
- Säilytä mittarin kalibrointitodistus ja merkitse tuloksiin, millä
  mittarilla ja milloin ne on tehty.

## Itsearviointi

- Osaat selittää, miksi mittaustulos ilman yksikköä ja epävarmuutta on
  vajaa.
- Osaat erottaa harhan, täsmällisyyden ja erottelukyvyn ja antaa
  esimerkin mittarista, jossa yksi niistä on hyvä ja toinen huono.
- Osaat kuvata jäljitettävyysketjun ja kertoa, mitä kalibrointitodistus
  sisältää.
- Osaat pyöristää tuloksen ja epävarmuuden oikeaan määrään numeroita.
- Osaat selittää, miksi systemaattinen virhe ei pienene mittausta
  toistamalla.
