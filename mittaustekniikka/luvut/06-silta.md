# Mittaussilta ja johdotus

Edellisen luvun resistiiviset anturit jättivät kaksi ongelmaa.
Venymäliuskan resistanssi muuttuu vain promilleja, ja muutos pitäisi
erottaa suuresta vakio-osasta. Platinavastuksen resistanssi on niin
pieni, että johtimet näkyvät tuloksessa. Kummallekin on ratkaisu, joka
tehdään kytkennällä eikä laskennalla: silta ja nelijohdinmittaus. Luvun
kolmas aihe, suhdemittaus, poistaa herätejännitteen vaihtelun samalla
periaatteella. Piirit simuloidaan ngspicellä ja verrataan kaavoihin.

## Wheatstonen silta

Jos 350 Ω:n venymäliuskan läpi ajetaan virta ja jännite mitataan
suoraan, promillen venymä muuttaa lukemaa kaksi promillea. Mittarin
alue pitää valita koko jännitteen mukaan, ja kiinnostava muutos jää
viimeisiin numeroihin. *Wheatstonen silta* vähentää vakio-osan pois jo
piirissä. Siinä on kaksi jännitteenjakoa rinnakkain, ja lähtö otetaan
jakojen keskipisteiden väliltä.

![Neljännessilta: venymäliuska Rg ja kolme kiinteää vastusta. Solmujen
nimet ovat samat kuin netlistissä.](kuvat/silta-kytkenta.png){width=48%}

Kun kaikki neljä vastusta ovat yhtä suuret, keskipisteet ovat samassa
jännitteessä ja lähtö on nolla. Kun liuskan resistanssi kasvaa määrän
$\Delta R$, toinen keskipiste nousee. Merkitään suhteellista muutosta
$x = \Delta R / R$. Lähtöjännite on jännitteenjakojen erotus:

$$
U_\text{ulos} = U_\text{ex} \left( \frac{R(1 + x)}{R + R(1 + x)}
  - \frac{1}{2} \right)
  = U_\text{ex}\, \frac{x}{2\,(2 + x)} \approx U_\text{ex}\, \frac{x}{4} .
$$

Netlistissä liuskan resistanssia kasvatetaan silmukassa. Komento
`alter` muuttaa komponentin arvoa, `op` laskee toimintapisteen uudelleen
ja `let` nimeää solmujen erotuksen, jotta apumoduuli löytää sen
tulosteesta. Ohjauskieli on tuttu taidosta *Elektroniikan perusteet ja
SPICE*.

```{.spice tiedosto="esimerkit/06-silta.cir"}
```

Silta voidaan rakentaa kolmella tavalla sen mukaan, kuinka monta
haaraa on antureita:

```{.python tiedosto="esimerkit/06-silta.py" osa="kaavat"}
```

```{.python tiedosto="esimerkit/06-silta.py" osa="simulointi"}
```

```{.python tiedosto="esimerkit/06-silta.py" osa="lineaarisuus"}
```

```{.tuloste tiedosto="esimerkit/06-silta.odotettu"}
```

![Vasemmalla sillan lähtö resistanssin muutoksen funktiona 5 V:n
herätteellä. Oikealla neljännessillan poikkeama lineaarisesta
likiarvosta: virhe on puolet suhteellisesta
muutoksesta.](kuvat/silta.png){width=100%}

Simulointi ja kaava ovat yhtä mieltä. Tuloksista nähdään kolme asiaa.

Ensinnäkin signaali on pieni. Promillen venymä (0,2 %:n muutos
resistanssissa) antaa neljännessillasta 2,5 mV, kun heräte on 5 V.
Sillan herkkyys ilmoitetaan siksi yksikössä mV/V: lähtöjännite
täydellä kuormalla herätejännitteen volttia kohden. Voima-anturien
tyypillinen arvo on 2 mV/V, eli 5 V:n herätteellä koko mittausalue on
10 mV. Seuraavan luvun vahvistin on välttämätön.

Toiseksi neljännessilta ei ole aivan lineaarinen. Nimittäjän termi
$2 + x$ tekee virheen, joka on puolet suhteellisesta muutoksesta:
venymäliuskan 0,2 %:n muutoksella virhe on 0,1 % lukemasta, mutta
platinavastuksen kymmenien prosenttien muutoksilla jo useita prosentteja.
Epälineaarisuus on tunnettu, joten sen voi korjata laskennassa
kääntämällä tarkan kaavan.

Kolmanneksi useampi aktiivinen haara parantaa sekä herkkyyttä että
lineaarisuutta. *Puolisillassa* on kaksi liuskaa, joista toinen venyy
ja toinen puristuu, esimerkiksi taivutuspalkin ylä- ja alapinnalla.
Lähtö kaksinkertaistuu ja on tarkasti lineaarinen. *Kokosillassa*
kaikki neljä haaraa ovat liuskoja ja lähtö on nelinkertainen.
Punnitusanturit ovat kokosiltoja.

Sillalla on vielä neljäs etu, joka ei näy taulukosta. Kaikki samaan
haarapariin vaikuttavat muutokset kumoutuvat. Kun liuskat ovat samassa
lämpötilassa, niiden resistanssi muuttuu lämpötilan mukana yhtä paljon
ja keskipisteen jännite pysyy paikallaan. Neljännessillassakin
lämpötilan vaikutusta voi pienentää asentamalla viereen toisen,
kuormittamattoman liuskan sillan toiseksi haaraksi. Periaate on sama
kuin luvun 4 suhteessa: yhteinen virhe supistuu pois.

## Suhdemittaus

Sillan lähtö on suoraan verrannollinen herätejännitteeseen. Jos heräte
muuttuu prosentin, lähtö muuttuu prosentin, eikä sitä voi erottaa
kuorman muutoksesta. Herätteen ei silti tarvitse olla tarkka. Kun
AD-muuntimen vertailujännite otetaan samasta herätteestä, muunnin
mittaa lähdön *suhdetta* herätteeseen, ja herätteen muutos vaikuttaa
osoittajaan ja nimittäjään yhtä paljon.

```{.python tiedosto="esimerkit/06-suhde.py" osa="suhde"}
```

```{.tuloste tiedosto="esimerkit/06-suhde.odotettu"}
```

Kiinteällä 2,5 V:n referenssillä herätteen muutos näkyy tuloksessa
täysimääräisenä. Kun referenssi on puolet herätteestä, koodi ei muutu
lainkaan. Tätä kutsutaan *suhdemittaukseksi* (ratiometric measurement),
ja se on siltojen, potentiometrien ja termistorien jännitteenjakojen
vakiokytkentä. Mikrokontrollerin AD-muunnin käyttää usein
käyttöjännitettä referenssinä, joten käyttöjännitteestä syötetty
jännitteenjako on suhdemittaus ilman lisäosia. Epävarmuusbudjetista
poistuu herätteen rivi, ja jäljelle jäävät vastusten ja vahvistuksen
toleranssit.

## Johdinresistanssi: kaksi, kolme ja neljä johdinta

Platinavastus on usein metrien päässä mittalaitteesta. Kuparijohtimen
resistanssi on poikkipinnasta riippuen kymmenistä satoihin
milliohmeihin metriä kohden ja muuttuu lämpötilan mukana noin 0,4 %
astetta kohden, siis yhtä jyrkästi kuin anturi itse. Johdannon
mittauksessa johtimien 0,5 Ω teki 1,3 asteen virheen.

![Kaksijohdinkytkennässä mittari näkee johtimet anturin jatkeena.
Nelijohdinkytkennässä mittausvirta kulkee eri johtimia kuin jännite
mitataan, eikä jännitejohtimissa kulje
virtaa.](kuvat/johtimet-kytkenta.png){width=100%}

Netlistissä ovat rinnakkain kaikki kolme kytkentää. Anturi on
100 °C:ssa, jokaisen johtimen resistanssi on 0,5 Ω ja
kolmijohdinkytkennän paluujohdin poikkeaa muista 0,02 Ω.

```{.spice tiedosto="esimerkit/06-johtimet.cir"}
```

```{.python tiedosto="esimerkit/06-johtimet.py" osa="kytkennat"}
```

```{.tuloste tiedosto="esimerkit/06-johtimet.odotettu"}
```

*Kaksijohdinkytkennässä* molempien johtimien resistanssi lasketaan
anturiin, ja virhe on 2,6 °C. Kytkentä kelpaa vain, kun johtimet ovat
lyhyet tai anturin resistanssi suuri: Pt1000:lla sama johdin tekee
kymmenesosan virheestä ja termistorilla ei mitään.

*Kolmijohdinkytkennässä* kolmas johdin tuo mittarille anturin toisen
navan jännitteen. Mittari mittaa yhden johtimen jännitehäviön ja
vähentää sen kahdesti olettaen, että meno- ja paluujohdin ovat
samanlaiset. Virheeksi jää vain johtimien ero, tässä 0,05 °C.
Kolmijohdinkytkentä on teollisuuden tavallisin, koska se säästää yhden
johtimen ja oletus pitää kohtuullisesti, kun johtimet ovat samaa kaapelia.

*Nelijohdinkytkennässä* virta ja jännite kulkevat omissa
johdinpareissaan. Jännitemittarin tuloresistanssi on megaohmeja, joten
jännitejohtimissa ei kulje virtaa eikä synny häviötä. Johtimien
resistanssilla ei ole merkitystä, eikä niiden tarvitse olla samanlaisia.
Jäljelle jäävä alle sadasosa-asteen virhe syntyy mittarin 10 MΩ:n
tuloresistanssista, joka vie mittausvirrasta pienen osan. Kytkentää
kutsutaan myös Kelvin-kytkennäksi, ja sitä käytetään aina, kun mitataan
pieniä resistansseja: platinavastuksia, virranmittausvastuksia ja
kontaktiresistansseja.

Sama ajatus toistuu sillan herätteessä. Pitkän kaapelin päässä olevan
punnitusanturin herätejohtimissa syntyy jännitehäviö, joten sillan
todellinen heräte on pienempi kuin lähetetty. Kuusijohtimisessa
kytkennässä erillinen johdinpari tuo sillan navoilta todellisen
herätejännitteen takaisin, ja se kytketään AD-muuntimen referenssiksi:
nelijohdinmittaus ja suhdemittaus yhdessä.

Pienillä jännitteillä kohdataan vielä yksi johdotuksen ilmiö. Jokainen
kahden eri metallin liitos on termopari, ja lämpötilaerot liittimissä
tuottavat mikrovolttien tasajännitteitä mittaussilmukkaan. Ne poistetaan
kääntämällä mittausvirran suunta ja laskemalla kahden lukeman erotuksen
puolikas: anturin jännite vaihtaa merkkiä, lämpöjännite ei.

## Käytännössä

- Käytä siltaa, kun mitattava muutos on pieni osa anturin
  resistanssista. Mitä useampi haara on aktiivinen, sitä suurempi
  signaali ja sitä parempi lämpötilan kumoutuminen.
- Valitse sillan kiinteät vastukset pienen lämpötilakertoimen mukaan,
  ei pelkän toleranssin. Nollapisteen voi kalibroida, ryömintää ei.
- Ota AD-muuntimen referenssi samasta jännitteestä kuin anturin heräte
  aina kun mahdollista.
- Mittaa platinavastus neljällä johtimella, jos kaapelia on enemmän kuin
  metri tai epävarmuustavoite on alle asteen. Kolme johdinta on
  kompromissi, kaksi johdinta poikkeus.
- Kuljeta herätteen ja signaalin johtimet omina kierrettyinä pareinaan;
  luku 9 perustelee miksi.

## Itsearviointi

- Osaat johtaa neljännessillan lähtöjännitteen ja kertoa, mistä sen
  epälineaarisuus syntyy.
- Osaat selittää, miksi puoli- ja kokosilta ovat lineaarisia ja miksi
  lämpötilan vaikutus kumoutuu sillassa.
- Osaat perustella suhdemittauksen ja kytkeä AD-muuntimen referenssin
  sen mukaisesti.
- Osaat laskea johdinresistanssin aiheuttaman virheen ja valita kahden,
  kolmen ja neljän johtimen kytkennän välillä.
- Osaat simuloida mittauskytkennän ngspicellä ja verrata tulosta
  kaavaan.
