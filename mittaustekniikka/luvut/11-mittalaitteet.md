# Aika, taajuus ja mittalaitteet

Tässä luvussa on kaksi aihetta, joita yhdistää datalehden lukeminen.
Ensimmäinen on ajan ja taajuuden mittaus, joka poikkeaa muista
suureista: se tehdään laskemalla, ja siihen päästään halvalla
tarkemmin kuin mihinkään muuhun. Toinen on työpöydän kaksi
yleisintä mittalaitetta, yleismittari ja oskilloskooppi. Niiden
erittelyt on kirjoitettu tiiviillä kielellä, ja kummallakin on tapansa
vaikuttaa mitattavaan piiriin.

## Taajuuden mittaus laskemalla

Taajuus on jaksojen määrä aikayksikössä, joten sen voi mitata
laskemalla signaalin reunat tunnetun ajan, *porttiajan*, kuluessa.
Tulos on kokonaisluku jaettuna porttiajalla.

```{.python tiedosto="esimerkit/11-laskuri.py" osa="suora"}
```

Portti aukeaa satunnaisessa kohdassa signaalin jaksoa, joten reunojen
määrä voi vaihdella yhdellä. Tämä *yhden pulssin epävarmuus* (±1
count) on laskennan perusrajoitus. Suhteellisena se on sitä suurempi,
mitä vähemmän pulsseja porttiaikaan mahtuu, eli pahin pienillä
taajuuksilla.

Ongelma kierretään kääntämällä mittaus toisin päin. *Käänteisessä
laskennassa* mitataan signaalin kokonaisten jaksojen kesto laskurin
omalla, nopealla kellolla ja lasketaan taajuus jakamalla:

```{.python tiedosto="esimerkit/11-laskuri.py" osa="kaanteinen"}
```

Kumpikin menetelmä vertaa signaalia laskurin omaan kelloon, ja kellon
virhe siirtyy tulokseen sellaisenaan:

```{.python tiedosto="esimerkit/11-laskuri.py" osa="aikakanta"}
```

```{.tuloste tiedosto="esimerkit/11-laskuri.odotettu"}
```

Suorassa laskennassa erottelukyky on porttiajan käänteisluku:
sekunnin portilla yksi hertsi, oli taajuus mikä tahansa. Kilohertsin
signaalilla se on promillen luokkaa ja kymmenen hertsin signaalilla
useita prosentteja. Käänteisessä laskennassa yhden pulssin epävarmuus
koskee 10 MHz:n kellopulsseja, joten suhteellinen erottelukyky on
sekunnin mittauksella 0,1 miljoonasosaa kaikilla taajuuksilla.
Nykyaikaiset taajuuslaskurit ja mikrokontrollerien ajastimien
sieppaustoiminto (input capture) käyttävät tätä tapaa.

Erottelukyky ei tässäkään ole tarkkuutta. Laskurin *aikakanta* on
kideoskillaattori, ja tavallisen kiteen taajuus poikkeaa nimellisestä
kymmeniä miljoonasosia ja muuttuu lämpötilan ja iän mukana.
Seitsemän numeron lukemasta vain neljä tai viisi ensimmäistä on
silloin merkitseviä. Parempi aikakanta on lämpökompensoitu tai
uunissa pidetty kide tai satelliittipaikannuksen aikasignaaliin lukittu
oskillaattori.

Miljoonasosien tarkkuus muutaman euron komponentilla on poikkeuksellista.
Jännitteen tai resistanssin mittauksessa sama vaatii laboratoriolaitteen.
Siksi moni anturi muuttaa suureen taajuudeksi tai pulssinleveydeksi:
signaali kulkee häiriöisessäkin ympäristössä digitaalisena, ja
mikrokontrolleri mittaa sen ajastimella ilman AD-muunninta.

## Yleismittarin erittely

Yleismittarin virheraja ilmoitetaan kahden termin summana, esimerkiksi

$$
\pm\,(0{,}5\ \%\ \text{lukemasta} + 2\ \text{numeroa}) .
$$

Ensimmäinen termi on vahvistusvirhe, joka kasvaa lukeman mukana. Toinen
on kiinteä: "numero" tarkoittaa näytön viimeisen numeron askelta, ja
termiin sisältyvät nollavirhe, kohina ja pyöristys. Askeleen koko
riippuu mittausalueesta. Niin sanotun 3½ numeron mittarin näyttö etenee
arvoon 1999, eli alueella 2 V askel on 1 mV ja alueella 20 V 10 mV.

```{.python tiedosto="esimerkit/11-yleismittari.py" osa="erittely"}
```

Vaihtojännitteen mittauksessa on lisäksi kysymys siitä, mitä mittari
oikeastaan mittaa. Halpa mittari tasasuuntaa signaalin, mittaa sen
keskiarvon ja kertoo tuloksen vakiolla, joka pätee vain siniaallolle.
*True RMS* -mittari laskee todellisen tehollisarvon.

```{.python tiedosto="esimerkit/11-yleismittari.py" osa="tehollisarvo"}
```

```{.tuloste tiedosto="esimerkit/11-yleismittari.odotettu"}
```

Sama 1,5 V:n jännite mitataan 2 V:n alueella 0,6 %:n ja 20 V:n alueella
1,8 %:n virherajalla, koska kiinteä termi on suuremmalla alueella
kymmenkertainen. Sama käy, kun lukema on pieni osa alueesta: 0,15 V
alueella 2 V on yhtä huono. Sääntö on valita pienin alue, jolle lukema
mahtuu. Automaattinen alueenvalinta tekee tämän, mutta alueen
vaihtuminen kesken mittaussarjan muuttaa myös virherajaa ja mittarin
tuloresistanssia.

Erittelyn raja muutetaan standardiepävarmuudeksi luvun 3 tapaan
suorakaidejakaumalla, eli jaetaan luvulla $\sqrt{3}$. Rajat pätevät
tietyin ehdoin, jotka ovat datalehden pienellä präntätyssä osassa:
yleensä vuoden ajan kalibroinnista ja lämpötilassa 23 ± 5 °C. Muualla
lisätään lämpötilakertoimen mukainen osuus.

Keskiarvoa mittaava mittari näyttää kanttiaallolla 11 % liikaa ja
kapealla pulssilla kolmanneksen liian vähän. Virhe on täysin
systemaattinen eikä näy lukemien hajonnassa. Teholähteiden,
moottorinohjausten ja himmentimien aaltomuodot ovat kaukana sinistä,
joten niissä tarvitaan true RMS -mittari, ja senkin kaistanleveys ja
suurin sallittu huippukerroin pitää tarkistaa.

Yleismittari vaikuttaa mitattavaan piiriin kolmella tavalla:

- Jännitealueilla tuloresistanssi on tavallisesti 10 MΩ. Luvun 5
  kuormituslaskun mukaan megaohmin lähteestä se vie yhdeksän prosenttia.
- Virta-alueilla mittari on sarjassa piirin kanssa, ja sen sisäisen
  mittausvastuksen yli jää jännite, pienillä alueilla jopa satoja
  millivoltteja. Se on pois kuorman jännitteestä.
- Resistanssialueilla mittari syöttää piiriin virtaa ja mittaa jännitteen
  kahdella johtimella, joten mittajohtojen ja kosketusten resistanssi on
  mukana tuloksessa. Pienet resistanssit mitataan neljällä johtimella
  luvun 6 tapaan.

## Oskilloskooppi ja mittapää

Oskilloskooppi näyttää jännitteen ajan funktiona, ja sen vahvuus on
aaltomuoto ja ajoitus. Jännitemittarina se on vaatimaton: tavallisen
oskilloskoopin AD-muunnin on 8-bittinen, eli näytön korkeudelle mahtuu
256 tasoa, ja pystyvahvistuksen virheraja on muutamia prosentteja.
Kolmen numeron jännitelukema oskilloskoopin näytöllä on erottelukykyä,
ei tarkkuutta.

Oskilloskoopin tärkein tunnusluku on *kaistanleveys*: taajuus, jolla
siniaallon näytetty amplitudi on pudonnut 3 desibeliä eli 30 %.
Kaistanleveys rajoittaa myös nopeimman reunan, jonka laite voi näyttää.
Nousuajan ja kaistanleveyden yhteys on likimain

$$
t_r \approx \frac{0{,}35}{f_\text{kaista}} ,
$$

ja näytetty nousuaika on signaalin ja oskilloskoopin nousuaikojen
neliösumman juuri.

Mittapää on osa mittauspiiriä. Oskilloskoopin tulo on 1 MΩ, ja sen
rinnalla on tulon ja kaapelin kapasitanssi, yhteensä toistasataa
pikofaradia. Suora 1:1-mittapää kytkee tämän kaiken mitattavaan
solmuun. Vaimentava 10:1-mittapää lisää sarjaan 9 MΩ:n vastuksen ja sen
rinnalle pienen säädettävän kondensaattorin:

![Vaimentava 10:1-mittapää ja oskilloskoopin tulo. Vastukset jakavat
tasajännitteen ja kondensaattorit nopeat muutokset; jakosuhteet ovat
samat, kun R1·C1 = R2·C2.](kuvat/mittapaa-kytkenta.png){width=66%}

Tasajännitteellä jakosuhteen määräävät vastukset: 1/10. Nopealla
reunalla sen määräävät kondensaattorit, koska ne ovat reunan
taajuuksilla vastuksia pienempiä impedansseja. Jotta jakosuhde olisi
sama kaikilla taajuuksilla, aikavakioiden pitää olla yhtä suuret:
$R_1 C_1 = R_2 C_2$. Mittapään säätöruuvilla viritetään $C_1$ tähän
arvoon. Netlista kokeilee kolmea arvoa 1 kHz:n kanttiaallolla:

```{.spice tiedosto="esimerkit/11-mittapaa.cir"}
```

```{.python tiedosto="esimerkit/11-mittapaa.py" osa="kompensointi"}
```

```{.python tiedosto="esimerkit/11-mittapaa.py" osa="kuormitus"}
```

```{.python tiedosto="esimerkit/11-mittapaa.py" osa="nousuaika"}
```

```{.tuloste tiedosto="esimerkit/11-mittapaa.odotettu"}
```

![Sama kanttiaalto kolmella kompensointikondensaattorin arvolla
ngspicellä simuloituna. Alikompensoitu mittapää pyöristää reunan ja
ylikompensoitu tekee siihen ylityksen.](kuvat/mittapaa.png){width=88%}

Väärin kompensoitu mittapää näyttää kanttiaallon reunan 30 % liian
pienenä tai suurena, ja virhe korjautuu vasta satojen mikrosekuntien
kuluessa. Kaikki amplitudimittaukset kilohertsien yläpuolella ovat
silloin pielessä. Kompensointi tarkistetaan oskilloskoopin omasta
kanttiaaltolähdöstä aina, kun mittapää siirretään toiseen kanavaan tai
laitteeseen: reunan pitää olla suorakulmainen.

Kuormitusrivit näyttävät, miksi vaimentavaa mittapäätä käytetään,
vaikka se heikentää signaalin kymmenesosaan. Se kuormittaa mitattavaa
solmua 10 MΩ:n ja 11 pF:n impedanssilla, kun suora mittapää tuo 1 MΩ:n
ja 110 pF. Kymmenen kilo-ohmin lähteestä mitattuna kaista on
1:1-mittapäällä 145 kHz ja 10:1-mittapäällä kymmenkertainen. Mittapää
ei siis ainoastaan näytä signaalia hitaampana, vaan se hidastaa itse
piiriä mittauksen ajaksi. Nopea, suuri-impedanssinen solmu, kuten
kideoskillaattorin tulo, voi lakata toimimasta, kun siihen kosketaan
mittapäällä.

Nousuaikarivit kertovat, milloin oskilloskooppi on liian hidas. Kun
signaalin nousuaika on sama kuin laitteen oma, näyttö on 41 % liian
hidas; kolminkertaisella nousuajalla virhe on enää kuusi prosenttia.
Oskilloskoopin kaistanleveyden pitää siis olla vähintään kolmin-,
mieluiten viisinkertainen signaalin suurimpaan merkittävään taajuuteen
nähden, ja mittapään kaistanleveys lasketaan mukaan samalla
neliösummasäännöllä.

Kaksi muuta asiaa aiheuttavat eniten vääriä tuloksia ja vahinkoja:

- Mittapään maadoitusjohto on induktanssi, joka muodostaa
  tulokapasitanssin kanssa värähtelypiirin. Pitkä maajohto tekee
  nopeisiin reunoihin soivan värähtelyn, jota mitattavassa piirissä ei
  ole. Nopeat signaalit mitataan lyhyellä maadoitusjousella.
- Oskilloskoopin kanavien maat ovat yhteydessä toisiinsa ja pistorasian
  suojamaahan. Maadoitusleuka kytkee siis kohteen suojamaahan, ja
  väärään kohtaan kiinnitettynä se oikosulkee piirin. Kelluvat ja
  verkkojännitteiset kohteet mitataan differentiaalimittapäällä.

Digitaalinen oskilloskooppi on näytteistävä laite, ja luvun 10
laskostuminen koskee sitä. Kun aika-akseli asetetaan hitaaksi, laite
pienentää näytetaajuutta, ja nopea signaali voi näkyä hitaana,
uskottavan näköisenä aaltona.

## Käytännössä

- Mittaa taajuus ja aika käänteisellä laskennalla ja tarkista,
  minkä aikakannan varassa tulos on.
- Laske yleismittarin virheraja erittelystä jokaiselle lukemalle ja
  alueelle erikseen. Valitse pienin alue, jolle lukema mahtuu.
- Tarkista ennen vaihtojännitemittausta, mittaako mittari todellisen
  tehollisarvon ja riittääkö sen kaistanleveys.
- Kompensoi oskilloskoopin mittapää ennen mittausta ja käytä
  10:1-asentoa, ellei signaali ole hyvin pieni.
- Vertaa oskilloskoopin ja mittapään kaistanleveyttä signaalin
  nousuaikaan, ei sen toistotaajuuteen.
- Selvitä ennen kytkemistä, missä oskilloskoopin maa on ja mihin
  mitattavan piirin maa on yhteydessä.

## Itsearviointi

- Osaat laskea taajuusmittauksen erottelukyvyn suoralla ja käänteisellä
  laskennalla ja kertoa, miten aikakanta rajoittaa tulosta.
- Osaat laskea virherajan erittelystä "±(% lukemasta + numeroa)" ja
  muuttaa sen standardiepävarmuudeksi.
- Osaat selittää, miksi keskiarvoa mittaava mittari näyttää väärin muilla
  kuin siniaalloilla.
- Osaat selittää 10:1-mittapään toiminnan ja kompensoinnin.
- Osaat arvioida mittapään kuormituksen ja oskilloskoopin kaistanleveyden
  vaikutuksen näytettyyn signaaliin.
