# Digitaalinen säätö ja toteutus

Lähes jokainen säädin on nykyään ohjelma. Se lukee mittauksen
tasavälein, laskee ohjauksen ja pitää sen vakiona seuraavaan
näytteeseen. Aiemmissa luvuissa näyteväli oli niin lyhyt, ettei sitä
tarvinnut ajatella. Tässä luvussa katsotaan, mitä tapahtuu, kun se ei
ole: miten jatkuva säädin muutetaan differenssiyhtälöksi, kuinka nopeasti
pitää näytteistää ja mitä laskentaviive ja äärellinen sanapituus tekevät
säätöpiirille.

## Jatkuvasta säätimestä differenssiyhtälöksi

Digitaalisen säätimen voi suunnitella kahdella tavalla. Tässä
käytetään tavallisempaa: säädin suunnitellaan jatkuvana kuten tähän
asti ja **diskretoidaan** lopuksi. Toinen tapa on diskretoida prosessi
ja suunnitella säädin suoraan z-tasossa (taito *Signaalit ja
järjestelmät*); sitä tarvitaan, kun näyteväli on pakosta pitkä
prosessin nopeuteen nähden.

Diskretointi korvaa derivaatan erotuksella. Vaihtoehtoja on kolme, ja
kukin vastaa sijoitusta siirtofunktion muuttujan $s$ paikalle:

| Menetelmä | Sijoitus | Ominaisuus |
|:---|:---|:---|
| Etenevä Euler | $s = (z-1)/h$ | yksinkertaisin; voi tehdä stabiilista säätimestä epästabiilin |
| Takeneva Euler | $s = (z-1)/(hz)$ | aina stabiili; vaimentaa ja lisää vaihejättöä |
| Tustin | $s = 2(z-1)/(h(z+1))$ | aina stabiili; taajuusvaste säilyy parhaiten |

Tässä $h$ on näyteväli. Luvun 8 johtokompensaattorille sijoitus antaa
ensimmäisen kertaluvun differenssiyhtälön, jonka kertoimet voi laskea
käsin:

```{.python tiedosto="esimerkit/12-diskretointi.py" osa="diskretoi"}
```

```{.tuloste tiedosto="esimerkit/12-diskretointi.odotettu"}
```

Millisekunnin näytevälillä menetelmillä ei ole käytännön eroa. Viiden
millisekunnin välillä Eulerin menetelmät alkavat vääristää vaihetta:
takeneva antaa neljä astetta liian vähän johtoa, etenevä viisi liikaa.
Kahdenkymmenen millisekunnin välillä etenevän Eulerin napa on
yksikköympyrän ulkopuolella, eli säädin itse on epästabiili. Tustinin
menetelmä säilyttää vaiheen rajataajuudella kaikilla kolmella
näytevälillä.

Tustin on yleisvalinta kompensaattoreille ja suotimille. Takeneva Euler
on tavallinen PID-säätimen integraalissa ja derivaatan suotimessa,
koska se on yksinkertainen eikä tuota värähtelevää napaa lähelle
arvoa $z = -1$, kuten Tustin pitkällä näytevälillä tekee (alimman rivin
napa $-0{,}059$ on jo negatiivinen). Etenevää Euleria ei kannata käyttää
säätimen dynamiikkaan.

## Näytevälin valinta

Näytteistävä säädin pitää ohjauksen vakiona näytevälin ajan. Ohjaus on
siis keskimäärin puoli näyteväliä vanha, ja pito vaikuttaa silmukkaan
kuin viive $h/2$. Jos ohjaus lisäksi lasketaan yhden näytevälin aikana
ja viedään lähtöön vasta seuraavalla näytteellä, viivettä tulee
kokonainen näyteväli lisää. Luvun 7 mukaan viive $\tau$ vie vaihevaraa
$\omega_c\tau$ radiaania.

Kokeessa johtokompensaattori ajetaan viidellä näytevälillä. Prosessia
simuloidaan tiheällä askeleella, ja säädintä kutsutaan vain joka
näytteellä:

```{.python tiedosto="esimerkit/12-naytevali.py" osa="naytteistys"}
```

```{.python tiedosto="esimerkit/12-naytevali.py" osa="koe"}
```

```{.tuloste tiedosto="esimerkit/12-naytevali.odotettu"}
```

![Vasemmalla aseman askelvaste kolmella näytevälillä ilman
laskentaviivettä. Oikealla ohjauksen alku: pitkällä näytevälillä ohjaus
on karkea porras, joka reagoi myöhässä.](kuvat/naytevali.png){width=100%}

Arvio osuu kohdalleen: ylitys kasvaa sitä mukaa kuin laskettu vaihevara
pienenee. Kun näytteenottotaajuus on 50-kertainen rajataajuuteen nähden,
näytteistys ei juuri näy. Kymmenkertaisella taajuudella pito yksin vie
17° vaihevarasta, ja laskentaviiveen kanssa piiri on epästabiili.

Tästä seuraa käytännön sääntö: näytteenottotaajuuden pitäisi olla
20–40 kertaa rajataajuus, eli nousuaikaan pitäisi mahtua vähintään
kymmenkunta näytettä. Säännön voi rikkoa alaspäin, jos pidon ja
laskennan viive otetaan mukaan suunnitteluun, mutta ei ilmaiseksi.
Ylärajaakin on: hyvin lyhyt näyteväli tekee differenssiyhtälön
kertoimista lähes samoja ja lisää pyöristysvirheiden vaikutusta, eikä
nopeampi näytteistys paranna säätöä enää, kun muut viiveet hallitsevat.

Näytteistys laskostaa näytteenottotaajuuden puolikasta korkeammat
taajuudet säätimen kaistalle. Mittauksen eteen tarvitaan siksi
analoginen laskostumisenestosuodin (taidot *Signaalit ja järjestelmät*
ja *Mittaustekniikka*), ja suotimen vaihejättö kuuluu silmukkaan
siinä missä muutkin viiveet.

## Säädin ohjelmana

Luvun 6 PID-luokka on jo digitaalinen säädin: integraali on summa,
derivaatan suodin on diskretoitu takenevalla Eulerilla, ja metodia
kutsutaan kerran näytevälissä. Oikeassa laitteessa sen ympärille
tarvitaan runko:

```{.dot otsikko="Säätimen yksi kierros. Kierros käynnistyy ajastimesta tasavälein."}
digraph {
  rankdir=LR;
  ajastin [label="ajastin\n(näyteväli h)", shape=plaintext, style=""];
  lue [label="lue mittaus"];
  tarkista [label="tarkista\nmittaus"];
  laske [label="laske ohjaus"];
  kirjoita [label="kirjoita\nohjaus"];
  paivita [label="päivitä tila,\nkirjaa loki"];
  ajastin -> lue; lue -> tarkista; tarkista -> laske; laske -> kirjoita;
  kirjoita -> paivita;
}
```

Rungossa on muutama asia, jotka ratkaisevat, toimiiko säädin.

- **Näyteväli tulee ajastimesta, ei silmukan kestosta.** Säädin, jota
  kutsutaan pääsilmukasta "niin usein kuin ehditään", saa vaihtelevan
  näytevälin, ja integraali ja derivaatta ovat väärin. Ajastinkeskeytys
  tai jaksollinen tehtävä (taidot *Mikrokontrollerit ja
  bare-metal-ohjelmointi* ja *Reaaliaikakäyttöjärjestelmät*) takaa
  tasaisen välin. Myös näytteenoton ajoituksen heilunta, jitter,
  toimii silmukassa kohinana.
- **Viive mittauksesta ohjaukseen pidetään lyhyenä ja vakiona.** Ohjaus
  kirjoitetaan heti, kun se on laskettu, ja kaikki muu – tilan päivitys,
  lokit, tiedonsiirto – tehdään sen jälkeen.
- **Mittaus tarkistetaan ennen käyttöä.** Katkennut anturi näyttää
  usein ääriarvoa, johon säädin vastaa täydellä ohjauksella. Rungon
  pitää tunnistaa mahdoton mittaus ja siirtyä turvalliseen tilaan.
- **Säätimellä on tilat ja siirtymät niiden välillä:** pysäytetty,
  käsiajo, automaatti, vika. Luvun 6 seuranta hoitaa siirtymät ilman
  hyppäyksiä.

## Kiinteä pilkku ja kvantisointi

Pienessä mikrokontrollerissa ei välttämättä ole liukulukuyksikköä, ja
säädin lasketaan kokonaisluvuilla (taito *Lukujen esitys ja kiinteän
pilkun aritmetiikka*). Mittaus on AD-muuntimen askelia ja ohjaus
PWM-askelia, ja kertoimet skaalataan kahden potenssilla. Kaksi virhettä
on tavallista, ja kumpikin koskee integraalia, koska sen kerroin
$K_p h/T_i$ on pieni.

```{.python tiedosto="esimerkit/12-kiintea.py" osa="kokonaisluku"}
```

```{.tuloste tiedosto="esimerkit/12-kiintea.odotettu"}
```

Neljällä murtobitillä integraalin kerroin pyöristyy nollaksi. Säädin
on huomaamatta muuttunut P-säätimeksi, ja lämpötila jää 28 astetta
asetusarvosta. Kahdeksan bittiä riittää tässä, kuusitoista antaa
tarkemman kertoimen. Viimeinen rivi on toinen virhe: kerroin on tarkka,
mutta jokainen integraalin lisäys katkaistaan kokonaisiksi PWM-askeliksi.
Pienellä erosuureella lisäys on alle yhden askeleen ja katkeaa nollaksi,
joten integraali pysähtyy ennen kuin virhe on poistunut, tässä kahden
asteen päähän. Korjaus on pitää integraattorissa enemmän bittejä kuin
lähdössä ja katkaista vasta lopputulos.

Samaan perheeseen kuuluu mittauksen kvantisointi. Jos AD-muuntimen
askel on suuri, derivaatta näkee jokaisen askeleen hyppäyksenä, ja
integraali voi jäädä heiluttamaan lähtöä kahden askeleen välillä.
Korkean kertaluvun kompensaattorit ovat lisäksi herkkiä kertoimien
pyöristykselle samalla tavalla kuin IIR-suotimet, ja lääke on sama:
toteutus toisen kertaluvun lohkoina (taito *Digitaalinen
signaalinkäsittely*).

## Käytännössä

- **Valitse näyteväli rajataajuudesta:** näytteenottotaajuus 20–40
  kertaa rajataajuus. Laske pidon ja laskennan viive mukaan varoihin.
- **Diskretoi Tustinilla tai takenevalla Eulerilla.** Tarkista
  diskreetin säätimen navat, jos näyteväli on pitkä.
- **Aja säädin ajastimesta ja mittaa todellinen jakso.** Kirjaa
  kierroksen kesto ja jakson heilunta; ylivuotanut kierros on vika,
  joka pitää huomata.
- **Testaa säädinkoodi simuloitua prosessia vasten.** Sama luokka, joka
  ajetaan laitteessa, voidaan ajaa testissä mallin kanssa, kuten tämän
  tutoriaalin esimerkeissä. Näin kyllästys, käynnistys ja vikatilat
  tulevat testatuiksi ennen laitetta.
- **Kiinteällä pilkulla tarkista pienin kerroin ja integraattorin
  resoluutio.** Laske, mikä on pienin erosuure, joka vielä muuttaa
  integraalia.

## Itsearviointi

- Osaat diskretoida ensimmäisen kertaluvun säätimen Eulerin ja Tustinin
  menetelmillä ja kertoa menetelmien erot.
- Osaat arvioida näytevälin ja laskentaviiveen vaikutuksen vaihevaraan
  ja valita näytevälin sen perusteella.
- Osaat kuvata säädinohjelman rungon ja perustella, miksi näyteväli
  otetaan ajastimesta.
- Osaat tunnistaa kiinteän pilkun PI-säätimen tavallisimmat virheet.
