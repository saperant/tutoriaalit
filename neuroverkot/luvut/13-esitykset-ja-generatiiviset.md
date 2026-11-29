# Esitysten oppiminen ja generatiiviset mallit

Tähän asti verkot ovat oppineet kuvauksen syötteestä annettuun
vastaukseen. Tämä luku käy lyhyesti läpi kolme suuntausta, joissa
tavoite on toinen: hyödyllisen esityksen oppiminen ilman luokkia, uuden
datan tuottaminen ja oppiminen palkkiosta. Jokaisesta annetaan
perusajatus ja yhdestä toteutus. Muut ovat laajoja aloja, joista
kerrotaan vain sen verran, että niiden suhde edellisiin lukuihin on
selvä.

## Autoenkooderi

**Autoenkooderi** on verkko, jonka kohde on sen oma syöte. Tehtävä
olisi triviaali, ellei verkon keskellä olisi **pullonkaulaa**:
kerrosta, jossa on paljon vähemmän neuroneita kuin syötteessä.
**Kooderi** tiivistää syötteen pullonkaulan kokoiseksi **koodiksi**, ja
**dekooderi** palauttaa siitä syötteen niin hyvin kuin pystyy. Jotta
palautus onnistuu, koodiin on mahdutettava se, mikä syötteissä
vaihtelee, ja jätettävä pois se, mikä on kaikille yhteistä.

```{.python tiedosto="esimerkit/13-autoenkooderi.py" osa="malli"}
```

Opetus on regressiota neliövirheellä, ja luokkia ei käytetä lainkaan.
Vertailukohta on taidon *Koneoppiminen* pääkomponenttianalyysi. Se on
paras mahdollinen **lineaarinen** pakkaus: lineaarinen autoenkooderi
oppii saman aliavaruuden.


Pakataan 64 pikselin numerokuvat kahteen lukuun. Koodin hyödyllisyyttä
mitataan kahdella tavalla: kuinka hyvin kuva palautuu, ja kuinka hyvin
luokat erottuvat koodissa, vaikka luokkia ei opetuksessa käytetty.
Jälkimmäinen mitataan yksinkertaisella luokittimella, joka antaa
jokaiselle testikuvalle sen luokan, jonka opetuskuvien koodien
keskipiste on lähimpänä.

```{.tuloste tiedosto="esimerkit/13-autoenkooderi.odotettu"}
```

![Testikuvien kaksiulotteiset koodit, väri ja numero kertovat luokan. Luokkia ei käytetty kummankaan menetelmän opetuksessa.](kuvat/autoenkooderi.png){width=84%}

Epälineaarinen autoenkooderi palauttaa kuvat kolmanneksen pienemmällä
virheellä, ja luokat erottuvat sen koodissa paremmin. Kahteen lukuun ei
silti mahdu kaikkea: osa numeroista menee päällekkäin kummassakin.

Koodia kutsutaan syötteen **esitykseksi** (engl. representation).
Hyvää esitystä voi käyttää moneen tarkoitukseen: visualisointiin,
samankaltaisten havaintojen hakuun, poikkeamien tunnistukseen (huonosti
palautuva syöte on erilainen kuin opetusdata) ja lähtökohdaksi
luokittimelle, kun luokiteltuja esimerkkejä on vähän.

## Itseohjattu oppiminen

Autoenkooderi on esimerkki yleisemmästä ajatuksesta. **Itseohjatussa
oppimisessa** (engl. self-supervised learning) opetustehtävä
muodostetaan datasta itsestään, jolloin luokiteltua aineistoa ei
tarvita. Tehtävä ei ole päämäärä vaan keino: sen ratkaiseminen pakottaa
verkon oppimaan esityksen, jota käytetään muualla. Tavallisimmat
tehtävät ovat:

- **Seuraavan osan ennustaminen.** Kielimallin esikoulutus (luku 12).
- **Peitetyn osan täyttäminen.** Tekstistä peitetään satunnaisia
  tokeneita tai kuvasta paloja, ja verkko ennustaa ne ympäristön
  perusteella.
- **Kahden näkymän vertailu.** Samasta kuvasta tehdään kaksi muunnettua
  versiota (rajaus, värimuutos), ja verkko opetetaan antamaan niille
  samanlainen esitys ja eri kuville erilainen.

Tämän jälkeen verkko hienosäädetään varsinaiseen tehtävään pienellä
luokitellulla aineistolla. Tapa on syrjäyttänyt puhtaan ohjatun
oppimisen aloilla, joilla raakadataa on paljon ja luokittelu on kallista,
eli lähes kaikkialla.

## Generatiiviset mallit

**Generatiivinen malli** oppii datan jakauman niin, että siitä voi
tuottaa uusia näytteitä. Menetelmäperheitä on neljä:

- **Autoregressiivinen malli** tuottaa näytteen osa kerrallaan,
  jokainen osa ehdollistettuna edellisiin. Kielimalli on tällainen
  (luku 11). Todennäköisyys saadaan tarkasti, mutta tuottaminen on
  peräkkäistä.
- **Variaatioautoenkooderi** on autoenkooderi, jonka koodit pakotetaan
  opetuksessa noudattamaan tunnettua jakaumaa. Silloin uuden näytteen
  saa arpomalla koodin tästä jakaumasta ja ajamalla sen dekooderin
  läpi.
- **Kilpaileva verkkopari** (engl. generative adversarial network,
  vuodelta 2014) opettaa kahta verkkoa toisiaan vastaan: toinen tuottaa
  näytteitä ja toinen yrittää erottaa ne aidoista. Opetus on epävakaa,
  ja kuvien tuottamisessa menetelmä on väistynyt diffuusiomallien
  tieltä.
- **Diffuusiomalli** on nykyisen kuvien ja äänen tuottamisen
  perusmenetelmä.

Diffuusiomallin ajatus on kaksivaiheinen. Opetusdataan lisätään
kohinaa vähitellen niin monessa askeleessa, että lopputulos on pelkkää
kohinaa. Tämä suunta ei vaadi oppimista. Verkko opetetaan kulkemaan
toiseen suuntaan: se saa kohinaisen kuvan ja kohinan tason ja ennustaa,
mikä osa kuvasta on kohinaa. Häviö on tavallinen neliövirhe, joten
opetus on vakaata regressiota. Uusi kuva tuotetaan aloittamalla
puhtaasta kohinasta ja poistamalla sitä askel kerrallaan verkon
ennusteen mukaan. Kun verkolle annetaan lisäsyötteenä tekstin esitys
(huomiomekanismin kautta), kohinanpoisto ohjautuu kohti kuvaa, joka
vastaa tekstiä. Hinta on hitaus: yksi kuva vaatii kymmeniä kulkuja
verkon läpi.

Kaikkia perheitä koskee sama varaus kuin kielimalleja. Malli tuottaa
näytteitä, jotka ovat koulutusdatan jakauman mukaan uskottavia. Se ei
tarkista, vastaako näyte mitään todellista.

## Vahvistusoppiminen neuroverkolla

**Vahvistusoppimisessa** ei ole oikeita vastauksia, vaan toimija
kokeilee tekoja ja saa palkkion, usein vasta pitkän tekosarjan
jälkeen. Menetelmät (arvofunktiot, Q-oppiminen, toimintaperiaatteen
gradientti) kuuluvat taitoon *Tekoälyn perusteet: haku, päättely ja
päätöksenteko*. Neuroverkon osuus on toimia funktion approksimoijana,
kun tiloja on liikaa taulukoitavaksi: verkko saa syötteenä tilan
(pelilaudan, kameran kuvan) ja antaa tekojen arvot tai
todennäköisyydet.

Yhdistelmä on vaikeampi opettaa kuin ohjattu oppiminen, ja syyt
näkyvät tämän tutoriaalin käsitteistä. Opetusdata ei ole kiinteä, vaan
se riippuu verkon omasta käyttäytymisestä ja muuttuu opetuksen aikana.
Peräkkäiset havainnot korreloivat, mikä rikkoo mini-erien
riippumattomuusoletuksen. Ja palkkio on harva ja kohinainen
opetussignaali verrattuna jokaisen esimerkin oikeaan vastaukseen.

## Käytännössä

- **Kokeile PCA:ta ennen autoenkooderia.** Se on nopea, sillä ei ole
  hyperparametreja, ja se kertoo, kuinka paljon lineaarinen pakkaus jo
  antaa.
- **Jos luokiteltua dataa on vähän, käytä valmiiksi opetettua
  esitystä** ja opeta sen päälle pieni malli.
- **Poikkeamien tunnistus palautusvirheellä** on yksinkertainen ja
  usein toimiva. Tarkista silti, että malli ei palauta hyvin myös
  poikkeamia.
- **Generatiivisen mallin tuotos ei ole havainto.** Tuotettua kuvaa
  tai dataa ei voi käyttää todisteena mistään.
- **Vahvistusoppimista käytetään vasta, kun ohjattu oppiminen ei
  riitä.** Jos oikeat teot voidaan kerätä esimerkeiksi, tavallinen
  luokittelu on helpompi ja vakaampi.

## Itsearviointi

- Osaat selittää, miksi autoenkooderi tarvitsee pullonkaulan ja mitä
  koodi esittää.
- Osaat verrata autoenkooderia pääkomponenttianalyysiin ja mitata
  koodin laatua palautusvirheellä.
- Osaat antaa kolme esimerkkiä itseohjatun oppimisen tehtävistä ja
  kertoa, miksi niitä käytetään.
- Osaat kuvata diffuusiomallin opetuksen ja näytteen tuottamisen
  periaatteen.
- Osaat kertoa, mikä on neuroverkon rooli vahvistusoppimisessa ja miksi
  yhdistelmä on vaikea opettaa.
