# Kalibrointi ja linearisointi

Edellisen luvun budjetissa kalibrointi pienensi vaa'an epävarmuuden
kuudesosaan. Kalibrointi on mittaustekniikan tehokkain yksittäinen
toimenpide, koska se korvaa valmistajan koko tuotantoerälle lupaamat
rajat yhden yksilön mitatulla käytöksellä. Tässä luvussa kalibroidaan
paineanturi yhdellä, kahdella ja usealla pisteellä, arvioidaan
kalibrointikäyrän epävarmuus ja käsitellään linearisointi eli
epälineaarisen ominaiskäyrän kääntäminen ohjelmassa.

## Mitä kalibrointi on

*Kalibroinnissa* mittalaitteen näyttämää verrataan vertailuarvoon,
jonka epävarmuus tunnetaan, ja tulokseksi saadaan näyttämän ja
vertailuarvon välinen yhteys epävarmuuksineen. Vertailuarvo tulee
jäljitettävästi kalibroidusta mittarista tai mittanormaalista, kuten
punnuksesta tai kiintopistekennosta.

Kolme sanaa menee helposti sekaisin:

- *Kalibrointi* selvittää poikkeaman. Laitetta ei muuteta.
- *Viritys* eli säätö muuttaa laitetta niin, että poikkeama pienenee:
  kerroin ohjelmassa, trimmeri piirilevyllä. Virityksen jälkeen laite
  kalibroidaan uudelleen.
- *Varmennus* toteaa, täyttääkö laite sille asetetut virherajat.

Vertailumittarin pitää olla selvästi parempi kuin kalibroitavan.
Tavallinen nyrkkisääntö on, että vertailun epävarmuus on enintään
neljäsosa kalibroitavan laitteen tavoitellusta epävarmuudesta. Silloin
se kasvattaa kokonaisepävarmuutta vain kolme prosenttia.

Kalibroitavana on paineanturi, jonka datalehti lupaa lähdön 0,5–4,5 V
paineilla 0–10 bar. Moduulin funktio `todellinen` on tämän
anturiyksilön oikea käytös, jota kalibroija ei tunne mutta jonka
simulaatio tuntee:

```{.python tiedosto="esimerkit/paineanturi.py" osa="anturi"}
```

```{.tuloste tiedosto="esimerkit/paineanturi.odotettu"}
```

Yksilö näyttää nollapaineessa 0,1 bar ja täydessä paineessa 0,25 bar
liikaa. Virhe on datalehden toleranssien sisällä mutta liian suuri
moneen käyttöön.

## Yhden ja kahden pisteen kalibrointi

Yksinkertaisimmillaan kalibrointi on yksi piste. Anturi päästetään
ilmanpaineeseen, luetaan näyttämä ja vähennetään se kaikista
myöhemmistä tuloksista. Tämä on *nollaus* eli taaraus. Kahdella
pisteellä saadaan sekä nollavirhe että herkkyys: suora kulkee
kummankin kalibrointipisteen kautta.

```{.python tiedosto="esimerkit/08-kaksipiste.py" osa="kalibroinnit"}
```

```{.tuloste tiedosto="esimerkit/08-kaksipiste.odotettu"}
```

Nollaus poistaa virheen alueen alapäästä, mutta herkkyysvirhe kasvaa
lukeman mukana ja on täydessä paineessa yhä 0,15 bar. Kahden pisteen
kalibrointi nollaa virheen molemmista päistä, ja jäljelle jää käyrän
kaarevuus: suurin virhe, 0,05 bar, on alueen keskellä. Kahdella
pisteellä ei voi nähdä epälineaarisuutta, koska kahden pisteen kautta
kulkee aina suora. Jos kalibrointipisteitä on vain kaksi,
epälineaarisuus otetaan budjettiin datalehden arvona.

Kalibrointipisteiden paikalla on väliä. Pisteet alueen päissä antavat
kulmakertoimen tarkimmin, mutta jos mittaukset tehdään enimmäkseen
kapealla alueella, pisteet kannattaa sijoittaa sen ympärille.

## Kalibrointikäyrä sovitteena

Kun pisteitä on enemmän kuin mallissa on parametreja, käyrä sovitetaan
pienimmän neliösumman menetelmällä. Menetelmä on tuttu taidoista
*Todennäköisyys ja tilastot* ja *Numeeriset menetelmät*. Kalibrointiin
se tuo kaksi etua: lukemien kohina keskiarvoistuu, ja jäännökset
kertovat, sopiiko malli.

Anturia mitataan kuudella vertailupaineella, kolme lukemaa kussakin:

```{.python tiedosto="esimerkit/08-sovite.py" osa="mittaus"}
```

Sovite tehdään käänteiseen suuntaan, paine jännitteen funktiona, koska
sitä käytetään mittauksessa. `np.polyfit` palauttaa kertoimien lisäksi
niiden kovarianssimatriisin, josta saadaan sovitekäyrän epävarmuus
missä tahansa kohdassa:

```{.python tiedosto="esimerkit/08-sovite.py" osa="sovita"}
```

```{.python tiedosto="esimerkit/08-sovite.py" osa="vertailu"}
```

```{.tuloste tiedosto="esimerkit/08-sovite.odotettu"}
```

![Kalibrointipisteet ja sovitteet sekä niiden jäännökset. Suoran
jäännökset muodostavat kaaren, mikä paljastaa väärän mallin. Toisen
asteen sovitteen jäännökset ovat satunnaista
kohinaa.](kuvat/kalibrointi.png){width=100%}

Jäännöskuva on kalibroinnin tärkein tarkistus. Suoran jäännökset ovat
alueen päissä negatiivisia ja keskellä positiivisia. Tällainen
säännöllinen kuvio tarkoittaa, että mallista puuttuu jotain, tässä
kaarevuus. Toisen asteen polynomin jäännöksissä ei ole kuviota, ja
niiden hajonta, 7 mbar, on samaa suuruusluokkaa kuin lukemien 2 mV:n
kohina paineeksi muutettuna (5 mbar).

Tulosteesta näkyy myös, mitä sovitteen laskennallinen epävarmuus
tarkoittaa ja mitä ei. Se kuvaa vain kohinan vaikutusta kertoimiin ja
olettaa mallin oikeaksi. Suoran virhe 5 baarin kohdalla on −22 mbar,
vaikka sovitteen epävarmuudeksi lasketaan 5 mbar: mallivirhe ei näy
luvussa. Toisen asteen sovitteessa virheet ovat epävarmuuden sisällä.

Kolmas havainto koskee kalibrointialueen ulkopuolta. Kohdassa 12 bar
suoran virhe on kolminkertainen alueen reunaan verrattuna, ja
polynominkin epävarmuus kaksinkertaistuu. Sovite kertoo anturin
käytöksestä vain siellä, missä sitä on mitattu. Korkean asteen polynomi
voi kulkea jokaisen kalibrointipisteen kautta ja karata heti niiden
ulkopuolella, joten astetta ei nosteta suuremmaksi kuin jäännökset
vaativat, ja pisteitä pitää olla selvästi enemmän kuin kertoimia.

## Kalibroinnin epävarmuus ja voimassaolo

Kalibroidun mittarin epävarmuus ei ole pelkkä sovitteen epävarmuus.
Budjettiin kuuluvat:

| Osuus | Mistä saadaan |
|------------------------------------------|----------------------------------|
| vertailumittarin epävarmuus | sen kalibrointitodistus |
| sovitteen epävarmuus | kovarianssimatriisi tai toistokokeet |
| kalibroitavan laitteen toistettavuus ja erottelukyky | jäännösten hajonta |
| mallin puute (epälineaarisuus, hystereesi) | jäännösten kuvio, nousevat ja laskevat sarjat |
| olosuhteiden ero kalibroinnin ja käytön välillä | lämpötilakertoimet |
| ryömintä kalibroinnin jälkeen | kalibrointihistoria tai datalehti |

Kaksi viimeistä riviä tekevät kalibroinnista määräaikaisen. Tulos
kuvaa laitetta kalibrointihetkellä ja kalibrointiolosuhteissa, ja
laitteen ominaisuudet muuttuvat ajan, lämpötilan ja rasituksen mukana.
Kalibrointiväli valitaan niin, että ryömintä pysyy välin aikana
sallituissa rajoissa. Paras tieto ryöminnästä on laitteen oma historia:
kun peräkkäisten kalibrointien tulokset tallennetaan, niistä näkee,
kuinka nopeasti laite muuttuu ja voiko väliä pidentää.

Kalibrointi tehdään koko ketjulle aina kun mahdollista. Jos anturi,
vahvistin ja AD-muunnin kalibroidaan yhdessä, yhteen käyrään
sisältyvät kaikkien lohkojen nolla- ja vahvistusvirheet, eikä niitä
tarvitse tuntea erikseen.

## Linearisointi: Steinhartin ja Hartin yhtälö

Kun anturin ominaiskäyrä on voimakkaasti epälineaarinen, kalibrointi
ja käyrän kääntäminen ovat sama tehtävä. NTC-termistorin beeta-malli
on kahden parametrin likiarvo. Tarkempi malli on Steinhartin ja Hartin
yhtälö, jossa on kolme kerrointa:

$$
\frac{1}{T} = a + b \ln R + c\,(\ln R)^3 .
$$

```{.python tiedosto="esimerkit/anturit.py" osa="steinhart"}
```

Yhtälö on kertoimien suhteen lineaarinen, joten kertoimet saadaan
kolmesta kalibrointipisteestä ratkaisemalla kolmen yhtälön ryhmä.
Beeta-mallin kaksi parametria saadaan kahdesta pisteestä.
Simulaation termistorin käyrässä on mukana toisen asteen termi, jota
kumpikaan malli ei sisällä, joten kumpikin on likiarvo, kuten
todellisuudessakin.

```{.python tiedosto="esimerkit/08-steinhart.py" osa="beeta"}
```

```{.python tiedosto="esimerkit/08-steinhart.py" osa="kolme"}
```

```{.python tiedosto="esimerkit/08-steinhart.py" osa="virheet"}
```

```{.tuloste tiedosto="esimerkit/08-steinhart.odotettu"}
```

Beeta-malli osuu kalibrointipisteisiinsä ja on niiden välissä ja
ulkopuolella enimmillään puoli astetta pielessä. Steinhartin ja Hartin yhtälö
kolmella pisteellä pysyy koko alueella 0–100 °C parin sadasosa-asteen
sisällä. Kolmas kalibrointipiste paransi tulosta
kolmekymmenkertaisesti. Kalibrointipisteiden oma epävarmuus siirtyy
luonnollisesti käyrään: jos vertailulämpömittari on 0,1 °C pielessä,
on käyräkin.

## Linearisointi hakutaulukolla

Mikrokontrollerissa logaritmi ja jakolasku voivat olla liian hitaita
tai liukulukuja ei ole käytössä. Silloin käänteinen ominaiskäyrä
tallennetaan taulukoksi ja väliarvot lasketaan lineaarisella
interpoloinnilla. Taulukko tehdään suoraan AD-muuntimen koodista
lämpötilaan, jolloin siihen sisältyvät sekä termistorin käyrä että
jännitteenjako:

```{.python tiedosto="esimerkit/08-taulukko.py" osa="taulukko"}
```

```{.python tiedosto="esimerkit/08-taulukko.py" osa="virhe"}
```

Platinavastukselle sama tehdään resistanssista lämpötilaan:

```{.python tiedosto="esimerkit/08-taulukko.py" osa="pt100"}
```

```{.tuloste tiedosto="esimerkit/08-taulukko.odotettu"}
```

![Vasemmalla beeta-mallin ja Steinhartin ja Hartin yhtälön virhe
lämpötilan funktiona. Oikealla hakutaulukon interpolointivirhe
taulukon koon funktiona: kun taulukko on tiheä, pisteiden
kaksinkertaistaminen pienentää virheen noin
neljäsosaan.](kuvat/linearisointi.png){width=100%}

Lineaarisen interpoloinnin virhe on verrannollinen askeleen neliöön ja
käyrän kaarevuuteen, joten tiheässä taulukossa pisteiden
kaksinkertaistaminen pienentää virheen neljäsosaan. Termistorin jyrkkä
käyrä vaatii 65 pistettä runsaan kymmenesosa-asteen tarkkuuteen, kun
lähes suoralle platinavastukselle riittää kymmenkunta. Tasavälinen taulukko on yksinkertaisin, koska
indeksi saadaan koodista siirrolla, mutta se tuhlaa pisteitä käyrän
suoriin osiin. Jos muisti on tiukalla, pisteet sijoitetaan tiheämmin
sinne, missä käyrä kaartuu.

Taulukko ja kaava eivät ole kalibroinnin vaihtoehtoja vaan sen
tallennusmuotoja. Taulukkoon voi laskea yksilön kalibroidun käyrän
yhtä hyvin kuin datalehden nimelliskäyrän.

## Käytännössä

- Kalibroi koko mittausketju yhtenä kokonaisuutena ja samoissa
  olosuhteissa, joissa sitä käytetään.
- Ota kalibrointipisteitä koko käyttöalueelta ja enemmän kuin mallissa
  on kertoimia. Mittaa pisteet sekä nousevassa että laskevassa
  järjestyksessä, jolloin hystereesi tulee näkyviin.
- Piirrä jäännökset aina. Säännöllinen kuvio tarkoittaa väärää mallia,
  yksittäinen poikkeava piste virhettä mittauksessa.
- Älä käytä kalibrointikäyrää kalibrointialueen ulkopuolella.
- Tallenna kalibrointikertoimet versioituina päivämäärän,
  vertailumittarin ja olosuhteiden kanssa, ja säilytä vanhat. Historia
  kertoo ryöminnän.
- Tarkista kalibrointi välitarkastuksella: yksi tunnettu piste
  säännöllisesti mitattuna paljastaa muutoksen ennen seuraavaa
  kalibrointia.

## Itsearviointi

- Osaat erottaa kalibroinnin, virityksen ja varmennuksen.
- Osaat tehdä yhden ja kahden pisteen kalibroinnin ja kertoa, mitkä
  virheet kumpikin poistaa.
- Osaat sovittaa kalibrointikäyrän usean pisteen dataan, tulkita
  jäännöskuvan ja arvioida sovitteen epävarmuuden.
- Osaat luetella kalibroidun mittarin epävarmuuden osat ja perustella
  kalibrointivälin.
- Osaat linearisoida termistorin Steinhartin ja Hartin yhtälöllä tai
  hakutaulukolla ja arvioida linearisoinnin virheen.
