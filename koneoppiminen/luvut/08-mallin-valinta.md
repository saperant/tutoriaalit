# Mallin valinta ja arviointi

Edellisissä luvuissa hyperparametrit valittiin yhdellä
validointijoukolla. Tässä luvussa arviointia tarkennetaan: miten
pienestä aineistosta saadaan vakaa arvio, miten arvio menee
huomaamatta pieleen, kuinka epävarma lopullinen tulos on ja mitä
tapahtuu, kun data käytössä ei vastaa opetusdataa.

## Ristiinvalidointi

Yksi validointijoukko on kompromissi: suuri validointijoukko vie dataa
opetukselta, ja pienen arvio heiluu. **Ristiinvalidointi** käyttää
jokaista havaintoa molempiin. Aineisto jaetaan $k$ osaan (taitokseen),
ja malli sovitetaan $k$ kertaa niin, että kukin osa on vuorollaan
validointijoukkona ja muut opetusjoukkona. Tulos on $k$ virheen
keskiarvo.

```{.python tiedosto="esimerkit/08-ristiinvalidointi.py" osa="ristiin"}
```

Esimerkissä on 100 havaintoa, 30 piirrettä ja harjanneregressio, jonka
regularisointikerroin valitaan viidellä taitoksella.

```{.tuloste tiedosto="esimerkit/08-ristiinvalidointi.odotettu"}
```

![Ristiinvalidointivirhe ja sen keskivirhe regularisointikertoimen
funktiona. Katkoviiva on virhe suuressa testijoukossa, jota
käytännössä ei olisi.](kuvat/ristiinvalidointi.png){width=66%}

Ristiinvalidointi valitsee arvon 10, joka on myös testijoukon mukaan
paras. Taulukosta kannattaa huomata kaksi muuta asiaa. Taitosten
välinen hajonta on suuri verrattuna naapuriarvojen eroihin: arvot
0,01–10 ovat käytännössä yhtä hyviä, ja niiden järjestys voisi vaihtua
toisella jaolla. Tästä syystä valitaan usein yksinkertaisin malli,
jonka virhe on yhden keskivirheen päässä parhaasta. Toiseksi
ristiinvalidointivirhe on hieman suurempi kuin testivirhe, koska
jokainen taitos opettaa mallin 80 havainnolla 100:n sijaan.

Taitosten määräksi valitaan tavallisesti 5 tai 10. Luokittelussa
taitokset tehdään niin, että luokkien osuudet säilyvät
(`StratifiedKFold`). Scikit-learnissa `cross_val_score` laskee
taitosten tulokset ja `GridSearchCV` käy hyperparametriruudukon läpi.

Parhaan hyperparametrin ristiinvalidointivirhe on valinnan vuoksi
hieman optimistinen. Lopullinen arvio tehdään siksi edelleen erillisellä
testijoukolla. Jos dataa on liian vähän testijoukon erottamiseen,
käytetään **sisäkkäistä ristiinvalidointia**: ulompi silmukka arvioi,
sisempi valitsee hyperparametrit.

## Datavuoto

**Datavuoto** tarkoittaa, että opetukseen pääsee tietoa, jota
ennustushetkellä ei ole. Tulos näyttää hyvältä ja romahtaa käytössä.
Seuraava koe näyttää ilmiön puhtaimmillaan. Aineistossa on 50 näytettä,
5000 piirrettä ja *satunnaisesti arvotut* luokat, joten mitään
opittavaa ei ole. Ensin valitaan 20 piirrettä, jotka korreloivat
luokan kanssa vahvimmin, ja sitten luokitin ristiinvalidoidaan.

```{.python tiedosto="esimerkit/08-vuoto.py" osa="cv"}
```

```{.tuloste tiedosto="esimerkit/08-vuoto.odotettu"}
```

Kun piirteet valitaan koko aineistosta ennen ristiinvalidointia, tulos
on 94\ % puhtaalla kohinalla. Viidestätuhannesta satunnaisesta
piirteestä löytyy aina muutama, joka sattuu korreloimaan luokan kanssa
näissä 50 näytteessä, ja valinta on jo nähnyt validointinäytteiden
luokat. Kun valinta tehdään jokaisen taitoksen opetusosassa erikseen,
tulos on rehellinen 48\ %.

Sääntö on: **kaikki, mikä sovitetaan dataan, sovitetaan vain
opetusosaan.** Se koskee piirteiden valintaa, vakioinnin keskiarvoa ja
hajontaa, puuttuvien arvojen täyttöä ja pääkomponentteja. Scikit-learnin
`Pipeline` (luku 13) toteuttaa säännön automaattisesti.

Muita tavallisia vuotoja:

- **Vastauksen sisältävä piirre.** Sarake on kirjattu vasta lopputuloksen
  jälkeen, esimerkiksi ”hoitojakson pituus”, kun ennustetaan
  diagnoosia. Epäilyttävän hyvä tulos on syy tutkia, mikä piirre sen
  tuottaa.
- **Aika.** Satunnainen jako antaa mallin oppia tulevaisuudesta.
  Aikasarjassa opetetaan menneellä ja testataan tulevalla
  (`TimeSeriesSplit`).
- **Ryhmät ja kaksoiskappaleet.** Saman potilaan, laitteen tai
  käyttäjän havainnot kuuluvat samalle puolelle jakoa (`GroupKFold`).
- **Testijoukon toistuva käyttö.** Jokainen testitulosten perusteella
  tehty muutos vuotaa testijoukkoa malliin.

## Tuloksen epävarmuus

Testijoukon osuvuus on otoksesta laskettu arvio, ja sillä on
keskivirhe. Osuuden keskivirhe on $\sqrt{p(1-p)/n}$ (taito
*Todennäköisyys ja tilastot*), joten 150 testinäytteellä ja osuvuudella
0,96 luottamusvälin puolikas on yli kolme prosenttiyksikköä. Esimerkissä
verrataan kahta luokitinta scikit-learnin rintasyöpäaineistolla (569
näytettä, 30 piirrettä).

```{.python tiedosto="esimerkit/08-epavarmuus.py" osa="bootstrap"}
```

```{.tuloste tiedosto="esimerkit/08-epavarmuus.odotettu"}
```

Logistinen regressio saa 0,960 ja viiden naapurin luokitin 0,953. Ero
on yksi testinäyte 150:stä. Mallien välisen eron luottamusväli saadaan
**bootstrap-menetelmällä**: testijoukosta arvotaan takaisinpanolla uusia
samankokoisia otoksia ja ero lasketaan jokaisesta. Väli −0,027…+0,040
sisältää nollan, joten tämä testijoukko ei erota malleja toisistaan.

Viimeinen rivi näyttää saman toista kautta. Kun jako opetus- ja
testijoukkoon tehdään 30 eri siemenellä, logistinen regressio voittaa
22 kertaa, ja ero vaihtelee välillä −0,020…+0,033. Yksittäisestä
jaosta poimittu ero voi olla kumman tahansa merkkinen. Jos menetelmässä
on itsessään satunnaisuutta (alustus, otanta), myös se on toistettava
usealla siemenellä.

## Jakauman muutos

Kaikki edellä oleva arvioi virhettä datalla, joka tulee samasta
jakaumasta kuin opetusdata. Käytössä jakauma muuttuu: vuodenaika
vaihtuu, anturi vaihdetaan, käyttäjäkunta laajenee. Esimerkissä
lämpöpumpun sähköteho mallinnetaan suoralla ulkolämpötilan funktiona
syksyn mittauksista.

```{.python tiedosto="esimerkit/08-siirtyma.py" osa="koe"}
```

```{.tuloste tiedosto="esimerkit/08-siirtyma.odotettu"}
```

Syksyn uusilla mittauksilla virhe on kohinan tasolla. Pakkasjaksolla se
on kaksikymmenkertainen, koska todellinen riippuvuus on käyrä ja suora
oli hyvä likiarvo vain sillä välillä, jolta dataa oli. Malli ei
varoita: se antaa ennusteen pakkasellekin yhtä varmasti.

Muutoksia on kolmea lajia:

- **Syötteiden jakauma muuttuu**, mutta riippuvuus pysyy (esimerkki
  yllä). Malli joutuu ekstrapoloimaan.
- **Luokkien osuudet muuttuvat.** Erottelukyky säilyy, mutta
  kalibrointi ja paras kynnys siirtyvät (luku 7).
- **Riippuvuus itse muuttuu** (käsiteajautuma): sama syöte tarkoittaa
  eri asiaa, esimerkiksi kun huijarit vaihtavat toimintatapaa. Vain
  uusi opetusdata auttaa.

Ensimmäisen lajin voi havaita ilman oikeita vastauksia vertaamalla
piirteiden jakaumia opetusdataan. Esimerkissä käytetään kahden otoksen
Kolmogorov–Smirnov-testiä, joka hälyttää molemmista talvijaksoista.
Taidossa *Konenäkö (OpenCV)* sama ilmiö näkyy valaistuksen ja kameran
vaihtuessa.

## Käytännössä

- **Käytä ristiinvalidointia, kun dataa on alle kymmeniätuhansia
  havaintoja.** Suurella aineistolla yksi validointijoukko riittää.
- **Sijoita koko esikäsittely putkeen** ja ristiinvalidoi putki, ei
  pelkkää mallia.
- **Epäile liian hyvää tulosta.** Tarkista piirteiden tärkeydet,
  kaksoiskappaleet ja se, onko jokainen piirre saatavilla
  ennustushetkellä.
- **Raportoi tulos epävarmuuden kanssa**: luottamusväli tai taitosten
  hajonta, ja testijoukon koko.
- **Älä julista voittajaa erosta, joka on kohinan sisällä.** Vertaa
  malleja samoilla jaoilla ja katso erojen jakaumaa.
- **Seuraa käytössä syötteiden jakaumaa ja ennusteiden jakaumaa**, ja
  mittaa virhe aina, kun oikeita vastauksia saadaan. Sovi etukäteen,
  milloin malli opetetaan uudelleen.

## Itsearviointi

- Osaat toteuttaa $k$-kertaisen ristiinvalidoinnin ja valita sillä
  hyperparametrin.
- Osaat selittää, miksi esikäsittely ja piirteiden valinta on tehtävä
  taitosten sisällä, ja tunnistaa yleisimmät datavuodot.
- Osaat laskea testituloksen luottamusvälin ja arvioida
  bootstrap-menetelmällä, onko kahden mallin ero todellinen.
- Osaat nimetä kolme jakauman muutoksen lajia ja kertoa, mitkä niistä
  voi havaita ilman oikeita vastauksia.
