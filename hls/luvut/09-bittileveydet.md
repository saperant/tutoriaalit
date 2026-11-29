# Bittileveydet

Tähän asti jokainen arvo on ollut 32-bittinen `int`. Ohjelmistossa se on
luonteva valinta, koska prosessorin rekisterit ovat joka tapauksessa
32- tai 64-bittisiä. Laitteistossa jokainen bitti on johtoja, logiikkaa
ja kiikkuja: 32-bittinen kertoja on moninkertainen 12-bittiseen
verrattuna, ja muistibitin on ehdittävä summaimen läpi yhden kellojakson
aikana. Siksi HLS-kielissä on kokonaislukutyypit, joiden leveys valitaan
bitin tarkkuudella, ja leveyksien valinta on suunnittelijan tärkeimpiä
päätöksiä.

Luvussa on neljä asiaa: tyypit ja niiden laskusäännöt, leveyden
vaikutus ajoitukseen ja resursseihin, se, mitä työkalu voi päätellä
itse, sekä liian kapean tyypin löytäminen testeillä.

## Tyypit

minihls:n kielessä on kaksi tyyppiä, joiden leveys *N* on
käännösaikainen vakio 1–64. Ne vastaavat oikeiden työkalujen tyyppejä:

| minihls | Vitis HLS | Catapult, Intel HLS | SystemC |
|--------------|--------------|----------------------|--------------|
| `luku<N>` | `ap_int<N>` | `ac_int<N, true>` | `sc_int<N>` |
| `uluku<N>` | `ap_uint<N>` | `ac_int<N, false>` | `sc_uint<N>` |
| – | `ap_fixed<W, I>` | `ac_fixed<W, I, S>` | `sc_fixed<W, I>` |

`luku<N>` on etumerkillinen kahden komplementin luku, jonka arvoalue on
−2^N−1^ … 2^N−1^ − 1, ja `uluku<N>` etumerkitön luku 0 … 2^N^ − 1.
`int` on edelleen käytössä ja tarkoittaa 32-bittistä C:n kokonaislukua.

Tyypit ovat kahdessa paikassa, kuten oikeissakin työkaluissa. C-simulaatiota
varten ne ovat tavallinen C++-kirjasto (`esimerkit/yhteinen/luku.hpp`;
Vitis HLS:ssä `ap_int.h`), jonka ydin sisällyttää. Synteesityökalu ei
lue kirjastoa vaan tuntee tyypit itse. Molempien on noudatettava samoja
sääntöjä bitilleen, koska muuten C-malli ja RTL laskisivat eri tuloksen.

## Lausekkeen tyyppi

Perussääntö on, että laskutoimituksen tulos on niin leveä, ettei se voi
vuotaa yli. Arvo katkeaa vasta, kun se sijoitetaan kapeampaan tyyppiin.
Seuraavan ytimen jokainen rivi on yksi sääntö:

```{.cpp tiedosto="esimerkit/09-tyypit/tyypit.cpp" osa="ydin"}
```

Valitsin `--leveydet` tulostaa jokaisen lausekkeen tyypin ja arvoalueen:

```{.tuloste tiedosto="esimerkit/09-tyypit/odotettu" osa="ajo1" alkaen="== leveydet" asti="t28"}
```

| Operaatio | Tuloksen tyyppi | Perustelu |
|----------------------|------------------------------|------------------------------|
| `a + b`, `a - b` | leveämpi operandi + 1 bitti | muistibitti; etumerkittömien erotus voi olla negatiivinen |
| `a * b` | leveyksien summa | 8 × 8 bittiä antaa 16 bittiä |
| `-a` | 1 bitti lisää | pienimmän luvun vastaluku ei mahdu |
| bittioperaatiot JA, TAI, XOR | leveämpi operandi | bitit eivät siirry |
| `<<`, `>>` | vasemman operandin tyyppi | ulos siirtyvät bitit katoavat |
| vertailut | `bool` | yksi bitti |
| etumerkillinen ja etumerkitön | etumerkillinen, etumerkitön saa bitin lisää | `uluku<8>` mahtuu tyyppiin `luku<9>` |

minihls laskee tuloksen tyypin operandien arvoalueista, jolloin sama
sääntö kattaa kaikki etumerkkien yhdistelmät (`pienin_tyyppi` on kapein
tyyppi, johon väli mahtuu):

```{.python tiedosto="esimerkit/minihls/tyypit.py" osa="saannot"}
```

C++-otsake tekee saman käännösaikana (`constexpr`), ja testipenkin
`static_assert`-rivit tarkistavat, että tyypit ovat samat. Kolme
sääntöä yllättää useimmin:

- **Kokonaislukuvakio on `int`.** Lausekkeen `a + 1` tyyppi on
  `luku<33>`, koska vakio 1 on 32-bittinen. Ylimääräinen leveys katoaa
  sijoituksessa, ja arvoalueanalyysi poistaa sen laitteistosta (ks.
  alla), mutta välitulos kannattaa muuntaa, jos sitä käytetään
  uudelleen: `luku<9>(a + 1)`.
- **Siirto ei levennä.** `u << 4` on edelleen 8-bittinen, ja neljä
  ylintä bittiä katoavat. Jos bitit tarvitaan, operandi laajennetaan
  ensin: `uluku<12>(u) << 4`.
- **Ehtolausekkeen haaroilla on oltava sama tyyppi.** Kääntäjä ei
  valitse yhteistä tyyppiä, vaan haarat muunnetaan itse.

Samat kolme pätevät tyypeille `ap_int` ja `ac_int`. Leveysrajan
ylittävä lauseke ja eri tyyppiset haarat ovat käännösvirheitä:

```{.tuloste tiedosto="esimerkit/09-rajat/odotettu"}
```

### Katkaisu ja laajennus

Sijoitus, muunnos `luku<N>(x)` ja paluuarvo sovittavat arvon kohteen
leveyteen. Kapeampaan tyyppiin jäävät alimmat bitit (*katkaisu*).
Leveämpään tyyppiin arvo laajennetaan lähteen tyypin mukaan:
etumerkillisen luvun ylin bitti toistetaan (*etumerkin laajennus*),
etumerkittömän eteen tulee nollia. Testi ajaa ytimen kolmella
syötteellä; tulokset ovat samassa järjestyksessä kuin ytimen rivit:

```{.tuloste tiedosto="esimerkit/09-tyypit/odotettu" osa="ajo1" alkaen="a=100 b=100" asti="a=127 b=1"}
```

Ensimmäisellä rivillä 100 + 100 = 200 mahtuu yhdeksään bittiin, mutta
kahdeksaan bittiin katkaistuna se on −56. Toisella rivillä −128
etumerkittömänä on 128 ja `-a` on 128, joka vaatii yhdeksännen bitin.
Laitteistossa katkaisu ja laajennus eivät maksa mitään, koska ne ovat
pelkkää johdotusta: katkaisussa ylimmät johdot jäävät kytkemättä, ja
laajennuksessa ylin bitti tai nolla kytketään useaan johtoon. minihls
kirjoittaa molemmat Verilogiin näkyviin (esimerkki on luvun lopussa).

### C:n kokonaislukukorotus

C:n omat kapeat tyypit (`uint8_t`, `int16_t`) eivät käy bittitarkkaan
mallintamiseen, koska C korottaa `int`-tyyppiä kapeammat operandit
`int`-tyyppiin ennen jokaista laskutoimitusta (*integer promotion*):

```{.cpp tiedosto="esimerkit/09-tyypit/testi.cpp" osa="korotus"}
```

```{.tuloste tiedosto="esimerkit/09-tyypit/odotettu" osa="ajo1" alkaen="uint8_t 200 + 100" asti="uint16_t 60000"}
```

Kahdeksanbittinen summain antaisi tulokseksi 44, mutta C laskee 300 ja
katkaisee vasta sijoituksessa. Bittikäänteinen `~u` on negatiivinen
`int` eikä kahdeksanbittinen 55. Kahden `uint16_t`-luvun tulo lasketaan
etumerkillisenä `int`-lukuna ja voi vuotaa yli, mikä on
määrittelemätöntä käytöstä. Siirto käyttäytyy päinvastoin kuin
HLS-tyypeillä: C säilyttää ulos siirtyvät bitit `int`-luvussa, `uluku<8>`
ja `ap_uint<8>` pudottavat ne. Kun valmista C-koodia siirretään
HLS-tyypeille, jokainen siirto ja bittikäänne on siksi käytävä läpi.

## Leveys on laitteistoa

Pistetulon näytteet tulevat 12-bittiseltä AD-muuntimelta ja kertoimet
ovat 10-bittisiä. `int`-ydin ei tiedä tätä, joten sen jokainen johto on
32-bittinen:

```{.cpp tiedosto="esimerkit/09-leveydet/mac_int.cpp" osa="ydin"}
```

```{.tuloste tiedosto="esimerkit/09-leveydet/odotettu" osa="ajo1" alkaen="pisin ketju" asti="iCE40"}
```

Valitsin `--arvio` tulostaa kolme ensimmäistä riviä: pisimmän
kombinatorisen ketjun, kertojien koon ja datapolun summainten ja
rekisterien bitit. Loput rivit ovat Yosysin synteesistä samalle
RTL:lle: ensin karkea taso kuten luvussa 4, sitten kohdistus iCE40-FPGA:n
soluihin (hakutaulut `SB_LUT4`, muistibittiketjun solut `SB_CARRY` ja
kiikut). Kertojan *osatulot* ovat sen yhden bitin tuloja: *a* × *b*
-kertoja laskee *a* · *b* osatuloa ja summaa ne, joten osatulojen määrä
on hyvä pinta-alan mitta. `int`-kertojan 1 024 osatulosta tarvitaan 528,
koska tuloksesta käytetään vain 32 alinta bittiä.

Mitoitettu ydin kertoo tyypeillä sen, minkä suunnittelija tietää.
12-bittisen ja 10-bittisen luvun tulo on 22-bittinen, ja kahdeksan tulon
summa tarvitsee log~2~ 8 = 3 bittiä lisää, eli 25 bittiä. Makro `W` on
näytteen leveys, ja sen voi antaa myös komentorivillä (`-DW=16`):

```{.cpp tiedosto="esimerkit/09-leveydet/mac.cpp" osa="ydin"}
```

```{.tuloste tiedosto="esimerkit/09-leveydet/odotettu" osa="ajo2" alkaen="== leveydet" asti="t7 = luku"}
```

```{.tuloste tiedosto="esimerkit/09-leveydet/odotettu" osa="ajo2" alkaen="pisin ketju" asti="iCE40"}
```

Algoritmi, aikataulu ja latenssi ovat samat, mutta laitteisto ei:

| | `int` | mitoitettu (W = 12) |
|------------------------------|--------------|----------------------|
| pisin ketju (minihls:n malli) | 9,50 ns | 6,05 ns |
| kertoja, osatuloja | 32 × 32, 528 | 12 × 10, 120 |
| rekisteribitit (arvio ja Yosys) | 71 | 57 |
| hakutaulut (Yosys, iCE40) | 1 426 | 387 |
| summan leveys | 32 bittiä | 25 bittiä |

minihls:n rekisteriarvio on sama kuin Yosysin karkean tason kiikkujen
määrä, koska molemmat laskevat samat rekisterit. iCE40-kohdistuksessa
kiikkuja on kaksi enemmän: Yosys koodaa viisitilaisen tilakoneen
uudelleen niin, että jokaisella tilalla on oma kiikkunsa. Summaimen
arvio on 26 bittiä ja Yosysin tulos 25, koska ylin bitti katkeaa heti
sijoituksessa muuttujaan `s` eikä sitä tarvitse laskea.

### Viive riippuu leveydestä

Luvun 3 viivetaulukko pätee 32-bittisille operaatioille. Muilla
leveyksillä minihls skaalaa viiveen:

```{.python tiedosto="esimerkit/minihls/ajoitus.py" osa="leveysviive"}
```

Malli on karkea mutta oikean suuntainen. Summaimen muistibitti kulkee
FPGA:ssa nopeaa muistibittiketjua pitkin bitti kerrallaan, joten viive
kasvaa lineaarisesti. Oikeat työkalut lukevat viiveen kohdepiirille
karakterisoidusta kirjastosta jokaiselle leveydelle erikseen, ja
kertojan viive kasvaa portaittain: FPGA:n DSP-lohkoon mahtuva kertolasku
(piiriperheestä riippuen esimerkiksi 18 × 18 tai 27 × 18 bittiä) on
nopea, ja sitä leveämpi kootaan useasta lohkosta. Viivettä ei voi mitata
Yosysilla: se vaatii sijoittelun, reitityksen ja ajoitusanalyysin
(taito *FPGA-toteutus*).

Kun viive lyhenee, samaan jaksoon mahtuu enemmän, ja aikataulu voi
muuttua. Kahdeksan nanosekunnin kellojaksolla `int`-ytimen kertolasku ja
summa eivät enää mahdu samaan jaksoon, mutta mitoitetun ytimen mahtuvat:

```{.tuloste tiedosto="esimerkit/09-leveydet/odotettu" osa="ajo3" alkaen="$ minihls" asti="käynnistys"}
```

```{.tuloste tiedosto="esimerkit/09-leveydet/odotettu" osa="ajo4" alkaen="$ minihls" asti="käynnistys"}
```

`int`-ydin vie kierrosta kohti kolme jaksoa ja tarvitsee tulolle
vaiherekisterin (rekisteribittejä 104), mitoitettu ydin kaksi jaksoa.
Sama algoritmi valmistuu 19 jaksossa 27:n sijaan ilman yhtään pragmaa.

Esimerkki ajaa mitoitetun ytimen viidellä näyteleveydellä. Kuvan luvut
ovat esimerkin testatusta tulosteesta:

![Pistetulo näyteleveyksillä 8–32 bittiä ja `int`-ytimenä. Vasemmalla
iCE40:n hakutaulujen määrä Yosysin synteesistä: se kasvaa lineaarisesti,
koska kertojan toinen operandi pysyy 10-bittisenä. Keskellä minihls:n
arvio (kertojan osatulot) Yosysin tulosta vastaan: pisteet osuvat
samalle suoralle, myös `int`-ydin, josta lasketaan vain 32 alinta
bittiä. Oikealla minihls:n viivemallin pisin ketju: 32-bittinen näyte ei
enää mahdu kahdeksan nanosekunnin
jaksoon.](kuvat/leveydet.png){width=100%}

Mitoitettu ydin, jonka näyte on 32-bittinen, on pienempi kuin
`int`-ydin, vaikka sen summa on 45-bittinen eikä voi vuotaa: 10-bittinen
kerroin ratkaisee kertojan koon.

## Mitä työkalu päättelee itse

Kielen tyyppi kertoo, missä arvo katkeaa. Se ei kerro, mitä arvoja
johdossa todella on. Kirkkausydin luvusta 2 kuvan pikseleille ja
kahdeksanbittisillä tyypeillä:

```{.cpp tiedosto="esimerkit/09-alueet/luma.cpp" osa="ydin"}
```

Vakiot ovat `int`-lukuja, joten tyyppisääntöjen mukaan `77 * r[i]` on
40-bittinen ja summa 42-bittinen. Todellisuudessa `77 * r[i]` on
enintään 77 · 255 = 19 635, joka mahtuu 15 bittiin. *Arvoalueanalyysi*
(*value range analysis*) laskee jokaiselle arvolle pienimmän ja
suurimman mahdollisen arvon operandien alueista:

```{.python tiedosto="esimerkit/minihls/leveydet.py" osa="vali"}
```

Lähtötiedot ovat vakiot, silmukkalaskurin rajat sekä porttien,
muistien ja muuttujien ilmoitetut tyypit. Jos tarkka tulos ei mahdu
lausekkeen tyyppiin, arvo voi pyörähtää ympäri, ja alueeksi jää koko
tyyppi. Valitsin `--kavenna` asettaa jokaisen johdon leveydeksi
kapeimman tyypin, johon alue mahtuu:

```{.python tiedosto="esimerkit/minihls/leveydet.py" osa="kavenna"}
```

```{.tuloste tiedosto="esimerkit/09-alueet/odotettu" osa="ajo2" alkaen="== leveydet" asti="t10 = uluku"}
```

```{.tuloste tiedosto="esimerkit/09-alueet/odotettu" osa="ajo2" alkaen="latenssi 33" asti="iCE40"}
```

Silmukkalaskuri käy arvot 0–15 ja tarvitsee neljä bittiä: laskuri, joka
käy *N* arvoa, tarvitsee $\lceil \log_2 N \rceil$ bittiä. Summa on enintään
255 · (77 + 150 + 29) = 65 280 ja mahtuu 16 bittiin, ja siirron jälkeen
arvo on enintään 255. Analyysi siis osoittaa samalla, ettei tulosta
tarvitse rajata: kertoimien summa on 256. Tuotetussa Verilogissa siirto
on enää bittien poiminta (`t8[15:8]`).

Ilman kavennusta sama ydin tuottaa tämän:

```{.tuloste tiedosto="esimerkit/09-alueet/odotettu" osa="ajo1" alkaen="latenssi 49" asti="iCE40"}
```

Yosysin kertojat ja hakutaulut ovat lähes samat molemmissa ajoissa,
koska logiikkasynteesi poistaa itse bitit, jotka ovat aina nollia.
Aikataulua se ei voi korjata: ilman kavennusta minihls ajoitti 40- ja
42-bittisiä operaatioita, pikseli vei kolme jaksoa kahden sijaan
(latenssi 49 jaksoa, kavennettuna 33), ja piiriin jäi 41 kiikkua 11:n
sijaan. Leveydet on siis tunnettava ennen ajoitusta, ja
siksi HLS-työkalu tekee analyysin itse eikä jätä sitä logiikkasynteesille.

Kaikkea työkalu ei voi päätellä:

- **Silmukan yli kertyvä arvo.** Pistetulon summa `s` luetaan
  rekisteristä, johon edellinen kierros kirjoitti. minihls ei seuraa
  rekisterin sisältöä kierrokselta toiselle, joten `s` pysyy ilmoitetun
  tyyppinsä levyisenä. Pahimman tapauksen voisi laskea, kun
  kierrosmäärä on vakio, mutta sekin olisi pahin mahdollinen arvo eikä
  datan todellinen alue.
- **Datan todellinen alue.** Jos 16-bittiseen porttiin tulee vain
  10-bittisiä näytteitä tai kertoimet ovat aina positiivisia, sen tietää
  vain suunnittelija. Työkalulle portin tyyppi on ainoa tieto.
- **Muistin sisältö.** Taulukon alkiot oletetaan tyyppinsä levyisiksi.

Työnjako seuraa tästä: suunnittelija mitoittaa portit, muistit ja
silmukan yli elävät muuttujat, ja työkalu johtaa välitulokset.

## Kiinteä pilkku

Kirkkausytimen kertoimet 77, 150 ja 29 ovat murtolukuja 0,299, 0,587 ja
0,114 kerrottuina 256:lla. Tämä on *kiinteän pilkun* esitys:
kokonaisluku, jonka binääripilkun paikka on sovittu, tässä kahdeksan
murtobittiä. Kertolasku summaa murtobittien määrät, ja siirto `>> 8`
palauttaa pilkun paikalleen. Laitteistossa pilkku ei näy mitenkään, vaan
datapolku on sama kokonaislukudatapolku kuin edellä.

minihls:ssä pilkun paikka pidetään kirjaa käsin. Oikeiden työkalujen
kiinteän pilkun tyypit (`ap_fixed<W, I>`, `ac_fixed`) tekevät kirjanpidon
tyypissä: *W* on koko leveys ja *I* kokonaisosan bitit, tulon ja summan
pilkut kohdistetaan automaattisesti, ja sijoituksessa valitaan
pyöristys (katkaisu tai pyöristys lähimpään) ja ylivuodon käsittely
(kierto tai saturaatio). Esitysmuodon valinta, pyöristysvirhe ja
saturaation hinta ovat taidon *Lukujen esitys ja kiinteän pilkun
aritmetiikka* aiheita. Tämän luvun säännöt leveyden kasvusta pätevät
niihin sellaisinaan.

## Ylivuoto ja verifiointi

Seuraavassa ytimessä summa on mitoitettu yhdelle tulolle eikä kahdeksan
tulon summalle:

```{.cpp tiedosto="esimerkit/09-ylivuoto/mac.cpp" osa="ydin"}
```

Tuotetusta Verilogista näkyy, missä bitti katoaa. Summa `t6` on
23-bittinen, ja rekisteriin menevään arvoon `t7` otetaan siitä 22 alinta
bittiä:

```{.verilog tiedosto="esimerkit/09-ylivuoto/mac.v" osa="datapolku"}
```

Testipenkki laskee jokaiselle tapaukselle myös tarkan summan
64-bittisillä luvuilla:

```{.tuloste tiedosto="esimerkit/09-ylivuoto/odotettu" alkaen="$ ./csim" asti="RTL-simulaatio"}
```

Tuloksessa on kolme opetusta:

- **Yhteissimulaatio ei löydä virhettä.** C-malli ja RTL katkaisevat
  samassa kohdassa samalla tavalla, joten ne ovat bitilleen samat myös
  silloin, kun tulos on väärä. Yhteissimulaatio todentaa, että RTL
  vastaa mallia, ei sitä, että malli on oikein.
- **Sanitoija ei löydä virhettä.** `int`-summan ylivuoto on
  määrittelemätöntä käytöstä, ja luvun 11 sanitoija pysäyttää siihen.
  `luku<22>`:n ylivuoto on määritelty: arvo pyörähtää ympäri, kuten
  rekisterissä. Malli on bittitarkka juuri siksi, mutta varoitusta ei
  tule.
- **Satunnaistesti ei löydä virhettä.** Viisi tapausta kuudesta meni
  läpi, koska satunnaisten tulojen summa pysyy pienenä. Vain pahin
  tapaus, jossa kaikki arvot ovat tyyppinsä ääriarvoja, paljastaa
  virheen: tarkka summa on 2^23^ ja 22-bittinen tulos 0.

Liian kapea tyyppi löytyy siis vain vertaamalla ydintä viitemalliin,
joka on laskettu varmasti riittävän leveillä tyypeillä, ja syötteillä,
jotka ajavat jokaisen välituloksen ääriarvoonsa.

## Käytännössä

- **Mitoita portit ja tilamuuttujat itse.** Laske pahin tapaus: tulon
  leveys on operandien leveyksien summa, ja *N* termin summa tarvitsee
  $\lceil \log_2 N \rceil$ bittiä lisää. Kirjoita lasku kommenttiin tyypin viereen.
- **Anna työkalun johtaa välitulokset.** Älä katkaise välituloksia
  käsin, ellei katkaisu ole tarkoitus: täysi leveys on oikein, ja
  arvoalueanalyysi poistaa turhat bitit.
- **Lue leveydet raportista ennen pragmoja.** Kapeampi datapolku voi
  mahtua kellojaksoon ilman liukuhihnaa. FPGA:ssa kannattaa tarkistaa,
  mahtuuko kertolasku yhteen DSP-lohkoon.
- **Varo vakioita, siirtoja ja bittikäännettä,** kun siirrät koodia
  C:n tyypeistä HLS-tyyppeihin. Säännöt eroavat juuri niissä.
- **Testaa ääriarvoilla ja leveällä viitemallilla.** Yhteissimulaatio
  ja sanitoijat eivät näe määriteltyä ylivuotoa.
- **Saturaatio on suunnittelupäätös.** Jos pahin tapaus on
  harvinainen ja kierto olisi tuhoisa (esimerkiksi äänessä), arvo
  leikataan ääriarvoon. Se maksaa vertailun ja multiplekserin.

## Itsearviointi

- Osaat päätellä summan, tulon, siirron ja sekatyyppisen lausekkeen
  tyypin ja kertoa, missä kohdassa arvo katkeaa tai laajenee.
- Osaat selittää, miten C:n kokonaislukukorotus eroaa HLS-tyyppien
  säännöistä ja miksi `uint8_t` ei ole bittitarkka malli.
- Osaat mitoittaa pistetulon tyypit ja arvioida, miten leveys
  vaikuttaa kertojaan, ketjun pituuteen ja rekistereihin.
- Osaat kertoa, mitä arvoalueanalyysi voi päätellä ja miksi silmukan
  yli kertyvän arvon leveys jää suunnittelijalle.
- Osaat selittää, miksi yhteissimulaatio ja sanitoijat eivät löydä
  liian kapeaa tyyppiä, ja rakentaa testin, joka löytää sen.
