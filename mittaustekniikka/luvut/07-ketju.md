# Vahvistus, suodatus ja AD-muunnos

Sillan lähtö on millivoltteja, ja se on kahden johtimen välinen ero,
jonka alla on voltteja yhteistä jännitettä. AD-muunnin haluaa
signaalin, joka täyttää sen tuloalueen ja jossa ei ole näytetaajuuden
puolikasta suurempia taajuuksia. Väliin tarvitaan vahvistin ja suodin.
Niiden piiritekniikka kuuluu taitoon *Analogiaelektroniikka*. Tässä
luvussa ketjua katsotaan mittaajan silmin: mitä virheitä kukin lohko
tuo, mitä AD-muuntimen bittimäärä lupaa ja mitä ei, ja miten koko
ketjun virheet kootaan yhteen budjettiin.

## Eromuotoinen signaali ja yhteismuotoinen häiriö

Sillan kahden lähtöjohtimen jännitteet ovat 5 V:n herätteellä noin
2,5 V kumpikin, ja niiden ero on mitattava signaali. Jännitteet jaetaan
kahteen osaan:

- *eromuotoinen* jännite $U_d = U_+ - U_-$ on signaali
- *yhteismuotoinen* jännite $U_{cm} = (U_+ + U_-)/2$ on kaikki se,
  mikä on johtimissa samaa: sillan keskipistejännite ja suurin osa
  kaapeliin kytkeytyvistä häiriöistä.

Vahvistimen tehtävä on vahvistaa eroa ja jättää yhteinen osa
huomiotta. Kykyä mitataan *yhteismuotoisen vaimennuksen suhteella*
(CMRR), joka on erovahvistuksen ja yhteismuotoisen vahvistuksen suhde
desibeleinä. Yksinkertaisin kytkentä on yhden operaatiovahvistimen
erovahvistin, jossa on neljä vastusta. Netlistissä siitä on kolme
kopiota, ja operaatiovahvistin on ihanteellinen, jotta vain vastusten
vaikutus näkyy:

```{.spice tiedosto="esimerkit/07-yhteismuoto.cir"}
```

Piiri ajetaan kahdesti: ensin tulossa on 10 mV:n eromuotoinen signaali,
sitten 1 V:n yhteismuotoinen jännite ilman signaalia.

```{.python tiedosto="esimerkit/07-yhteismuoto.py" osa="cmrr"}
```

```{.tuloste tiedosto="esimerkit/07-yhteismuoto.odotettu"}
```

Täysin sovitetuilla vastuksilla yhteismuotoinen jännite ei näy lähdössä
lainkaan. Yksi prosentin verran poikkeava vastus pudottaa vaimennuksen
61 desibeliin: voltin yhteismuotoinen hurina näkyy lähdössä kuin
0,9 mV:n signaali, kun sillan koko mittausalue on 10 mV. Kolmas rivi on
vielä opettavaisempi. Vastukset ovat täydelliset, mutta signaalilähteen
toisessa johtimessa on 100 Ω enemmän resistanssia kuin toisessa. Se
riittää samaan heikennykseen, koska lähteen resistanssi on sarjassa
vahvistimen 10 kΩ:n tulovastuksen kanssa ja rikkoo sovituksen.

Tämän vuoksi anturisignaalit vahvistetaan *instrumentointivahvistimella*.
Sen molemmat tulot ovat suuri-impedanssisia, joten lähteen resistanssi
ei vaikuta, sen sisäiset vastukset on viritetty tehtaalla ja vahvistus
asetetaan yhdellä vastuksella. Rakenne ja mitoitus käsitellään taidossa
*Analogiaelektroniikka*. Mittaajan kannalta datalehdestä luetaan:

- CMRR ja sen taajuusriippuvuus. Arvo ilmoitetaan tasajännitteelle, ja
  se heikkenee taajuuden kasvaessa; 50 Hz:n arvo on se, jolla on väliä.
- Tulon nollavirhe (offset) ja sen lämpöryömintä. Vahvistuksella 100
  kymmenen mikrovoltin nollavirhe on lähdössä millivoltti.
- Vahvistusvirhe ja sen lämpötilakerroin.
- Yhteismuotoinen tuloalue: molempien tulojen pitää pysyä
  käyttöjännitteiden sisällä marginaalin verran.
- Tulon esivirta. Se tarvitsee tasavirtatien maahan, joten kelluva anturi
  kuten termopari pitää sitoa vahvistimen maahan vastuksella.

Vahvistus valitaan niin, että anturin suurin signaali nollavirheineen
täyttää suurimman osan AD-muuntimen alueesta mutta ei ylitä sitä.

## Suodatus ennen näytteenottoa

Näytteenotto taajuudella $f_s$ ei erota toisistaan taajuuksia, jotka
ovat näytetaajuuden monikerran eri puolilla: kaikki puolta
näytetaajuutta suurempi laskostuu mittauskaistalle. Ilmiö ja sen teoria
käsitellään taidoissa *Signaalit ja järjestelmät* ja *Digitaalinen
signaalinkäsittely*. Mittauksessa asetelma on erityinen: mitattava suure
on usein hidas, mutta häiriöt eivät ole. Lämpötilaa voi näytteistää
kerran sekunnissa, ja silti jokaisessa näytteessä on mukana 50 Hz:n
hurina ja hakkuriteholähteen kymmenien kilohertsien rippeli sellaisina
kuin ne näytteenottohetkellä sattuvat olemaan.

Siksi AD-muuntimen edessä on *antialiasointisuodin*, joka päästää
mittauskaistan ja vaimentaa sen yläpuolisen. Hitaassa mittauksessa
riittää usein yksi RC-lenkki, kun rajataajuus voidaan asettaa kauas
näytetaajuuden puolikkaan alapuolelle. Kaksi asiaa rajoittaa valintaa:

- Suotimen aikavakio hidastaa mittausta. Kanavanvaihdon tai askeleen
  jälkeen pitää odottaa useita aikavakioita ennen kuin lukema on
  asettunut; luku 10 laskee tämän.
- Suotimen vastus on sarjassa AD-muuntimen tulon kanssa. SAR-muuntimen
  näytteenottokondensaattori ottaa tulosta virtapiikin, ja liian suuri
  vastus jättää latauksen kesken.

Delta-sigma-muuntimissa on sisäinen digitaalinen suodin, ja niiden
eteen riittää yksinkertainen RC-suodin. Suotimen vaikutus hurinaan
lasketaan luvussa 10.

## AD-muunnin: erottelukyky ei ole tarkkuutta

AD-muuntimen bittimäärä $N$ kertoo askelten määrän. Askeleen koko on

$$
\text{LSB} = \frac{U_\text{ref}}{2^N} ,
$$

eli 12-bittisellä muuntimella ja 3,3 V:n referenssillä 0,8 mV. Tämä on
erottelukyky, luvun 2 merkityksessä. Se, kuinka oikeassa koodi on,
riippuu muista asioista:

| Virhe | Vaikutus | Poistuuko kalibroimalla |
|----------------------------|----------------------------|------------------------------|
| nollavirhe | sama siirtymä kaikissa koodeissa | kyllä, yhdellä pisteellä |
| vahvistusvirhe | virhe kasvaa lukeman mukana | kyllä, kahdella pisteellä |
| referenssin toleranssi | kuten vahvistusvirhe | kyllä, tai suhdemittauksella |
| referenssin ja nollan lämpöryömintä | muuttuu kalibroinnin jälkeen | ei |
| integraalinen epälineaarisuus (INL) | käyrän mutkat | vain monipistekalibroinnilla |
| kohina | lukemien hajonta | ei, mutta pienenee keskiarvoistamalla |

Muuntimien rakenteet ja epälineaarisuuden määritelmät ovat taidossa
*Analogiaelektroniikka*. Mittausketjun kannalta olennaista on, että
mikrokontrollerin 12-bittisen muuntimen kokonaisvirhe on tyypillisesti
useita askelia ja sen sisäisen referenssin toleranssi prosentin luokkaa.
Kaksitoista bittiä lupaa erottelun 1/4096, ei tarkkuutta 0,02 %.

Sama koskee toiseen suuntaan suuria bittimääriä. Punnituksessa
käytetyn 24-bittisen delta-sigma-muuntimen alimmat bitit ovat kohinaa.
Datalehti ilmoittaa *teholliset bitit* (ENOB, effective number of bits)
tai kohinattoman erottelukyvyn kullakin näytenopeudella, ja ne ovat
tyypillisesti 16–21 bittiä. Teholliset bitit lasketaan mitatusta
signaali-kohina-särösuhteesta (SINAD):

$$
\text{ENOB} = \frac{\text{SINAD} - 1{,}76\ \text{dB}}{6{,}02\ \text{dB}} .
$$

## Ylinäytteistys ja keskiarvoistus

Jos muunnin on nopeampi kuin mittaus vaatii, ylimääräiset näytteet voi
keskiarvoistaa. Usein toistettu sääntö sanoo, että nelinkertainen
näytemäärä antaa yhden bitin lisää. Sääntö pätee vain tietyin ehdoin,
ja ne selviävät kokeilemalla. Malli on ihanteellinen 12-bittinen
muunnin, jonka tuloon lisätään kohinaa ja vakioharha:

```{.python tiedosto="esimerkit/07-ylinaytteistys.py" osa="muunnin"}
```

Tasajännitettä mitataan 2000 eri tasolla, ja jokaisella tasolla
lasketaan $N$ näytteen keskiarvo. Tulos on keskiarvon tehollinen virhe
askelina:

```{.python tiedosto="esimerkit/07-ylinaytteistys.py" osa="keskiarvo"}
```

Tehollisten bittien laskenta käyttää siniaaltoa ja FFT:tä:

```{.python tiedosto="esimerkit/07-ylinaytteistys.py" osa="enob"}
```

```{.tuloste tiedosto="esimerkit/07-ylinaytteistys.odotettu"}
```

![Keskiarvon tehollinen virhe näytemäärän funktiona. Ilman kohinaa
keskiarvoistus ei auta; kohinan kanssa virhe pienenee kuten
$1/\sqrt{N}$, kunnes vastaan tulee vakioharha.](kuvat/ylinaytteistys.png){width=80%}

Taulukon neljä riviä ovat neljä eri tilannetta:

- **Ei kohinaa.** Jokainen näyte on sama koodi, ja keskiarvo on sama
  kuin yksi näyte. Virhe on kvantisointivirheen keskihajonta
  $1/\sqrt{12} = 0{,}29$ askelta riippumatta näytemäärästä. Tämä on
  luvun 2 mittari D.
- **Kohinaa puoli askelta.** Kohina heiluttaa tuloa koodien rajojen
  yli, ja koodien suhteellinen osuus kertoo, missä kohtaa askelten
  välissä tulo on. Virhe pienenee suhteessa $1/\sqrt{N}$: 16 näytettä
  antaa kaksi bittiä lisää ja 256 näytettä neljä.
- **Kohinaa kaksi askelta.** Yksi näyte on huonompi, mutta
  keskiarvoistus toimii samalla tavalla.
- **Kohinaa ja harha.** Virhe pienenee, kunnes se pysähtyy harhan
  suuruuteen, 1,5 askeleeseen. Keskiarvoistus ei poista nollavirhettä,
  vahvistusvirhettä eikä epälineaarisuutta.

Kohina on siis keskiarvoistukselle välttämätön: sitä pitää olla
vähintään noin puoli askelta, ja sen pitää olla näytteestä toiseen
riippumatonta. Jos sitä ei ole luonnostaan, sitä voidaan lisätä
tarkoituksella; lisättyä kohinaa kutsutaan *ditheriksi*. Tehollisten
bittien rivit sanovat saman: yhden askeleen kohina pudottaa muuntimen
10 bitin tasolle, ja 16 näytteen keskiarvo palauttaa kaksi bittiä.

Keskiarvoistus parantaa erottelukykyä ja pienentää kohinaa. Se ei
paranna oikeellisuutta. Ylinäytteistetty 12-bittinen muunnin voi erottaa
16 bitin muutoksia, mutta sen absoluuttinen virhe on edelleen 12-bittisen
muuntimen virhe.

## Koko ketjun virhebudjetti

Kun lohkot tunnetaan, niiden virheet kootaan samaan budjettiin kuin
luvussa 3. Esimerkkinä on vaaka: 10 kg:n punnitusanturi, vahvistin ja
AD-muunnin suhdemittauksena, ja punnittava massa on 5 kg. Mallissa
suhteelliset virheet skaalaavat lukemaa, ja nollan ja lineaarisuuden
virheet ovat osuuksia koko alueesta, kuten datalehdet ne ilmoittavat:

```{.python tiedosto="esimerkit/07-ketju.py" osa="malli"}
```

```{.python tiedosto="esimerkit/07-ketju.py" osa="suureet"}
```

Budjetti lasketaan kahdesti: datalehtien toleransseilla ja tilanteessa,
jossa vaaka on kalibroitu tunnetulla 5 kg:n punnuksella.

```{.python tiedosto="esimerkit/07-ketju.py" osa="budjetit"}
```

```{.tuloste tiedosto="esimerkit/07-ketju.odotettu"}
```

Kalibroimattoman ketjun epävarmuus on 33 g, ja sitä hallitsevat
vahvistuksen ja anturin herkkyyden toleranssit. Ne ovat pysyviä
virheitä, ja kalibrointi korvaa ne punnuksen mitättömällä
epävarmuudella. Kalibroidun vaa'an epävarmuus on
5 g, ja se koostuu virheistä, joihin kalibrointi ei pure:
epälineaarisuudesta, hystereesistä ja lämpötilan aiheuttamasta
ryöminnästä.

Ennen kalibrointia kalliimpi vahvistin auttaisi; kalibroinnin jälkeen
sillä ei ole merkitystä, ja parannus pitää hakea anturin laadusta tai
lämpötilan kompensoinnista. Kohinan osuus on kummassakin tapauksessa
olematon, joten 24-bittisen muuntimen vaihtaminen 32-bittiseen ei
muuttaisi tulosta lainkaan.

## Käytännössä

- Vahvista anturisignaali mahdollisimman lähellä anturia ja kuljeta
  eteenpäin suuri signaali. Häiriöt, jotka kytkeytyvät vahvistimen
  jälkeen, ovat suhteessa pienempiä.
- Lue AD-muuntimesta bittimäärän lisäksi kokonaisvirhe, referenssin
  toleranssi ja ryömintä sekä teholliset bitit käytetyllä
  näytenopeudella.
- Ennen kuin keskiarvoistat, katso raakadataa. Jos lukema ei heilu
  ainakaan yhtä askelta, keskiarvo ei paranna mitään.
- Laadi koko ketjun budjetti ennen komponenttien valintaa ja erota
  siinä virheet, jotka kalibrointi poistaa, niistä jotka jäävät.

## Itsearviointi

- Osaat laskea, kuinka suurena yhteismuotoinen häiriö näkyy annetulla
  CMRR:llä.
- Osaat selittää, miksi vastusten epäsymmetria heikentää vaimennusta.
- Osaat erottaa muuntimen erottelukyvyn, teholliset bitit ja
  kokonaisvirheen.
- Osaat kertoa, millä ehdoilla keskiarvoistus parantaa tulosta ja mitä
  se ei korjaa.
- Osaat laatia mittausketjulle virhebudjetin ja päätellä siitä, mitä
  kalibrointi parantaa.
