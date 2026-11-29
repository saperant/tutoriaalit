# Anturit

Anturi muuttaa mitattavan suureen sähköiseksi: resistanssiksi,
jännitteeksi, virraksi, varaukseksi tai kapasitanssiksi. Se on
mittausketjun ensimmäinen lohko, ja sen virheet kulkevat ketjun läpi
sellaisinaan, sillä mikään myöhempi lohko ei tiedä, mitä anturin olisi
pitänyt näyttää. Tässä luvussa käydään läpi anturin ominaisuudet,
tavallisimmat anturityypit ja ne virhelähteet, jotka syntyvät jo ennen
kuin signaali on johtimessa.

## Ominaiskäyrä ja sen tunnusluvut

Anturin *ominaiskäyrä* kertoo lähdön tulon funktiona, esimerkiksi
resistanssin lämpötilan funktiona. Datalehti tiivistää käyrän ja sen
virheet muutamaan tunnuslukuun:

| Tunnusluku | Merkitys |
|-----------------|------------------------------------------------------------|
| mittausalue | tulon arvot, joilla erittelyt pätevät |
| herkkyys | käyrän kulmakerroin: lähdön muutos tulon yksikköä kohden |
| epälineaarisuus | käyrän suurin poikkeama suorasta, yleensä prosentteina alueesta |
| hystereesi | ero lukemissa, kun samaan pisteeseen tullaan ylhäältä ja alhaalta |
| toistettavuus | lukemien hajonta, kun sama piste mitataan toistuvasti samasta suunnasta |
| ryömintä | lähdön hidas muutos ajan tai lämpötilan mukana tulon pysyessä samana |
| ristikkäisherkkyys | herkkyys muulle kuin mitattavalle suureelle, tavallisimmin lämpötilalle |
| vasteaika | aika, jossa lähtö asettuu tulon muutoksen jälkeen (luku 10) |

Epälineaarisuus ei ole virhe, jos käyrä tunnetaan: ohjelma voi laskea
käänteisfunktion. Hystereesi, ryömintä ja ristikkäisherkkyys sen sijaan
tekevät lähdöstä monikäsitteisen, eikä niitä voi korjata tuntematta
anturin historiaa tai ympäristöä.

Anturit jakautuvat kahteen ryhmään. *Passiivinen* anturi muuttaa
sähköistä ominaisuuttaan, kuten resistanssia, ja tarvitsee herätteen:
virran tai jännitteen, jolla ominaisuus mitataan. *Aktiivinen* anturi
tuottaa signaalin itse, kuten termopari jännitteen tai pietsokide
varauksen.

| Anturi | Suure | Signaali | Tyypillinen ongelma |
|------------------|--------------------|------------------------------|--------------------------------|
| platinavastus | lämpötila | resistanssi, 0,39 %/°C | johtimet, itselämpeneminen |
| NTC-termistori | lämpötila | resistanssi, noin −4 %/°C | jyrkkä epälineaarisuus |
| termopari | lämpötilaero | jännite, noin 40 µV/°C | kylmäliitos, pieni signaali |
| venymäliuska | venymä, voima | resistanssi, promilleja | lämpötila, pieni muutos |
| kapasitiivinen | siirtymä, kosteus | kapasitanssi, pikofaradeja | hajakapasitanssit, kaapeli |
| induktiivinen (LVDT) | siirtymä | vaihtojännitteen amplitudi | vaatii herätteen ja ilmaisun |
| pietsosähköinen | kiihtyvyys, voima | varaus | ei mittaa tasaista kuormaa |
| fotodiodi | valoteho | virta, nano- ja mikroampeereja | pimeävirta, taustavalo |
| MEMS-anturi | kiihtyvyys, paine | digitaalinen väylä | nollapisteen lämpöryömintä |

Kapasitiivinen ja induktiivinen anturi mitataan vaihtojännitteellä, ja
niiden signaalin ilmaisu on sama tehtävä kuin luvun 9 lukittu
vahvistin. Pietsoanturi tuottaa varausta vain kuorman muuttuessa, joten
se sopii värähtelyyn ja iskuihin mutta ei staattiseen punnitukseen.
Fotodiodin virta muutetaan jännitteeksi transimpedanssivahvistimella,
jota käsittelee taito *Analogiaelektroniikka*. MEMS-anturissa
mittausketju on samalla piisirulla ja tulos luetaan väylältä (taito
*Oheislaiteväylät*), mutta anturin nollavirhe, kohina ja lämpöryömintä
ovat silti käyttäjän vastuulla. Tässä luvussa lasketaan tarkemmin neljä
ensimmäistä.

## Platinavastus Pt100

Platinan resistanssi kasvaa lämpötilan mukana lähes lineaarisesti ja
hyvin toistettavasti, minkä vuoksi platinavastus on teollisuuden
tarkkojen lämpötilamittausten perusanturi. Pt100:n resistanssi on 100 Ω
ja Pt1000:n 1000 Ω lämpötilassa 0 °C. Standardi IEC 60751 määrittelee
ominaiskäyrän Callendarin ja Van Dusenin yhtälönä:

$$
R(t) = R_0 \left(1 + A t + B t^2\right), \qquad t \ge 0\ {}^\circ\text{C},
$$

ja pakkasella sulkuihin lisätään termi $C\,(t - 100)\,t^3$. Kertoimet
ovat $A = 3{,}9083 \cdot 10^{-3}$, $B = -5{,}775 \cdot 10^{-7}$ ja
$C = -4{,}183 \cdot 10^{-12}$, kun lämpötila on celsiusasteina.

```{.python tiedosto="esimerkit/anturit.py" osa="pt100"}
```

Mittauksessa tarvitaan käänteinen suunta, lämpötila resistanssista.
Nollan yläpuolella toisen asteen yhtälö ratkeaa suljetussa muodossa.
Pakkasella ratkaisua tarkennetaan Newtonin menetelmällä, joka on tuttu
taidosta *Numeeriset menetelmät*.

```{.python tiedosto="esimerkit/05-pt100.py" osa="kayra"}
```

```{.python tiedosto="esimerkit/05-pt100.py" osa="toleranssi"}
```

```{.tuloste tiedosto="esimerkit/05-pt100.odotettu"}
```

Herkkyys on noin 0,39 Ω/°C ja pienenee hitaasti lämpötilan noustessa.
Suhteellisesti se on pieni: yhden asteen muutos muuttaa resistanssia
alle 0,4 %. Tästä seuraa platinavastuksen koko mittaustekniikka.
Johdannon puolen ohmin johdinresistanssi vastasi 1,3 astetta, ja
mittausketjun pitää erottaa milliohmeja.

Lineaarinen likiarvo $R = R_0(1 + At)$ on houkutteleva, koska sen
kääntäminen on yksi jakolasku. Taulukon mukaan se on puolen asteen
sisällä vain välillä −50…+50 °C; 200 °C:ssa virhe on jo kuusi astetta.
Toisen asteen termiä ei siis voi jättää pois.

Toleranssiluokka kertoo, kuinka paljon anturiyksilö saa poiketa
standardin käyrästä. Luokan A raja on $\pm(0{,}15 + 0{,}002\,|t|)$ °C
ja luokan B $\pm(0{,}30 + 0{,}005\,|t|)$ °C. Raja kasvaa lämpötilan
mukana, koska sekä nollapisteen että kulmakertoimen poikkeama
vaikuttavat. Luvun 3 budjetissa juuri tämä toleranssi hallitsi tulosta.

## NTC-termistori

NTC-termistori on puolijohdekeraamia, jonka resistanssi pienenee
jyrkästi lämpötilan noustessa. Yksinkertaisin malli on
*beeta-malli*, jossa $T$ on lämpötila kelvineinä ja $R_{25}$
resistanssi lämpötilassa 25 °C:

$$
R(T) = R_{25}\, \exp\!\left(B \left(\frac{1}{T} - \frac{1}{298{,}15\ \text{K}}\right)\right).
$$

```{.python tiedosto="esimerkit/anturit.py" osa="ntc"}
```

```{.python tiedosto="esimerkit/05-ntc.py" osa="herkkyys"}
```

Termistorin herkkyys on kymmenkertainen platinavastukseen verrattuna,
−4,4 %/°C huoneenlämmössä, ja resistanssi on kilo-ohmeja, joten
johdinresistanssilla ei ole merkitystä. Siksi termistori on halpojen
ja pienten lämpötilamittausten yleisin anturi. Hinta on
epälineaarisuus: resistanssi muuttuu välillä 0…100 °C lähes
viisikymmenkertaisesti. Beeta-malli on lisäksi likiarvo, ja $B$ ja
$R_{25}$ vaihtelevat yksilöstä toiseen prosentin tai useita.

Termistori kytketään tavallisesti jännitteenjakoon sarjavastuksen
kanssa. Jako tekee kaksi asiaa: se muuttaa resistanssin jännitteeksi ja
samalla suoristaa käyrää.

```{.python tiedosto="esimerkit/05-ntc.py" osa="jakaja"}
```

```{.tuloste tiedosto="esimerkit/05-ntc.odotettu"}
```

![Vasemmalla platinavastuksen lineaarisen likiarvon virhe. Oikealla
NTC-termistorin jännitteenjaon lähtö kolmella sarjavastuksella: kun
sarjavastus on termistorin resistanssi mittausalueen keskellä, käyrä on
lähes suora.](kuvat/anturit.png){width=100%}

Kun sarjavastus on yhtä suuri kuin termistorin resistanssi alueen
keskellä, lähtö on S-kirjaimen muotoinen käyrä, jonka keskiosa on lähes
suora: epälineaarisuus on alle neljä prosenttia alueesta, ja herkkyys on
suurimmillaan. Liian pieni tai liian suuri sarjavastus vie sekä
lineaarisuuden että kaksi kolmasosaa herkkyydestä. Loppu epälineaarisuus
poistetaan ohjelmassa; luku 8 näyttää miten.

## Termopari

Kun kahden eri metallin liitos lämpenee, johtimien vapaiden päiden
välille syntyy jännite. Ilmiö on Seebeckin ilmiö, ja liitosparia
kutsutaan termopariksi. Jännite on pieni, tyypin K termoparilla noin
41 µV astetta kohden, mutta anturi on halpa ja kestävä ja toimii yli
tuhannen asteen lämpötiloissa.

Termoparin tärkein ominaisuus unohtuu helposti: se mittaa
*lämpötilaeroa*. Jännite riippuu mittauspään ja sen liitoskohdan
lämpötilojen erosta, jossa termoparilanka vaihtuu kupariksi. Tätä
liitoskohtaa kutsutaan kylmäliitokseksi.

```{.python tiedosto="esimerkit/anturit.py" osa="termopari"}
```

Malli on tarkoituksella yksinkertaistettu: Seebeckin kerroin on siinä
vakio. Todellisuudessa kerroin muuttuu lämpötilan mukana, ja jännitteen
ja lämpötilan vastaavuus lasketaan standardin IEC 60584 taulukoista tai
polynomeista. Periaate on silti sama.

```{.python tiedosto="esimerkit/05-termopari.py" osa="kylmaliitos"}
```

```{.python tiedosto="esimerkit/05-termopari.py" osa="erottelu"}
```

```{.tuloste tiedosto="esimerkit/05-termopari.odotettu"}
```

Sama 300 °C:n kohde tuottaa eri jännitteen sen mukaan, kuinka lämmin
liitin on. Jos ohjelma olettaa liittimen olevan 25 °C:ssa ja laitteen
sisällä on 31 °C, tulos on kuusi astetta pielessä. Siksi
termoparimittari mittaa liittimen lämpötilan erillisellä anturilla,
yleensä termistorilla tai puolijohdeanturilla, ja lisää sen tulokseen.
Tätä kutsutaan *kylmäliitoksen kompensoinniksi*. Sen virhe siirtyy
tulokseen aste asteesta, joten liittimen ja kompensointianturin pitää
olla samassa lämpötilassa: sama metallikappale, ei ilmavirtaa, ei
lämmönlähteitä vieressä.

Kymmenesosa-asteen erottelu vaatii neljän mikrovoltin muutoksen
havaitsemista. Sillä tasolla jokainen ylimääräinen metallipari
johdotuksessa on itsekin termopari, ja häiriöiden torjunta (luku 9) on
välttämätöntä.

## Venymäliuska

Venymäliuska on ohut vastuskuvio, joka liimataan kappaleen pintaan. Kun
kappale venyy, kuvio pitenee ja ohenee, ja sen resistanssi kasvaa:

$$
\frac{\Delta R}{R} = k\, \varepsilon ,
$$

jossa $\varepsilon$ on suhteellinen venymä ja $k$ liuskakerroin,
metalliliuskoilla noin 2. Voima-, paino- ja paineanturit ovat useimmiten
jousikappaleita, joihin on liimattu venymäliuskoja.

```{.python tiedosto="esimerkit/anturit.py" osa="liuska"}
```

Moduulin itsetesti tulostaa jokaisesta anturista muutaman pisteen:

```{.tuloste tiedosto="esimerkit/anturit.odotettu"}
```

Viimeinen rivi kertoo venymäliuskan ongelman. Teräksen suuri mutta
turvallinen venymä on promillen luokkaa (1000 µε eli mikrostrainia), ja
se muuttaa 350 Ω:n liuskaa 0,7 Ω. Mitattava muutos on kaksi promillea
resistanssista, ja siitä halutaan erottaa tuhannesosa. Samalla liuskan
resistanssi muuttuu lämpötilan mukana enemmän kuin kuormasta. Ratkaisu
on mitata resistanssin *muutosta* suoraan sillalla, jossa lämpötilan
vaikutus kumoutuu; se on seuraavan luvun aihe.

## Itselämpeneminen, kuormitus ja hystereesi

Anturi ei ole koskaan pelkkä tarkkailija. Mittaus ottaa kohteesta
energiaa tai tuo sitä siihen, ja anturi reagoi omaan historiaansa.
Kolme tavallisinta ilmiötä voidaan laskea.

**Itselämpeneminen.** Resistiivisen anturin läpi kulkeva mittausvirta
lämmittää sitä teholla $P = I^2 R$, ja anturi mittaa oman lämpötilansa,
ei ympäristön.

```{.python tiedosto="esimerkit/05-virhelahteet.py" osa="itselampo"}
```

**Kuormitus.** Jännitettä tuottavan anturin lähtöresistanssi ja
mittarin tuloresistanssi muodostavat jännitteenjaon. Asia on tuttu
taidosta *Elektroniikan perusteet ja SPICE*: lähde on Théveninin
vastine, ja mittari kuormittaa sitä.

```{.python tiedosto="esimerkit/05-virhelahteet.py" osa="kuormitus"}
```

**Hystereesi.** Mekaanisissa antureissa kitka ja materiaalin
viskoelastisuus saavat lähdön riippumaan tulosuunnasta. Ohjelma mallintaa
ilmiön välyksenä.

```{.python tiedosto="esimerkit/05-virhelahteet.py" osa="hystereesi"}
```

```{.tuloste tiedosto="esimerkit/05-virhelahteet.odotettu"}
```

Itselämpenemisessä on vastakkain kaksi vaatimusta. Suuri virta antaa
suuren jännitteen ja pienen kohinan, mutta lämpenemä kasvaa virran
neliössä: 1 mA:lla se on 0,03 °C ja 10 mA:lla jo lähes kolme astetta.
Pt100:lle käytetään siksi tavallisesti enintään 1 mA:n virtaa. Lämpenemä
riippuu myös ympäristöstä: virtaavassa vedessä se on murto-osa siitä,
mitä seisovassa ilmassa. Jos virran voi kytkeä kahdelle tasolle,
lämpenemän voi mitata ja korjata.

Kuormitusvirhe on aina negatiivinen ja sitä suurempi, mitä lähempänä
lähteen ja mittarin resistanssit ovat toisiaan. Sadasosan virheeseen
tarvitaan mittari, jonka tuloresistanssi on satakertainen lähteeseen
verrattuna. Megaohmin lähdettä, esimerkiksi pH-elektrodia, ei voi mitata
tavallisella yleismittarilla lainkaan.

Hystereesiä ei voi korjata laskemalla, koska lukema ei kerro, kummasta
suunnasta siihen tultiin. Sen voi vain ottaa mukaan epävarmuuteen tai
kiertää mittaamalla aina samasta suunnasta.

Neljäs virhelähde ei näy missään laskussa: **asennus**. Lämpötila-anturi
mittaa oman lämpötilansa, ja se on kohteen lämpötila vain, jos
lämpökontakti on hyvä ja anturin johtimet tai suojaputki eivät johda
lämpöä pois. Venymäliuska mittaa liimasauman venymän ja
kiihtyvyysanturi kiinnityksensä värähtelyn. Asennusvirheet ovat usein
suurempia kuin kaikki sähköiset virheet yhteensä, ja ne kuuluvat
epävarmuusbudjettiin omana rivinään.

## Käytännössä

- Valitse anturi mittausalueen, vaaditun epävarmuuden ja ympäristön
  mukaan, älä tottumuksesta. Termistori riittää huonelämpötilaan,
  platinavastus tarkkaan mittaukseen ja termopari korkeisiin
  lämpötiloihin.
- Lue datalehdestä herkkyyden lisäksi sen toleranssi, lämpötilariippuvuus
  ja pitkän ajan stabiilius. Ne määräävät, kuinka usein anturi on
  kalibroitava.
- Pidä resistiivisen anturin mittausvirta pienenä ja laske lämpenemä.
  Pulssitettu heräte pienentää keskimääräistä tehoa.
- Tarkista, että mittarin tai vahvistimen tuloresistanssi on vähintään
  satakertainen anturin lähtöresistanssiin verrattuna.
- Termoparilla pidä liittimet tasalämpöisinä ja käytä koko matkalla
  samaa termoparityyppiä olevaa jatkojohtoa.
- Kirjaa asennustapa. Sama anturi eri kohdassa tai eri kiinnityksellä on
  eri mittaus.

## Itsearviointi

- Osaat lukea anturin datalehdestä herkkyyden, epälineaarisuuden,
  hystereesin ja ryöminnän ja kertoa, mitkä niistä voi korjata
  laskennalla.
- Osaat laskea platinavastuksen lämpötilan resistanssista ja kertoa,
  milloin lineaarinen likiarvo riittää.
- Osaat valita NTC-termistorin sarjavastuksen ja perustella valinnan.
- Osaat selittää, miksi termopari tarvitsee kylmäliitoksen
  kompensoinnin.
- Osaat arvioida itselämpenemisen ja kuormituksen aiheuttaman virheen.
