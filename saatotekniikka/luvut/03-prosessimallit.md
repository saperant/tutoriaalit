# Prosessimallit ja tunnistus

Säädin suunnitellaan mallille, ja malli on aina yksinkertaistus. Hyvä
uutinen on, että säädön kannalta yllättävän moni prosessi käyttäytyy
kuin yksi kolmesta perusmallista, ja mallin parametrit saa selville
yhdellä kokeella. Tässä luvussa rakennetaan simulointikirjasto, jota
loppu tutoriaali käyttää, esitellään perusmallit ja tunnistetaan uunin
malli kohinaisesta mittauksesta.

## Simulointikirjasto

Prosessi kuvataan siirtofunktiona, jossa voi olla viive:

```{.python tiedosto="esimerkit/03-saatopiiri/saatopiiri.py" osa="malli"}
```

Simulointia varten malli muutetaan tilaesitykseksi ja diskretoidaan.
Koska säädin pitää ohjauksen vakiona näytevälin ajan, diskretointi
voidaan tehdä tarkasti matriisieksponentilla (nollannen kertaluvun
pito, taidot *Differentiaaliyhtälöt ja Laplace-muunnos* ja *Signaalit ja
järjestelmät*). Viive on jono, jonka läpi ohjaus kulkee:

```{.python tiedosto="esimerkit/03-saatopiiri/saatopiiri.py" osa="prosessi"}
```

Suljettu silmukka on silmukka myös ohjelmassa. Jokaisella askeleella
säädin saa asetusarvon ja mittauksen ja palauttaa ohjauksen, johon
lisätään kuormitushäiriö:

```{.python tiedosto="esimerkit/03-saatopiiri/saatopiiri.py" osa="simuloi"}
```

Rakenne on tarkoituksella sama kuin oikeassa laitteessa: säädin on
olio, jolla on tila ja jota kutsutaan tasavälein. Simulaatiossa
prosessin paikalla on malli, laitteessa anturi ja toimilaite.

## Kolme perusmallia

**Ensimmäinen kertaluku ja viive** on prosessiteollisuuden yleismalli:

$$G(s) = \frac{K}{Ts + 1}\,e^{-Ls}.$$

Vahvistus $K$ kertoo, kuinka paljon lähtö lopulta muuttuu ohjauksen
yksikköä kohti, aikavakio $T$ kuinka nopeasti ja viive $L$ kuinka kauan
kestää ennen kuin mitään tapahtuu. Lämpötilat, virtaukset, paineet ja
pitoisuudet noudattavat mallia usein riittävän hyvin. Suhde $L/T$
kertoo, kuinka vaikea prosessi on säätää: kun viive on aikavakion
luokkaa tai suurempi, säädöstä tulee väistämättä hidas.

**Toinen kertaluku** kuvaa prosesseja, joissa on kaksi energiavarastoa:

$$G(s) = \frac{K\omega_0^2}{s^2 + 2\zeta\omega_0 s + \omega_0^2}.$$

Kun vaimennussuhde $\zeta$ on alle yhden, vaste värähtelee: jousitettu
massa, LC-suodin, mekaaninen resonanssi. Kun $\zeta \ge 1$, malli on
kaksi peräkkäistä aikavakiota.

**Integroiva prosessi** ei asetu mihinkään, vaan lähtö kasvaa niin
kauan kuin ohjaus poikkeaa tasapainosta: säiliön pinta, kun tulo- ja
lähtövirtaus eivät riipu pinnasta, tai moottorin asema, kun ohjataan
nopeutta.

```{.python tiedosto="esimerkit/03-saatopiiri/main.py" osa="fopdt"}
```

```{.python tiedosto="esimerkit/03-saatopiiri/main.py" osa="integroiva"}
```

```{.tuloste tiedosto="esimerkit/03-saatopiiri.odotettu"}
```

![Perusmallien askelvasteet. Viiveellinen ensimmäinen kertaluku
saavuttaa 63 % loppuarvostaan hetkellä $L + T$. Toisen kertaluvun
ylitys riippuu vain vaimennussuhteesta. Integroiva prosessi ei
asetu.](kuvat/perusprosessit.png){width=100%}

Simuloidut arvot täsmäävät kaavoihin, mikä samalla testaa kirjaston:
viive, diskretointi ja ylityksen kaava
$e^{-\pi\zeta/\sqrt{1-\zeta^2}}$ antavat saman tuloksen.

## Mallin tunnistus askelkokeesta

Tavallisin tapa saada malli on **askelkoe**: prosessi ajetaan
tasapainoon, ohjausta muutetaan kerralla ja lähtö tallennetaan.
Esimerkin uunissa on todellisuudessa kaksi aikavakiota (vastus 20 s ja
uunin ilma 100 s) ja viisi sekuntia viivettä, mutta kokeen tekijä ei
tiedä sitä. Hän näkee vain kohinaisen käyrän.

```{.python tiedosto="esimerkit/03-tunnistus.py" osa="koe"}
```

Nopea käsimenetelmä lukee käyrältä kaksi pistettä. Ensimmäisen
kertaluvun viiveellinen vaste saavuttaa 28,3 % loppuarvostaan hetkellä
$L + T/3$ ja 63,2 % hetkellä $L + T$, joten näistä kahdesta ajasta
saadaan sekä aikavakio että viive:

```{.python tiedosto="esimerkit/03-tunnistus.py" osa="kaksi"}
```

Tarkempi tapa on sovittaa mallin vaste koko mittaukseen pienimmän
neliösumman menetelmällä (taito *Numeeriset menetelmät*). Kahden pisteen
tulos kelpaa alkuarvaukseksi:

```{.python tiedosto="esimerkit/03-tunnistus.py" osa="sovitus"}
```

```{.tuloste tiedosto="esimerkit/03-tunnistus.odotettu"}
```

![Askelkokeen mittaus ja siihen sovitettu ensimmäisen kertaluvun
viiveellinen malli. Pienennös näyttää alun: todellinen vaste lähtee
liikkeelle loivasti, ja malli korvaa loivan alun pidemmällä
viiveellä.](kuvat/tunnistus.png){width=74%}

Kumpikin menetelmä löytää vahvistuksen 2,0 ja noin 106 sekunnin
aikavakion. Viiveeksi tulee noin 20 sekuntia, vaikka uunin todellinen
viive on viisi: malli kuvaa lyhyemmän aikavakion viiveenä. Tämä on
tavallista ja toivottavaakin. Mallin **näennäinen viive** kokoaa yhteen
kaiken sen, mikä hidastaa vasteen alkua, ja juuri se rajoittaa säädön
nopeutta.

Loppu tutoriaali käyttää uunille kahta mallia:

```{.python tiedosto="esimerkit/03-saatopiiri/saatopiiri.py" osa="prosessit"}
```

`UUNI` on "todellinen" prosessi, jota simuloidaan. `UUNI_MALLI` on
tunnistuksen pyöristetty tulos, jonka perusteella säädin viritetään.
Ero näiden välillä on tutoriaalin mallivirhe: jokainen viritys
testataan prosessilla, joka ei ole täsmälleen se, jolle se laskettiin.

Kokeen kohina, anturin oma dynamiikka ja mittauksen suodatus vaikuttavat
tunnistuksen tarkkuuteen; ne käsitellään taidossa *Mittaustekniikka*.

## Malli fysiikasta: tasavirtamoottori

Toinen tapa saada malli on johtaa se laitteen yhtälöistä.
Tasavirtamoottorin käämille ja roottorille pätee

$$L_a \frac{di}{dt} = u - R i - k_e \omega, \qquad
J \frac{d\omega}{dt} = k_t i,$$

missä $u$ on jännite, $i$ virta ja $\omega$ kulmanopeus. Yhtälöt ovat
suoraan tilaesitys, josta SciPy laskee siirtofunktion:

```{.python tiedosto="esimerkit/03-moottori.py" osa="moottori"}
```

```{.python tiedosto="esimerkit/03-moottori.py" osa="aikavakiot"}
```

```{.tuloste tiedosto="esimerkit/03-moottori.odotettu"}
```

Moottorissa on kaksi hyvin erisuuruista aikavakiota: virta asettuu
puolessa millisekunnissa, nopeus 40 millisekunnissa. Kun navat ovat
näin kaukana toisistaan, ne voi arvioida erikseen kaavoilla $L_a/R$ ja
$RJ/(k_t k_e)$. Moottorin **asema** on nopeuden integraali, joten
asemasäädön prosessi on integroiva. Datalehden parametreista johdettu
malli kannattaa silti tarkistaa askelkokeella, koska kitka, kuorma ja
ohjainelektroniikka muuttavat lukuja.

## Käytännössä

- **Aloita askelkokeesta.** Se kertoo vahvistuksen, nopeuden ja viiveen
  suuruusluokan vartissa. Tee askel kumpaankin suuntaan ja parilla eri
  toimintapisteellä: jos tulokset eroavat, prosessi on epälineaarinen
  (luku 13).
- **Tee askeleesta riittävän suuri.** Vasteen pitää erottua kohinasta
  selvästi, mutta prosessin pitää pysyä normaalilla toiminta-alueellaan.
- **Suosi yksinkertaista mallia.** Kolmen parametrin malli, jonka
  rajat tunnetaan, on säätimen virityksessä hyödyllisempi kuin tarkka
  malli, jonka parametreista ei ole varmuutta.
- **Pidä viivettä tärkeimpänä parametrina.** Vahvistuksen ja aikavakion
  virheen takaisinkytkentä korjaa; aliarvioitu viive vie
  stabiilisuuden (luku 7).

## Itsearviointi

- Osaat tunnistaa askelvasteesta, onko prosessi ensimmäisen kertaluvun
  viiveellinen, värähtelevä vai integroiva.
- Osaat määrittää vahvistuksen, aikavakion ja viiveen askelkokeesta
  kahden pisteen menetelmällä ja sovittamalla.
- Osaat selittää, miksi mallin viive on usein pidempi kuin prosessin
  todellinen kuljetusviive.
- Osaat simuloida viiveellisen prosessin ja säätimen suljettuna
  silmukkana askel kerrallaan.
