# Häiriöt, maadoitus ja suojaus

Mittaussignaali on usein millivoltteja tai mikrovoltteja, ja sen
ympärillä on 230 voltin verkkojännite, moottoreita, hakkuriteholähteitä
ja radiolähettimiä. Häiriö on mikä tahansa signaaliin summautuva
jännite, joka ei tule mitattavasta suureesta. Kohinasta se eroaa siinä,
että sillä on lähde ja reitti, ja kummallekin voi tehdä jotain. Tässä
luvussa käydään läpi reitit, joita pitkin häiriö pääsee mittaukseen,
keinot katkaista ne ja kaksi tapaa poistaa häiriö, joka pääsi silti
läpi: integrointi verkkojakson yli ja lukittu vahvistin.

## Kytkeytymistavat

Häiriöllä on aina kolme osaa: lähde, kytkeytymistie ja vastaanottaja.
Jos yksikin puuttuu, häiriötä ei ole. Lähteelle voi harvoin tehdä
mitään, joten työ kohdistuu tiehen ja vastaanottajaan.

```{.dot otsikko="Häiriön neljä kytkeytymistietä lähteestä mittauspiiriin ja kunkin tavallisin torjuntakeino." leveys="100%"}
digraph {
  rankdir=LR;
  lahde [label="häiriölähde:\nverkko, moottori,\nhakkuri"];
  kap [label="kapasitiivinen:\nsähkökenttä,\nhajakapasitanssi"];
  ind [label="induktiivinen:\nmagneettikenttä,\nsilmukan pinta-ala"];
  joh [label="johtuva: yhteinen\nmaa tai syöttö"];
  sat [label="säteilevä:\nradiotaajuudet"];
  piiri [label="mittaus-\npiiri"];
  lahde -> kap;
  lahde -> ind;
  lahde -> joh;
  lahde -> sat;
  kap -> piiri [label="suojavaippa"];
  ind -> piiri [label="kierretty pari"];
  joh -> piiri [label="yhden pisteen maadoitus"];
  sat -> piiri [label="kotelo, suodatus"];
}
```

**Kapasitiivinen kytkeytyminen.** Kahden johtimen välillä on aina
hajakapasitanssia, vierekkäisillä johtimilla kymmeniä pikofaradeja
metriä kohden. Sen kautta vaihtojännite ajaa virtaa
signaalijohtimeen, ja virta muuttuu jännitteeksi signaalipiirin
impedanssissa. Netlistassa verkkojohdin kytkeytyy 10 pF:n kautta
signaalijohtimeen, jonka impedanssia maahan vaihdetaan:

```{.spice tiedosto="esimerkit/09-kytkeytyminen.cir"}
```

Vaihtovirta-analyysi `ac` lasketaan yhdellä taajuudella, 50 Hz, ja
`vm` on solmun jännitteen amplitudi. Python laskee saman jännitteenjaon
kompleksisilla impedansseilla:

```{.python tiedosto="esimerkit/09-kytkeytyminen.py" osa="kapasitiivinen"}
```

**Induktiivinen kytkeytyminen.** Virrallinen johdin synnyttää
ympärilleen magneettikentän, ja muuttuva kenttä indusoi jännitteen
jokaiseen silmukkaan, jonka läpi se kulkee. Jännite on verrannollinen
silmukan pinta-alaan:

```{.python tiedosto="esimerkit/09-kytkeytyminen.py" osa="induktiivinen"}
```

```{.tuloste tiedosto="esimerkit/09-kytkeytyminen.odotettu"}
```

Kapasitiivisesti kytkeytyvä hurina on suoraan verrannollinen piirin
impedanssiin. Sadan ohmin piirissä se on kymmeniä mikrovoltteja,
megaohmin piirissä yli puoli volttia, ja avoimen oskilloskoopin
mittapään päässä useita voltteja. Tämä selittää, miksi irrallaan
roikkuva mittajohto näyttää 50 hertsin siniaaltoa. Torjuntakeinoja on
kaksi: pieni impedanssi ja *suojavaippa*. Maadoitettu vaippa
signaalijohtimen ympärillä ottaa hajakapasitanssin virran vastaan ja
johtaa sen maahan, jolloin signaalijohtimeen kytkeytyy vain
vaipan aukoista jäävä murto-osa. Simuloinnissa jäännös on sadasosa.

Magneettikenttään vaippa ei auta, koska ohut kupari tai alumiini ei
pysäytä matalataajuista magneettikenttää. Induktiivinen kytkeytyminen
torjutaan pienentämällä silmukan pinta-alaa: meno- ja paluujohdin
kulkevat vierekkäin, mieluiten *kierrettynä parina*. Kierteen
peräkkäisiin lenkkeihin indusoituvat jännitteet ovat vastakkaismerkkisiä
ja kumoavat toisensa. Esimerkissä sentin etäisyydellä kulkevat johtimet
keräävät 63 µV, mikä vastaa termoparimittauksessa puolentoista asteen
heiluntaa; kierretyssä parissa jäännös on alle mikrovoltin.

Induktiivinen häiriö ei riipu piirin impedanssista, ja se on pahin
pieni-impedanssisissa piireissä, joissa signaalikin on pieni. Jos
häiriö pienenee, kun signaalilähteen impedanssia pienennetään, se on
kapasitiivista; jos ei, induktiivista.

## Maasilmukka

Johtuvista häiriöistä tavallisin syntyy maadoituksesta. "Maa" ei ole
sama potentiaali kaikkialla: kahden pistorasian suojamaiden välillä on
kymmenien tai satojen millivolttien vaihtojännite, koska
maadoitusjohtimissa kulkee vuotovirtoja ja niillä on resistanssia. Kun
anturi on maadoitettu omassa päässään ja mittalaite omassaan ja ne
yhdistetään signaalikaapelilla, syntyy silmukka, jossa maiden
potentiaaliero ajaa virtaa.

![Maasilmukka. Maiden välinen häiriöjännite Vg ajaa virtaa
paluujohtimen kautta, ja paluujohtimen jännitehäviö summautuu
signaaliin.](kuvat/maasilmukka-kytkenta.png){width=72%}

```{.spice tiedosto="esimerkit/09-maasilmukka.cir"}
```

Piiri lasketaan kahdesti, ensin pelkällä signaalilla ja sitten pelkällä
häiriöllä, jolloin niiden vaikutukset saadaan erikseen.

```{.python tiedosto="esimerkit/09-maasilmukka.py" osa="silmukka"}
```

```{.tuloste tiedosto="esimerkit/09-maasilmukka.odotettu"}
```

Yksipäisessä mittauksessa paluujohdin on osa maiden välistä virtapiiriä.
Sadan millivoltin potentiaalierosta kolmasosa jää paluujohtimen yli, ja
mittari näkee sen signaalin jatkeena: häiriö on kolme kertaa signaalin
suuruinen. Differentiaalisessa mittauksessa paluujohtimessa ei kulje
virtaa, ja maiden ero näkyy vahvistimelle yhteismuotoisena
jännitteenä, jonka se vaimentaa. Jäljelle jää puoli prosenttia
signaalista, ja sekin johtuu vain esimerkin vastusten 0,1 %:n
epäsovituksesta.

Maasilmukan voi katkaista kolmella tavalla:

- Maadoitetaan järjestelmä vain yhdestä pisteestä. Anturi eristetään
  rungostaan tai mittalaite tehdään kelluvaksi, esimerkiksi
  akkukäyttöiseksi.
- Mitataan differentiaalisesti, jolloin maiden ero on yhteismuotoista
  jännitettä. Tämä on tavallisin ratkaisu.
- Erotetaan piirit galvaanisesti erotusvahvistimella, optoerottimella
  tai digitaalisella erottimella, kun potentiaaliero on suuri tai
  turvallisuus vaatii.

Suojavaippa liittyy samaan asiaan. Jos vaippa maadoitetaan molemmista
päistä, se muodostaa itse maasilmukan ja siinä kulkee virtaa.
Matalataajuisissa mittauksissa vaippa maadoitetaan siksi vain
mittalaitteen päästä. Radiotaajuisia häiriöitä vastaan vaippa taas
toimii vain molemmista päistä maadoitettuna, joten ohje riippuu
taajuusalueesta.

## Verkkohurinan vaimennus integroimalla

Osa hurinasta pääsee aina läpi. Sen voi poistaa laskemalla, koska sen
taajuus tunnetaan. Jos lukema on signaalin keskiarvo täsmälleen yhden
verkkojakson ajalta, 50 hertsin siniaallon positiivinen ja negatiivinen
puolijakso kumoavat toisensa, oli hurinan amplitudi tai vaihe mikä
tahansa. Keskiarvoistus ajan $T$ yli vaimentaa taajuutta $f$ kertoimella

$$
\left| \frac{\sin(\pi f T)}{\pi f T} \right| ,
$$

joka on nolla aina, kun $fT$ on kokonaisluku.

```{.python tiedosto="esimerkit/09-integrointi.py" osa="vaimennus"}
```

```{.tuloste tiedosto="esimerkit/09-integrointi.odotettu"}
```

![Keskiarvoistuksen vaimennus 50 ja 60 hertsin hurinalle integrointiajan
funktiona. Nollakohdat ovat verkkojakson monikerroissa; 100 ms on
molempien taajuuksien yhteinen jakso.](kuvat/hurina.png){width=88%}

Taulukossa 100 dB tarkoittaa täydellistä nollaa laskentatarkkuuden
rajoissa. Simuloitu pahin tapaus yli kaikkien vaiheiden vastaa kaavaa.
Tuloksista nähdään:

- Verkkojaksoa lyhyempi integrointi ei auta käytännössä lainkaan.
- Integrointiaika 20 ms nollaa 50 hertsin ja sen kaikki harmoniset.
  Aika 100 ms on viisi 50 hertsin ja kuusi 60 hertsin jaksoa, joten se
  toimii kummassakin verkossa.
- Vaimennus riippuu siitä, kuinka tarkasti integrointiaika osuu
  verkkojaksoon. Kun verkon taajuus poikkeaa 0,1 Hz nimellisestä,
  vaimennus on 54 dB eikä ääretön. Pidempi integrointi ei paranna tätä.
- Verkkojakson monikertojen välissä, esimerkiksi 30 ms:n kohdalla,
  vaimennus on huono.

Tämän vuoksi yleismittareiden integrointiaika ilmoitetaan
verkkojaksoina (NPLC, number of power line cycles), ja
delta-sigma-muuntimissa on näytenopeuksia, joiden digitaalisen
suotimen nollat osuvat 50 ja 60 hertsiin. Jos mittauslaitteen näytenopeuden
voi valita, 10 näytettä sekunnissa on hurinan kannalta parempi kuin 12
tai 15.

## Lukittu vahvistin

Integrointi poistaa häiriön, jonka taajuus tunnetaan. *Lukittu
vahvistin* (lock-in amplifier) kääntää asetelman: signaali siirretään
tunnetulle taajuudelle, ja kaikki muu poistetaan. Anturia herätetään
vaihtojännitteellä, jonka taajuus valitaan kauas hurinasta ja hitaasta
ryöminnästä. Mittaussignaali kerrotaan samalla referenssillä ja
keskiarvoistetaan. Referenssin taajuinen komponentti antaa tulosta
tasajännitteen; kaikki muut taajuudet antavat vaihtojännitettä, jonka
keskiarvo on nolla.

Esimerkissä millivoltin signaali taajuudella 1 kHz on hautautunut
20 mV:n kohinaan, 50 mV:n hurinaan ja ryömivään nollatasoon:

```{.python tiedosto="esimerkit/09-lukittu.py" osa="signaali"}
```

Signaalin vaihetta ei tunneta, joten kerrotaan sekä sinillä että
kosinilla. Tulojen keskiarvot ovat signaalin kaksi kohtisuoraa
komponenttia, ja amplitudi on niiden neliösumman juuri:

```{.python tiedosto="esimerkit/09-lukittu.py" osa="lukitus"}
```

```{.python tiedosto="esimerkit/09-lukittu.py" osa="ajo"}
```

```{.tuloste tiedosto="esimerkit/09-lukittu.odotettu"}
```

![Lukitun vahvistimen amplitudiarvio integrointiajan funktiona
kymmenellä eri kohinalla. Vaakaviiva on todellinen 1 mV, ja
katkoviivat ovat odotetun hajonnan rajat, jotka kapenevat kuten
$1/\sqrt{T}$.](kuvat/lukittu.png){width=88%}

Ilman lukitusta signaalin tehollisarvo on 41 mV, ja se on käytännössä
pelkkää häiriötä. Lukitus löytää millivoltin signaalin: sekunnin
integroinnilla 20 %:n ja sadalla sekunnilla parin prosentin
tarkkuudella. Myös vaihe, 0,6 radiaania, löytyy. Menetelmä on
kapeakaistainen suodin, jonka keskitaajuus on täsmälleen referenssin
taajuus ja jonka kaista on integrointiajan käänteisluku. Mitä pidempi
integrointi, sitä kapeampi kaista ja sitä vähemmän kohinaa pääsee läpi.

Lyhyellä integroinnilla amplitudi on kohinan tasolla, ja silloin pätee
luvun 4 varoitus: komponenttien neliösumman juuri on harhainen, kun
signaali on pieni kohinaan verrattuna. Tulos 0,8 mV kymmenesosasekunnin
integroinnilla voisi syntyä ilman signaaliakin.

Sama periaate on monen mittalaitteen sisällä: vaihtojännitteellä
herätetyissä siltavahvistimissa, kapasitiivisissa ja induktiivisissa
antureissa, impedanssimittareissa ja optisissa mittauksissa, joissa
valonlähdettä katkotaan taustavalon erottamiseksi.

## Käytännössä

- Selvitä ensin kytkeytymistapa. Kokeile, muuttuuko häiriö, kun kaapelia
  siirretään (kenttä), kun laitteen maadoitusta muutetaan (maasilmukka)
  tai kun lähdeimpedanssia pienennetään (kapasitiivinen).
- Käytä kierrettyä, suojattua paria anturisignaaleille. Maadoita vaippa
  matalilla taajuuksilla vain mittalaitteen päästä.
- Mittaa differentiaalisesti aina, kun anturi ja mittalaite ovat eri
  paikoissa tai eri laitteiden syötössä.
- Pidä signaalikaapelit erillään teho- ja moottorikaapeleista ja risteä
  ne suorassa kulmassa.
- Valitse integrointiaika tai näytenopeus verkkojakson monikerraksi.
- Mittaa häiriötaso oikosulkemalla tulo anturin päästä: se, mitä jää
  jäljelle, ei tule anturista.

## Itsearviointi

- Osaat nimetä häiriön kytkeytymistavat ja kunkin torjuntakeinon.
- Osaat laskea kapasitiivisesti kytkeytyvän hurinan suuruuden, kun
  hajakapasitanssi ja piirin impedanssi tunnetaan.
- Osaat selittää maasilmukan synnyn ja kolme tapaa katkaista se.
- Osaat valita integrointiajan, joka vaimentaa verkkohurinan, ja kertoa,
  mikä rajoittaa vaimennusta.
- Osaat kuvata lukitun vahvistimen periaatteen ja sen, miten
  integrointiaika vaikuttaa tuloksen kohinaan.
