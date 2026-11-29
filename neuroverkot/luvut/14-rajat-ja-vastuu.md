# Rajat ja vastuullinen käyttö

Neuroverkko on sovitettu funktio. Se toimii niin hyvin kuin
opetusdata, häviöfunktio ja arviointi antavat myöten, eikä sillä ole
käsitystä siitä, mihin sitä käytetään. Tämä luku kokoaa rajat, jotka
ovat tulleet esiin mittauksissa pitkin tutoriaalia, lisää niihin yhden
uuden ja käy läpi, mitä ne tarkoittavat, kun verkkoa käytetään
päätöksiin, jotka koskevat ihmisiä.

## Vastakkaisesimerkit

Luvussa 8 nähtiin, että yhden pikselin siirto romahduttaa
numeroluokittimen. Siirto on sentään muutos, jonka ihminen huomaa.
**Vastakkaisesimerkki** (engl. adversarial example) on syöte, jota on
muutettu niin vähän, ettei ihminen näe eroa tai pidä sitä
merkityksellisenä, mutta jonka verkko luokittelee väärin.

Sellaisen löytää samalla työkalulla, jolla verkko opetetaan.
Opetuksessa lasketaan häviön gradientti painojen suhteen ja muutetaan
painoja häviötä pienentävään suuntaan. Nyt painot pidetään paikallaan
ja lasketaan gradientti **syötteen** suhteen:

```{.python tiedosto="esimerkit/14-vastakkainen.py" osa="gradientti"}
```

Gradientti kertoo jokaiselle pikselille, kumpaan suuntaan sen
muuttaminen kasvattaa häviötä. Muutetaan jokaista pikseliä saman
pienen määrän $\varepsilon$ tähän suuntaan. Vertailuksi tehdään
täsmälleen yhtä suuri muutos, jonka suunta arvotaan:

```{.python tiedosto="esimerkit/14-vastakkainen.py" osa="hyokkays"}
```

```{.tuloste tiedosto="esimerkit/14-vastakkainen.odotettu"}
```

![Neljä testikuvaa, jotka verkko luokittelee oikein, ja samat kuvat, kun jokaista pikseliä on muutettu 0,1 häviötä kasvattavaan suuntaan (violetti: arvoa kasvatettu, oranssi: pienennetty). Ihmiselle numerot ovat samat, verkolle eivät.](kuvat/vastakkainen.png){width=66%}

Kun jokaista pikseliä muutetaan kymmenesosan asteikon verran,
satunnainen muutos pudottaa osuvuuden 0,98:sta 0,95:een, mutta
gradientin mukaan valittu 0,31:een. Viidenneksen muutoksella verkko
luokittelee väärin lähes jokaisen kuvan.

Selitys on ulottuvuuksien määrässä. Verkon ensimmäinen kerros laskee
painotettuja summia 64 pikselistä. Kun jokaista pikseliä muutetaan
määrä $\varepsilon$ painon merkin suuntaan, summa muuttuu määrän
$\varepsilon \sum_i |w_i|$: kaikki muutokset vaikuttavat samaan
suuntaan ja kertyvät. Satunnaisessa muutoksessa ne enimmäkseen
kumoavat toisensa. Mitä enemmän syötteessä on ulottuvuuksia, sitä
pienempi muutos alkiota kohti riittää, ja megapikselin kuvassa se on
alle näkökynnyksen.

Sama koskee suuria kuvaverkkoja ja kielimalleja, eikä täysin pitävää
korjausta tunneta. Opettaminen vastakkaisesimerkeillä parantaa
kestävyyttä mutta ei poista ongelmaa. Käytännön johtopäätös: jos jollakin on syy ja
mahdollisuus muokata verkon syötettä, verkon tulokseen ei voi luottaa
ilman muuta varmistusta.

## Jakauman siirtymä

Vastakkaisesimerkki on tahallinen. Tavallisempi ongelma on tahaton:
käytön aikainen data on erilaista kuin opetusdata. Tutoriaalissa tämä
mitattiin kolmesti:

- Luvussa 2 verkko sovitti käyrän opetusvälillä ja ennusti välin
  ulkopuolella mielivaltaisia arvoja.
- Luvussa 8 yhden pikselin siirto pudotti osuvuuden 0,98:sta noin
  puoleen.
- Luvussa 12 kielimalli tuotti uskottavan näköistä tekstiä myös
  silloin, kun sillä ei ollut siihen perusteita.

Yhteistä on, että verkko ei ilmoita olevansa vieraalla alueella.
Softmax antaa aina todennäköisyydet, jotka summautuvat ykköseen, ja ne
voivat olla lähellä ykköstä syötteelle, joka ei muistuta mitään
opetusdatassa. Mallin oma varmuus ei siis ole luotettava merkki siitä,
että syöte on tuttu. Käytössä tarvitaan erillinen seuranta: syötteiden
jakaumaa ja ennusteiden osuvuutta verrataan säännöllisesti siihen,
mitä opetushetkellä mitattiin.

## Selitettävyys

Lineaarisen mallin päätöksen voi lukea kertoimista. Verkon päätös on
tuhansien tai miljardien painojen yhteistulos, eikä sille ole vastaavaa
lukutapaa. Käytössä on kaksi osittaista keinoa:

- **Herkkyyskartta.** Syötteen gradientti, sama joka edellä laskettiin,
  kertoo, mitkä pikselit vaikuttavat tulokseen eniten juuri tämän
  syötteen kohdalla. Se on paikallinen tieto: se ei kerro, miksi ne
  vaikuttavat.
- **Huomiopainot** kertovat, mistä kohdista tieto siirtyi (luku 10),
  mutta eivät sitä, mitä tietoa siirtyi tai miten sitä käytettiin.

Molemmat ovat jälkikäteistä tulkintaa. Jos päätös on voitava perustella sille, jota
se koskee, esimerkiksi luottopäätös tai hakemuksen hylkääminen,
lähtökohdaksi kannattaa ottaa malli, joka on tulkittava rakenteeltaan.
Tällaisia käsitellään taidossa *Koneoppiminen*.

## Vinoumat

Verkko oppii sen, mitä datassa on, mukaan lukien sen, mitä siinä ei
pitäisi olla. Kolme mekanismia toistuu:

- **Aliedustus.** Jos jotain ryhmää on opetusdatassa vähän, malli on
  sille huonompi. Keskimääräinen osuvuus ei paljasta tätä.
- **Historian toistaminen.** Jos opetusdatan vastaukset ovat aiempia
  ihmisten päätöksiä, malli oppii myös niiden syrjivät käytännöt ja
  soveltaa niitä johdonmukaisesti.
- **Sijaismuuttujat.** Kielletyn piirteen poistaminen syötteestä ei
  riitä, jos muut piirteet (asuinalue, nimi, sanavalinnat) ennustavat
  sitä.

Vastatoimet ovat mittaamista: osuvuus ja virhetyypit lasketaan
erikseen jokaiselle ryhmälle, jota päätös koskee, ja opetusdatan
koostumus dokumentoidaan. Mallin kasvattaminen ei korjaa vinoumaa.
Suurempi malli oppii sen tarkemmin.

## Tietosuoja ja tekijänoikeus

Suurten mallien koulutusdata on kerätty laajasti, ja siinä on
henkilötietoja ja tekijänoikeuden suojaamia teoksia. Luvun 12 koe
näytti mekanismin, jonka vuoksi tällä on merkitystä: malli voi
tallettaa koulutusdataansa sellaisenaan ja toistaa sitä.

Oikeudellinen tilanne vaihtelee maittain ja on monilta osin
ratkaisematta, joten tässä todetaan vain tekniset lähtökohdat, joista
jokaisen mallia opettavan tai käyttävän on huolehdittava:

- **Tunne opetusdatan alkuperä ja lisenssi.** Sama koskee valmiiksi
  opetettua mallia: sen käyttöehdot ja koulutusdatan kuvaus kuuluvat
  valintaperusteisiin.
- **Henkilötiedot ovat henkilötietoja myös opetusdatassa.** EU:ssa
  tietosuoja-asetus koskee niiden käsittelyä siinä missä muutakin, ja
  painoihin talletetun tiedon poistaminen jälkikäteen on teknisesti
  vaikeaa.
- **Syöte on tiedon luovutus.** Kun luottamuksellista tietoa annetaan
  ulkopuolisen ylläpitämälle mallille, se siirtyy toiselle osapuolelle.
- **Tuotos voi sisältää suojattua aineistoa.** Mallin tuottama teksti,
  koodi tai kuva on tarkistettava kuten mikä tahansa ulkoa tuotu
  aineisto.

Korkean riskin käyttökohteille, kuten rekrytointiin, luotonantoon ja
viranomaispäätöksiin, on EU:ssa lisäksi oma sääntelynsä, joka edellyttää
muun muassa dokumentointia ja ihmisen valvontaa.

## Milloin neuroverkko on väärä työkalu

Verkko on oikea valinta, kun syöte on kuva, ääni tai teksti, dataa on
paljon ja piirteitä ei osata kirjoittaa käsin. Monessa muussa
tilanteessa jokin muu on parempi:

| Tilanne | Parempi lähtökohta |
|---|---|
| Taulukkomuotoinen data, satoja tai tuhansia rivejä | lineaarinen malli tai puumallit (*Koneoppiminen*) |
| Päätös on perusteltava | tulkittava malli |
| Säännöt tunnetaan | tavallinen ohjelma |
| Tarvitaan tarkka tai taattu tulos | algoritmi, laskenta, haku |
| Dataa on vähän eikä valmista esitystä ole | yksinkertainen malli ja käsin tehdyt piirteet |

Luvun 8 koe on tästä esimerkki: 650 parametrin softmax-regressio
luokitteli numerot yhtä hyvin kuin yksikään verkko. Yksinkertainen
malli on myös vertailukohta, jota vasten verkon lisähyöty mitataan.

## Käytännössä

- **Testaa datalla, joka poikkeaa opetusdatasta** tavoilla, joita
  käytössä esiintyy: siirrot, kohina, eri laite, eri ajankohta.
- **Älä käytä mallin varmuutta varoitusvalona.** Seuraa syötteiden
  jakaumaa ja osuvuutta käytön aikana erikseen.
- **Jätä päätös ihmiselle,** kun virheen seuraus on vakava tai
  peruuttamaton.

## Itsearviointi

- Osaat laskea vastakkaisesimerkin syötteen gradientin avulla ja
  selittää, miksi pieni muutos riittää suuressa ulottuvuudessa.
- Osaat antaa esimerkkejä jakauman siirtymästä ja perustella, miksi
  softmaxin todennäköisyys ei paljasta sitä.
- Osaat kuvata kaksi selitettävyyden keinoa ja niiden rajat.
- Osaat nimetä kolme mekanismia, joilla data tuottaa vinoutuneen
  mallin, ja kertoa, miten vinoumaa mitataan.
- Osaat perustella, miksi koulutusdatan muistaminen koskee tietosuojaa
  ja tekijänoikeutta.
- Osaat tunnistaa tilanteita, joissa neuroverkko on väärä työkalu.
