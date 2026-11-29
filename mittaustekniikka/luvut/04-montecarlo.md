# Monte Carlo ja kasautumislain rajat

Edellisen luvun kasautumislaki tekee kaksi oletusta: malli on
tulosuureiden epävarmuuksien alueella likimain lineaarinen, ja tuloksen
jakauma on likimain normaali. Kumpikin pätee useimmissa mittauksissa,
mutta ei kaikissa. GUM-oppaan täydennysosa kuvaa toisen tavan, joka ei
tarvitse oletuksia: tulosuureille arvotaan arvoja niiden jakaumista,
malli lasketaan jokaisella arvojoukolla ja tuloksen jakauma katsotaan
suoraan. Tässä luvussa menetelmät lasketaan rinnakkain, etsitään
tapaus, jossa kaava pettää, ja käsitellään tulosuureiden keskinäinen
riippuvuus, jonka kumpikin menetelmä vaatii mallintamaan oikein.

## Jakaumien eteneminen simuloimalla

Monte Carlo -menetelmä on muutama rivi koodia. Jokaiselle tulosuureelle
arvotaan $n$ arvoa sen jakaumasta, ja malli lasketaan kaikille kerralla
NumPyn taulukkolaskennalla:

```{.python tiedosto="esimerkit/epavarmuus.py" osa="montecarlo"}
```

Suorakaidejakauman puolileveys saadaan standardiepävarmuudesta
kertomalla luvulla $\sqrt{3}$, eli luvun 3 muunnos toiseen suuntaan.
Tuloksena on $n$ arvoa mittaustulokselle. Niiden keskihajonta on
yhdistetty standardiepävarmuus, ja 95 %:n kattavuusväli luetaan suoraan
2,5 ja 97,5 prosentin kohdilta.

Uunimittaus lasketaan molemmilla menetelmillä:

```{.python tiedosto="esimerkit/04-montecarlo.py" osa="vertailu"}
```

```{.tuloste tiedosto="esimerkit/04-montecarlo.odotettu"}
```

![Uunimittauksen tulos 400 000 arvonnalla. Jakauma on tylppä, koska
sitä hallitsee anturin suorakaidejakautunut toleranssi. Käyrä on
normaalijakauma samalla keskihajonnalla; katkoviivat ovat $\pm 2 u_c$
ja pisteviivat simuloitu 95 %:n väli.](kuvat/montecarlo.png){width=88%}

Standardiepävarmuudet ovat samat kolmen numeron tarkkuudella, joten
kasautumislaki toimii: malli on tällä alueella käytännössä lineaarinen.
Ero on jakauman muodossa. Tulosta hallitsee yksi suorakaidejakauma,
joten jakaumassa on leveä tasainen huippu ja jyrkät reunat. Väli
$\pm 2 u_c$ kattaa 97,7 % arvoista eikä 95 %:a, ja todellinen 95 %:n
kattavuuskerroin on 1,83. Kaavan tulos on siis hieman varovainen.
Ääritapauksessa, jossa suorakaidejakauma on ainoa virhelähde, kerroin
olisi 1,65.

Käytännössä ero on harvoin merkittävä, ja $k = 2$ ilmoitetaan silti.
Simulointi on hyödyllinen tarkistus: jos kaava ja Monte Carlo antavat
saman tuloksen, kaavan oletukset pätevät. Jos ne eroavat, simuloinnin
tulos on oikea ja kaavan oletukset eivät päde.

Arvontojen määrä ratkaisee simuloinnin oman tarkkuuden. Keskihajonnan
arvio tarkentuu suhteessa $1/\sqrt{2n}$, joten 400 000 arvontaa antaa
epävarmuuden noin 0,1 %:n tarkkuudella. Siemenluku kiinnitetään, jotta
tulos on toistettavissa.

## Kun kaava pettää

Vaihtosignaalin amplitudi lasketaan usein kahdesta kohtisuorasta
komponentista: $A = \sqrt{x^2 + y^2}$. Näin tekee esimerkiksi luvun 9
lukittu vahvistin ja jokainen FFT-pohjainen tasomittaus. Kummassakin
komponentissa on kohinaa, jonka keskihajonta on 1 mV.

```{.python tiedosto="esimerkit/04-epalineaarinen.py" osa="amplitudi"}
```

```{.tuloste tiedosto="esimerkit/04-epalineaarinen.odotettu"}
```

![Lasketun amplitudin jakauma, kun todellinen amplitudi on 3, 1 ja 0
mV ja komponenttien kohina 1 mV. Katkoviiva on todellinen arvo ja
yhtenäinen viiva simuloitu keskiarvo. Pienillä amplitudeilla jakauma on
vino ja sen keskiarvo liian suuri.](kuvat/epalineaarinen.png){width=95%}

Kun signaali on kymmenkertainen kohinaan nähden, menetelmät ovat yhtä
mieltä. Kun signaali pienenee, simuloitu keskiarvo alkaa poiketa
todellisesta: amplitudi ei voi olla negatiivinen, joten kohina kasvattaa
sitä aina. Nollasignaalilla kaava väittää tulokseksi nollan ja
epävarmuudeksi nollan, koska funktion osittaisderivaatat ovat
origossa nollia. Simulointi kertoo totuuden: keskiarvo on 1,25 mV ja
hajonta 0,65 mV. Pelkästä kohinasta syntyy näennäinen signaali. Arvot
vastaavat Rayleigh'n jakaumaa, jonka odotusarvo on
$\sigma\sqrt{\pi/2}$.

Kasautumislakiin ei voi luottaa, kun jokin seuraavista pätee:

- Malli kaartuu merkittävästi epävarmuuden alueella: neliöjuuri,
  itseisarvo, logaritmi tai jakolasku lähellä nollaa.
- Tulos on lähellä fysikaalista rajaa, jota se ei voi ylittää
  (amplitudi, pitoisuus, hyötysuhde).
- Yksi ei-normaali tulosuure hallitsee ja tarvitaan täsmällinen
  kattavuusväli.

Näissä tapauksissa Monte Carlo on oikea työkalu. Sen hinta on, että
tulos on jakauma eikä kaava: herkkyyskertoimia ja osuuksia ei saada
suoraan, joten budjettitaulukko kannattaa silti laskea kaavalla rinnalle.

## Korreloivat tulosuureet

Kasautumislain neliöllinen summa olettaa, että tulosuureiden virheet
ovat toisistaan riippumattomia. Oletus rikkoutuu helposti: kun kaksi
suuretta mitataan samalla mittarilla, mittarin kalibrointivirhe on
molemmissa sama. Yleinen kasautumislaki ottaa tämän huomioon
kovarianssitermeillä,

$$
u_c^2(y) = \sum_i c_i^2 u^2(x_i)
  + 2 \sum_{i<j} c_i c_j\, u(x_i, x_j) ,
$$

jossa $u(x_i, x_j)$ on suureiden kovarianssi. Termi voi olla
kumman merkkinen tahansa, joten korrelaatio voi sekä kasvattaa että
pienentää tuloksen epävarmuutta.

Esimerkissä kaksi vastusta mitataan samalla yleismittarilla. Mittarin
kalibrointivirhe on 0,1 % ja lukeman kohina 0,01 %. Vastuksista
lasketaan summa ja jakosuhde:

```{.python tiedosto="esimerkit/04-korrelaatio.py" rivit="17-26"}
```

Kovarianssien käsittelyn voi välttää mallintamalla yhteisen virheen
omaksi tulosuureekseen. Kalibrointikerroin $k$ kertoo molempia lukemia,
ja sen arvio on 1. Näin tulosuureet ovat riippumattomia ja edellisen
luvun työkalut kelpaavat sellaisinaan. Vertailuksi lasketaan väärin:
kalibrointivirhe sisällytetään kumpaankin lukemaan erikseen, ikään kuin
ne olisi mitattu eri mittareilla.

```{.python tiedosto="esimerkit/04-korrelaatio.py" osa="yhteinen"}
```

```{.tuloste tiedosto="esimerkit/04-korrelaatio.odotettu"}
```

Summassa yhteinen virhe vaikuttaa samaan suuntaan molemmissa
yhteenlaskettavissa, joten riippumattomuusoletus aliarvioi epävarmuuden:
11 Ω, kun oikea on 15 Ω. Suhteessa yhteinen kerroin supistuu pois, ja
riippumattomuusoletus yliarvioi epävarmuuden kymmenkertaiseksi.
Monte Carlo vahvistaa oikean mallin tuloksen molemmissa.

Jälkimmäinen havainto on mittaustekniikan hyödyllisimpiä periaatteita.
Kun tulos saadaan kahden samalla tavalla virheellisen suureen suhteena
tai erotuksena, yhteinen virhe kumoutuu. Luvun 6 suhdemittaus,
luvun 7 differentiaalinen mittaus ja luvun 8 kalibrointi vertaamalla
käyttävät kaikki tätä.

## Käytännössä

- Laske epävarmuus ensin kaavalla, koska budjettitaulukko näyttää
  osuudet. Tarkista tulos Monte Carlolla, kun malli on epälineaarinen
  tai jakauman muodolla on väliä.
- Epäile nollan lähellä olevia amplitudeja, tehoja ja erotuksia. Mittaa
  kohinataso ilman signaalia ja vertaa tulosta siihen.
- Kysy jokaisesta tulosuureparista, onko niillä yhteinen virhelähde:
  sama mittari, sama referenssi, sama lämpötila. Jos on, mallinna se
  omaksi suureekseen.
- Suunnittele mittaus niin, että yhteiset virheet kumoutuvat: mittaa
  suhteita ja erotuksia samalla laitteella, samalla alueella ja lähes
  samaan aikaan.

## Itsearviointi

- Osaat laskea mittaustuloksen jakauman Monte Carlo -simuloinnilla ja
  lukea siitä standardiepävarmuuden ja kattavuusvälin.
- Osaat selittää, miksi suorakaidejakauman hallitsemassa tuloksessa
  $k = 2$ kattaa enemmän kuin 95 %.
- Osaat tunnistaa mallin, jossa kasautumislaki antaa väärän tuloksen, ja
  kertoa miksi.
- Osaat mallintaa kahden suureen yhteisen virhelähteen ja päätellä,
  kasvattaako vai pienentääkö se tuloksen epävarmuutta.
