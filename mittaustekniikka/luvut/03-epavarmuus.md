# Mittausepävarmuus

Johdannon uunimittaus antoi tuloksen, jonka hajonta oli pieni ja virhe
suuri. Tässä luvussa sama mittaus tehdään nelijohdinkytkennällä, jolloin
johdinresistanssi ei enää vaikuta, ja tulokselle lasketaan epävarmuus,
jossa ovat mukana kaikki tunnetut virhelähteet. Menetelmä on
kansainvälisen GUM-oppaan (*Guide to the Expression of Uncertainty in
Measurement*) mukainen, ja se on sama mittasipa lämpötilaa, massaa tai
jännitettä.

Menetelmässä on neljä vaihetta:

1. Kirjoitetaan *mittausmalli*: kaava, jolla tulos lasketaan
   tulosuureista.
2. Arvioidaan jokaisen tulosuureen *standardiepävarmuus* eli epävarmuus
   keskihajontana ilmaistuna.
3. Yhdistetään epävarmuudet tuloksen epävarmuudeksi herkkyyskertoimien
   avulla.
4. Kerrotaan yhdistetty epävarmuus kattavuuskertoimella ja ilmoitetaan
   tulos.

## Mittausmalli

Lämpötila lasketaan anturin resistanssista ja resistanssi jännitteestä
ja virrasta. Malliin kirjoitetaan näkyviin myös ne suureet, joiden
arvio on nolla mutta joissa on epävarmuutta: jännitemittarin suhteellinen
virhe $g$ ja anturiyksilön poikkeama standardin käyrästä. Anturin
itselämpeneminen on korjaus, jolla on sekä arvo että epävarmuus.

$$
t = f_\text{Pt100}\!\left(\frac{U\,(1 + g)}{I}\right)
    + \delta_\text{anturi} - \delta_\text{itse}
$$

```{.python tiedosto="esimerkit/uunimittaus.py" osa="malli"}
```

Funktio `pt100_lampotila` on anturin käänteinen ominaiskäyrä, johon
palataan luvussa 5. Malli ottaa tulosuureet taulukkoina, jotta sama
funktio kelpaa sekä tämän luvun herkkyyskertoimille että seuraavan luvun
Monte Carlo -simuloinnille.

Mallin laatiminen on epävarmuuslaskennan tärkein vaihe. Virhelähde, jota
ei ole mallissa, ei ole myöskään tuloksessa. Johdannon kaksijohdinmittauksen
malli olisi ollut puutteellinen ilman johdinresistanssin termiä, vaikka
kaikki muu olisi laskettu oikein.

## Tyypin A arviointi: toistetut lukemat

Epävarmuus, joka arvioidaan tilastollisesti lukemasarjasta, on *tyyppiä
A*. Lukemien keskiarvo on tulosuureen arvio, ja keskiarvon keskihajonta
$s/\sqrt{n}$ on sen standardiepävarmuus. Kaava on tuttu taidosta
*Todennäköisyys ja tilastot*.

```{.python tiedosto="esimerkit/uunimittaus.py" osa="lukemat"}
```

```{.python tiedosto="esimerkit/03-tyyppi-a.py" osa="tyyppi_a"}
```

Pienellä otoksella myös hajonnan arvio $s$ on epävarma, ja se otetaan
huomioon Studentin t-jakaumalla: 95 %:n väliin tarvitaan suurempi
kerroin kuin normaalijakauman 1,96.

```{.python tiedosto="esimerkit/03-tyyppi-a.py" osa="studentin_t"}
```

```{.tuloste tiedosto="esimerkit/03-tyyppi-a.odotettu"}
```

Yhden lukeman hajonta on 17 µV, mutta 20 lukeman keskiarvon epävarmuus
vain 3,9 µV. Kerroin lähestyy arvoa 1,96 hitaasti: kolmella lukemalla se
on yli kaksinkertainen. Jos tulos nojaa pääosin muutamaan toistoon, tämä
pitää ottaa huomioon; luvun lopussa näytetään miten.

Kaava $s/\sqrt{n}$ olettaa, että lukemat ovat toisistaan riippumattomia.
Jos lukemat otetaan nopeammin kuin häiriö vaihtelee tai suure ryömii
mittauksen aikana, peräkkäiset lukemat muistuttavat toisiaan ja
keskiarvon todellinen epävarmuus on kaavan antamaa suurempi. Luku 12
näyttää, miten ryömintä tunnistetaan sarjasta.

## Tyypin B arviointi: kaikki muu tieto

Useimmille tulosuureille ei ole lukemasarjaa. Mittausvirran arvo on
virtalähteen datalehdestä, mittarin virheraja valmistajan erittelystä
ja anturin poikkeama standardin toleranssiluokasta. Näistä tiedoista
arvioitu epävarmuus on *tyyppiä B*. Tyyppi kertoo vain arviointitavan;
laskennassa A ja B ovat samanarvoisia.

Tyypin B arvio vaatii oletuksen jakaumasta, koska datalehti antaa
yleensä vain rajat:

| Tieto | Jakauma | Standardiepävarmuus |
|--------------------------------------|----------------------|----------------------|
| rajat $\pm a$, ei muuta tietoa | suorakaide | $a/\sqrt{3}$ |
| rajat $\pm a$, arvot kasautuvat keskelle | kolmio | $a/\sqrt{6}$ |
| kalibrointitodistus: $U$, $k = 2$ | normaali | $U/2$ |
| näytön askel $q$ | suorakaide, $\pm q/2$ | $q/\sqrt{12}$ |
| toistokokeen keskihajonta $s$ | normaali | $s$ |

Suorakaidejakauma on varovainen oletus: jos tiedetään vain, että arvo on
rajojen sisällä, jokainen arvo on yhtä uskottava. Näytön askeleen kaava
on sama kuin kvantisointivirheen, joka johdetaan taidossa
*Todennäköisyys ja tilastot*.

```{.python tiedosto="esimerkit/epavarmuus.py" osa="jakaumat"}
```

Tulosuure kuvataan pienellä tietorakenteella, jossa on nimi, arvio,
standardiepävarmuus ja jakauman muoto. Muotoa tarvitaan vasta luvun 4
simuloinnissa.

```{.python tiedosto="esimerkit/epavarmuus.py" osa="suure"}
```

Uunimittauksen viisi tulosuuretta ovat:

```{.python tiedosto="esimerkit/uunimittaus.py" osa="suureet"}
```

Jännite on ainoa tyypin A suure. Mittarin virheraja on 0,02 %
lukemasta, virtalähteen 0,05 % ja anturi on toleranssiluokkaa A, jonka
sallima poikkeama 150 °C:ssa on 0,45 °C. Itselämpenemisen arvioksi on
otettu 0,03 °C ja sen epävarmuudeksi yhtä paljon, koska lämmönsiirto
anturista ympäristöön tunnetaan huonosti.

## Herkkyyskertoimet ja yhdistäminen

Tulosuureen epävarmuus vaikuttaa tulokseen sitä enemmän, mitä jyrkemmin
tulos riippuu siitä. Riippuvuuden mitta on *herkkyyskerroin*, mallin
osittaisderivaatta $c_i = \partial f / \partial x_i$. Kun tulosuureet
ovat toisistaan riippumattomia, tuloksen *yhdistetty
standardiepävarmuus* on osuuksien neliöllinen summa:

$$
u_c^2(y) = \sum_{i=1}^{n} \bigl(c_i\, u(x_i)\bigr)^2 .
$$

Tämä on *epävarmuuden kasautumislaki*. Se seuraa mallin lineaarisesta
likiarvosta tulosuureiden arvioiden ympärillä, ja varianssien
yhteenlaskusääntö on tuttu taidosta *Todennäköisyys ja tilastot*.
Kahdesta erikoistapauksesta on hyötyä päässälaskussa:

- Summassa ja erotuksessa yhdistetään absoluuttiset epävarmuudet
  neliöllisesti: $u^2(a \pm b) = u^2(a) + u^2(b)$.
- Tulossa ja osamäärässä yhdistetään suhteelliset epävarmuudet
  neliöllisesti: $(u(y)/y)^2 = (u(a)/a)^2 + (u(b)/b)^2$.

Neliöllisen summan seuraus on, että suurin osuus hallitsee. Jos yksi
osuus on kolmasosa suurimmasta, se kasvattaa tulosta vain viisi
prosenttia.

Derivaattoja ei tarvitse johtaa käsin. Funktio `herkkyydet` laskee ne
numeerisesti keskeisdifferenssillä, ja `yhdista` palauttaa tuloksen,
yhdistetyn epävarmuuden ja jokaisen suureen osuuden:

```{.python tiedosto="esimerkit/epavarmuus.py" osa="yhdista"}
```

Differenssin askel on kymmenesosa suureen epävarmuudesta, jolloin
derivaatta kuvaa mallin käytöstä juuri sillä alueella, jolla suure voi
vaihdella.

## Epävarmuusbudjetti

Tulosuureet, niiden epävarmuudet ja osuudet kootaan taulukkoon, jota
kutsutaan *epävarmuusbudjetiksi*:

```{.python tiedosto="esimerkit/epavarmuus.py" osa="budjetti"}
```

```{.python tiedosto="esimerkit/03-budjetti.py" osa="budjetti"}
```

```{.tuloste tiedosto="esimerkit/03-budjetti.odotettu"}
```

![Uunimittauksen epävarmuusbudjetti. Palkit ovat osuuksia $c_i u_i$
asteina; prosentit ovat osuuksia varianssista. Anturin toleranssi
hallitsee.](kuvat/budjetti.png){width=85%}

Budjetti kertoo enemmän kuin lopputulos. Anturin toleranssi tuottaa
79 % varianssista ja virtalähde 17 %. Lukemien kohina, jonka pienentämiseen
otettiin 20 lukeman sarja, on tuhannesosa kokonaisuudesta: yksi lukema
olisi riittänyt. Jos tulosta halutaan parantaa, ainoa järkevä toimenpide
on anturin kalibrointi, jolloin luokan A toleranssin tilalle tulee
kalibroinnin epävarmuus. Parempi jännitemittari ei auttaisi lainkaan.

Tämä on budjetin varsinainen käyttö suunnittelussa: se näyttää, mihin
raha ja työ kannattaa kohdistaa, ja estää parantamasta sitä, mikä on
jo riittävän hyvää.

## Laajennettu epävarmuus ja kattavuuskerroin

Yhdistetty standardiepävarmuus vastaa yhtä keskihajontaa, ja
normaalijakaumassa yhden keskihajonnan väli kattaa vain 68 % arvoista.
Käytännön tuloksissa halutaan väli, jonka sisällä todellinen arvo on
suurella todennäköisyydellä. Siksi ilmoitetaan *laajennettu epävarmuus*

$$
U = k\, u_c ,
$$

jossa $k$ on *kattavuuskerroin*. Vakiintunut valinta on $k = 2$, joka
normaalijakaumalla vastaa noin 95 %:n kattavuutta. Tulos on siis
$t = (150{,}00 \pm 0{,}58)$ °C, $k = 2$. Lukijan pitää aina saada tietää
kerroin, sillä luku 0,58 voi yhtä hyvin olla yksi tai kolme
keskihajontaa, ellei sitä kerrota.

Kerroin 2 edellyttää, että tulos on likimain normaalijakautunut ja että
epävarmuudet tunnetaan hyvin. Kun useita samansuuruisia osuuksia
yhdistetään, keskeinen raja-arvolause tekee tuloksesta normaalin. Kaksi
tilannetta vaatii lisähuomiota:

- Jos tulosta hallitsee muutaman lukeman tyypin A arvio, käytetään
  t-jakauman kerrointa. Vapausasteet lasketaan Welchin ja
  Satterthwaiten kaavalla
  $\nu_\text{eff} = u_c^4 / \sum_i \bigl((c_i u_i)^4/\nu_i\bigr)$,
  jossa tyypin A suureen $\nu_i = n - 1$ ja tyypin B suureille
  $\nu_i$ on yleensä ääretön.
- Jos tulosta hallitsee yksi suorakaidejakautunut suure, kuten tässä,
  jakauma on normaalia tylpempi ja $k = 2$ kattaa enemmän kuin 95 %.
  Seuraava luku laskee, kuinka paljon.

```{.python tiedosto="esimerkit/03-budjetti.py" osa="vapausasteet"}
```

Uunimittauksessa teholliset vapausasteet ovat miljoonia, koska
lukemasarjan osuus on mitätön. Kerroin 2 on turvallinen.

## Käytännössä

- Aloita mallista ja listaa kaikki, mikä voi vaikuttaa tulokseen:
  anturi, kytkentä, mittalaite, ympäristö, laskenta ja mittaussuureen
  määrittely. Karsi vasta, kun olet arvioinut suuruusluokan.
- Karkea budjetti on parempi kuin ei budjettia. Suuruusluokka-arvio
  jokaiselle riville paljastaa hallitsevan osuuden, ja vain se kannattaa
  selvittää huolella.
- Datalehden rajat ovat lähes aina suorakaidejakauman $\pm a$. Tarkista,
  missä lämpötila-alueessa ja kuinka pitkään kalibroinnista ne pätevät.
- Älä laske lukemien hajontaa kahteen kertaan. Jos mittarin erittely jo
  sisältää kohinan, toistokokeen hajonta ei ole uusi virhelähde.
- Tallenna budjetti tuloksen mukana. Sama taulukko kelpaa perusteluksi,
  kun joku kysyy, miksi tulokseen voi luottaa.

## Itsearviointi

- Osaat kirjoittaa mittausmallin ja tunnistaa sen tulosuureet.
- Osaat arvioida standardiepävarmuuden lukemasarjasta (tyyppi A) ja
  datalehden rajoista tai kalibrointitodistuksesta (tyyppi B).
- Osaat yhdistää epävarmuudet herkkyyskertoimilla ja laatia
  epävarmuusbudjetin.
- Osaat päätellä budjetista, mitä mittauksessa kannattaa parantaa.
- Osaat ilmoittaa laajennetun epävarmuuden kattavuuskertoimineen ja
  kertoa, milloin $k = 2$ ei vastaa 95 %:a.
