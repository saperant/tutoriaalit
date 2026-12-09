# Johdanto {.runko-johdanto}

Mittaus on kohta, jossa ohjelma kohtaa fyysisen maailman. Lämpötilan
säädin, vaaka, akun varaustilan arvio ja tuotantolinjan laadunvalvonta
perustuvat kaikki lukuun, jonka anturi, elektroniikka ja ohjelma ovat
yhdessä tuottaneet. Luku näyttää näytöllä aina yhtä varmalta, oli se
oikein tai ei. Mittaustekniikka on taito tietää, kuinka paljon lukuun
voi luottaa, ja rakentaa mittaus niin, että luottamus riittää
käyttötarkoitukseen.

Tämä tutoriaali käsittelee mittausta mittaajan ja mittausjärjestelmän
suunnittelijan näkökulmasta:

- mitä mittaustulos on: suure, yksikkö, jäljitettävyys ja epävarmuus
- mittausepävarmuuden arviointi ja ilmoittaminen kansainvälisen
  GUM-oppaan mukaan sekä kaavalla että Monte Carlo -simuloinnilla
- anturit: ominaiskäyrä, herkkyys, epälineaarisuus ja tavallisimmat
  virhelähteet
- mittausketju: silta, johdotus, vahvistus, suodatus ja AD-muunnos
- kalibrointi ja linearisointi
- häiriöt, maadoitus ja suojaus
- dynaaminen mittaus, ajan ja taajuuden mittaus sekä mittalaitteiden
  erittelyjen lukeminen
- datankeruu, tulosten esittäminen ja mittauspöytäkirja.

Yhtään laitetta ei tarvita. Mittaukset simuloidaan: anturin käyttäytyminen
lasketaan standardien kaavoista, mittausketjun piirit simuloidaan
ngspicellä ja kohina arvotaan satunnaislukugeneraattorista kiinteällä
siemenluvulla. Simuloinnissa on mittausopin kannalta yksi suuri etu:
todellinen arvo tunnetaan, joten jokaisen menetelmän virhe voidaan
laskea. Oikeassa mittauksessa todellista arvoa ei tiedetä koskaan, ja
juuri siksi tarvitaan epävarmuuden käsite.

## Ensimmäinen mittaus: uunin lämpötila

Uunin lämpötila mitataan platinavastusanturilla Pt100, jonka resistanssi
on 100 Ω lämpötilassa 0 °C ja kasvaa lämpötilan mukana. Anturin läpi
ajetaan 1 mA:n virta ja sen yli oleva jännite mitataan. Ohjelma
simuloi mittauksen: jännitteeseen lisätään mittarin kohina, ja
jännitteestä lasketaan resistanssi ja siitä lämpötila.

```{.python tiedosto="esimerkit/01-lampotila.py" osa="mittaus"}
```

Otetaan ensin yksi lukema ja sitten 20 lukeman sarja:

```{.python tiedosto="esimerkit/01-lampotila.py" osa="tulos"}
```

```{.tuloste tiedosto="esimerkit/01-lampotila.odotettu"}
```

Lukemat ovat keskenään hyvin yhtäpitäviä: keskihajonta on vain neljä
sadasosa-astetta. Silti tulos on 1,3 °C pielessä. Syy on ohjelman alussa:
anturi on kytketty kahdella johtimella, ja johtimien 0,5 Ω:n resistanssi
tulee mitatuksi anturin resistanssin mukana. Mittaaja, joka katsoo vain
lukemien hajontaa, päättelee mittauksen olevan sadasosien tarkkuinen.

Esimerkissä on koko tutoriaalin asetelma pienoiskoossa:

- Lukemien toistuvuus ei kerro, onko tulos oikea. Satunnainen vaihtelu
  näkyy toistoissa, systemaattinen virhe ei.
- Systemaattiset virheet löytyvät vain tuntemalla mittausketjun:
  anturin, johdotuksen, elektroniikan ja laskennan.
- Rehellinen tulos sisältää arvion kaikista virhelähteistä, myös
  niistä, jotka eivät näy lukemissa.

Luvussa 3 samalle mittaukselle laaditaan epävarmuusbudjetti, ja luvussa
6 johdinresistanssi poistetaan nelijohdinkytkennällä.

## Mittausketju

Mittaus on harvoin yksi laite. Anturi muuttaa mitattavan suureen
sähköiseksi, signaalia muokataan, AD-muunnin tekee siitä luvun ja
ohjelma laskee luvusta tuloksen. Jokainen lohko lisää oman virheensä,
ja häiriöt pyrkivät mukaan jokaisessa välissä.

```{.dot otsikko="Mittausketju. Suluissa luku, jossa lohkoa käsitellään. Häiriöt (luku 9) kytkeytyvät ketjun alkupäähän, ja kalibrointi (luku 8) vertaa koko ketjun tulosta tunnettuun arvoon."}
digraph {
  rankdir=LR;
  nodesep=0.3; ranksep=0.35;
  suure [shape=plaintext, style="", label="mitattava\nsuure"];
  anturi [label="anturi\n(5)"];
  muokkaus [label="silta,\nvahvistus,\nsuodatus\n(6, 7)"];
  ad [label="AD-\nmuunnin\n(7)"];
  laskenta [label="laskenta,\nlinearisointi\n(8)"];
  tulos [shape=plaintext, style="", label="arvo ja\nepävarmuus\n(2–4)"];
  suure -> anturi -> muokkaus -> ad -> laskenta -> tulos;
}
```

Ketjua luetaan tässä tutoriaalissa kahteen suuntaan. Suunnittelija
kulkee vasemmalta oikealle: mikä anturi, millainen kytkentä, kuinka
monta bittiä. Mittaaja kulkee oikealta vasemmalle: kun tulos on tämä,
mitä kaikkea sen takana on ja kuinka suuri osa epävarmuudesta tulee
mistäkin lohkosta.

## Työkalut

Laskut tehdään Pythonilla, NumPylla ja SciPylla. Mittausketjun piirit
simuloidaan ngspicellä samalla tavalla kuin taidossa *Elektroniikan
perusteet ja SPICE*: piiri kirjoitetaan netlistana `.cir`-tiedostoon,
apumoduuli `spice.py` ajaa ngspicen eräajona ja poimii tulokset, ja
funktio `vertaa` tulostaa simuloidun ja kaavasta lasketun arvon
rinnakkain:

```{.python tiedosto="esimerkit/spice.py" osa="vertaa"}
```

Jos arvot eroavat yli sallitun rajan, esimerkki päättyy virheeseen.
Näin jokainen kaava tulee tarkistetuksi riippumattomalla laskulla.

Esimerkeillä on kolme muuta yhteistä moduulia. `epavarmuus.py` sisältää
epävarmuuslaskennan työkalut (luvut 3 ja 4), `anturit.py` anturien
ominaiskäyrät (luku 5) ja `uunimittaus.py` tämän luvun uunimittauksen
mallin nelijohdinkytkennällä, jota luvut 3 ja 4 käyttävät. Luvussa 8
kalibroitava paineanturi on moduulissa `paineanturi.py`.

Kehityskontissa on valmiina ngspice ja Pythonin kirjastot. Esimerkit
ajetaan esimerkkihakemistossa komennolla `python3 01-lampotila.py`, ja
kaikki tarkistukset ajaa paketin juuressa `make testaa`. Ohjelmien
tulosteissa ja netlistoissa yksiköt kirjoitetaan ASCII-merkein: `u` on
mikro (µ) ja `ohm` ohmi (Ω).

## Esitiedot ja rajaus

Esitietoina ovat taidot *Elektroniikan perusteet ja SPICE* ja
*Todennäköisyys ja tilastot*. Edellisestä tarvitaan jännitteenjako,
Théveninin vastine, komponenttien toleranssit ja ngspicen peruskäyttö.
Jälkimmäisestä tarvitaan jakaumat, keskiarvon keskihajonta,
luottamusvälit, kohina ja signaali-kohinasuhde, kvantisointivirhe ja
lineaarinen regressio. Näitä ei johdeta uudelleen; tässä niitä käytetään
mittauksen arviointiin.

Muualla käsitellään:

- operaatiovahvistinkytkennät, instrumentointivahvistimen rakenne,
  aktiiviset suodattimet, AD-muuntimien toimintaperiaatteet ja
  kohinabudjetti: taito *Analogiaelektroniikka*
- näytteenotto, laskostuminen ja spektri teoriana: taidot *Signaalit ja
  järjestelmät* ja *Digitaalinen signaalinkäsittely*
- AD-muuntimen ohjaus ajastimella ja anturiväylät (I2C, SPI): taidot
  *Mikrokontrollerit ja bare-metal-ohjelmointi* ja *Oheislaiteväylät*
- pienimmän neliösumman menetelmä numeerisena tehtävänä: taito
  *Numeeriset menetelmät*
- takaisinkytkentä, PID-säätö ja stabiilisuus: taito *Säätötekniikka*.
  Mittaus on säätöpiirin takaisinkytkentä, ja sen viive ja kohina
  rajoittavat säädön suorituskykyä; tässä tutoriaalissa mittausta
  tarkastellaan omana tehtävänään.

Lakisääteinen metrologia (kaupankäynnin mittarit ja niiden
varmennukset), laboratorion laatujärjestelmät ja akkreditointi sekä
yksittäisten suureiden erikoistekniikat (esimerkiksi virtaus-, pinta- ja
kaasuanalyysit) jäävät tämän tutoriaalin ulkopuolelle. Epävarmuuden
laskennassa noudatetaan GUM-oppaan periaatteita, mutta opasta ei käydä
läpi kohta kohdalta.

## Tutoriaalin rakenne

Luku 2 määrittelee käsitteet: suure, yksikkö, jäljitettävyys ja se, mitä
eri "tarkkuudet" tarkoittavat. Luvut 3 ja 4 käsittelevät
mittausepävarmuuden: ensin budjetin laatimisen herkkyyskertoimilla,
sitten Monte Carlo -simuloinnin ja tapaukset, joissa kaava ei riitä.
Luku 5 esittelee anturit ja niiden virhelähteet. Luvut 6 ja 7 kulkevat
mittausketjun läpi anturilta AD-muuntimelle, ja luku 8 käsittelee
kalibroinnin ja linearisoinnin. Luku 9 käsittelee häiriöt ja niiden
torjunnan, luku 10 muuttuvan suureen mittaamisen ja luku 11 ajan ja
taajuuden mittauksen sekä yleismittarin ja oskilloskoopin erittelyt.
Luku 12 kokoaa datankeruun ja tulosten esittämisen käytännöt, ja luku 13
tiivistää nyrkkisäännöt.
