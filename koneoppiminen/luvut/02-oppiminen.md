# Oppiminen datasta

Ohjatun oppimisen tehtävässä on $n$ esimerkkiä $(\mathbf{x}_i, y_i)$.
Jos vastaus $y$ on luku, tehtävä on **regressio**, ja jos se on luokka,
tehtävä on **luokittelu**. Tässä luvussa määritellään, mitä
”hyvä ennuste” ja ”oppiminen” tarkoittavat, ja näytetään, miten mallin
todellinen virhe arvioidaan.

## Malli, häviö ja riski

**Malli** on parametrinen funktioperhe $f_{\mathbf{w}}$: esimerkiksi
kaikki suorat tai kaikki astetta 5 olevat polynomit. Perhettä kutsutaan
myös hypoteesiluokaksi. **Häviöfunktio** $L(\hat y, y)$ antaa
yksittäiselle ennusteelle hinnan. Regression tavallisin häviö on
neliöhäviö $(\hat y - y)^2$.

Oppimisen tavoite on pieni **riski** eli häviön odotusarvo uudella,
samasta jakaumasta tulevalla havainnolla:

$$R(\mathbf{w}) = \mathrm{E}\bigl[L(f_{\mathbf{w}}(\mathbf{x}), y)\bigr].$$

Riskiä ei voi laskea, koska datan jakaumaa ei tunneta. Sen tilalle
otetaan **empiirinen riski** eli keskimääräinen häviö
opetusaineistossa,

$$\hat R(\mathbf{w}) = \frac1n \sum_{i=1}^{n}
  L(f_{\mathbf{w}}(\mathbf{x}_i), y_i),$$

ja valitaan parametrit, jotka minimoivat sen. Tätä kutsutaan
empiirisen riskin minimoinniksi, ja lähes kaikki ohjatun oppimisen
menetelmät ovat sen muunnelmia. Suurten lukujen lain mukaan
$\hat R(\mathbf{w})$ lähestyy riskiä $R(\mathbf{w})$, kun $n$ kasvaa,
*jos $\mathbf{w}$ on valittu katsomatta dataa*. Kun $\mathbf{w}$
valitaan nimenomaan minimoimaan $\hat R$, tulos on optimistinen. Kuinka
paljon, riippuu mallin joustavuudesta, ja siihen palataan tässä
luvussa kokeella ja luvussa 12 teorian kautta.

## Häviöfunktio määrää, mitä ennustetaan

Häviön valinta ei ole tekninen yksityiskohta. Yksinkertaisin
mahdollinen malli on vakio $c$, joka ennustaa kaikille saman arvon.
Etsitään paras vakio kahdelle häviölle.

```{.python tiedosto="esimerkit/02-haviot.py" osa="haviot"}
```

```{.python tiedosto="esimerkit/02-haviot.py" osa="koe"}
```

```{.tuloste tiedosto="esimerkit/02-haviot.odotettu"}
```

Neliöhäviön minimoi keskiarvo ja itseisarvohäviön mediaani. Yksi
hukkunut paketti siirtää neliöhäviön ennusteen kolmesta päivästä
kuuteen, koska neliö painottaa suuria virheitä voimakkaasti. Mediaani
ei liiku. Kumpi on oikein, riippuu käytöstä: jos ennusteella
mitoitetaan varastoa, suuret virheet ovat kalliita ja neliöhäviö on
perusteltu. Jos asiakkaalle luvataan tyypillinen toimitusaika,
itseisarvohäviö vastaa kysymykseen paremmin.

Neliöhäviöllä on myös tilastollinen tulkinta. Jos vastaus on mallin
ennuste plus normaalijakautunut kohina, neliöhäviön minimointi on sama
asia kuin suurimman uskottavuuden estimointi (taito *Todennäköisyys ja
tilastot*). Luvun 6 ristientropia saadaan samalla tavalla
Bernoulli-jakaumasta. Häviöfunktio on siis oletus kohinan muodosta.

## Opetus-, validointi- ja testijoukko

Riskiä arvioidaan datalla, jota ei ole käytetty mallin sovittamiseen.
Aineisto jaetaan satunnaisesti kolmeen osaan:

- **Opetusjoukolla** sovitetaan mallin parametrit.
- **Validointijoukolla** verrataan malleja ja valitaan
  *hyperparametrit* eli asetukset, joita sovitus ei itse valitse:
  polynomin aste, regularisointikerroin tai naapurien määrä.
- **Testijoukolla** arvioidaan lopullisen mallin riski, kerran.

```{.python tiedosto="esimerkit/02-asteet.py" osa="jako"}
```

Validointijoukko tarvitaan erikseen, koska mallin valinta on myös
sovittamista. Jos kymmenestä mallista valitaan se, jonka virhe
testijoukossa on pienin, pienin virhe on osin sattumaa ja antaa
liian hyvän kuvan. Kun testijoukkoa käytetään vain kerran, sen virhe on
harhaton arvio riskistä.

Kokeessa kohde on käyrä $\sin 2{,}5x + 0{,}4x$, mittauksissa on kohinaa
keskihajonnalla 0,3 ja havaintoja on 100. Niistä 40 käytetään
opetukseen. Malleina ovat eriasteiset polynomit.

```{.python tiedosto="esimerkit/02-asteet.py" osa="valinta"}
```

```{.python tiedosto="esimerkit/02-asteet.py" osa="testi"}
```

```{.tuloste tiedosto="esimerkit/02-asteet.odotettu"}
```

![Vasemmalla kolme sovitusta 40 opetuspisteeseen. Oikealla virhe asteen
funktiona: opetusvirhe pienenee aina, validointivirhe kääntyy
nousuun.](kuvat/asteet.png){width=100%}

Taulukossa näkyy kolme aluetta:

- **Alisovitus** (asteet 1–3). Malli on liian jäykkä kuvaamaan
  kohdetta. Sekä opetus- että validointivirhe ovat suuria, eikä lisädata
  auta.
- **Sopiva joustavuus** (asteet 5–12). Validointivirhe on lähellä
  kohinan tasoa 0,3.
- **Ylisovitus** (asteet 15–20). Opetusvirhe jatkaa pienenemistä,
  koska polynomi taipuu kohinan mukaan. Validointivirhe kasvaa, ja
  asteella 20 se on jo 6,00.

Opetusvirhe pienenee aina, kun malliin lisätään joustavuutta, joten se
ei kelpaa mallin valintaan. Opetusvirhe 0,19 asteella 9 on myös
pienempi kuin kohina 0,3, mikä on jo itsessään merkki siitä, että osa
kohinasta on sovitettu. Opetus- ja validointivirheen *ero* on
ylisovituksen mittari.

Valitun mallin testivirhe 0,30 on kohinan tasolla. Validointivirhe 0,34
oli hieman suurempi, koska 30 havainnon arvio heiluu. Luvussa 8
validointiarviota tarkennetaan ristiinvalidoinnilla ja lasketaan
tulokselle epävarmuus.

## Oletus samasta jakaumasta

Koko kehikko nojaa oletukseen, että opetusdata ja tuleva data ovat
riippumattomia otoksia samasta jakaumasta. Oletus rikkoutuu
käytännössä usein:

- Aineisto on kerätty yhdestä tehtaasta, ja mallia käytetään toisessa.
- Havainnot ovat aikasarja, jossa peräkkäiset arvot riippuvat
  toisistaan, ja satunnainen jako päästää tulevaisuuden opetusjoukkoon.
- Samasta potilaasta tai laitteesta on useita havaintoja, ja niitä
  päätyy jaon molemmille puolille.

Näissä tapauksissa satunnaisesti jaettu testijoukko antaa liian hyvän
tuloksen. Jako on tehtävä niin, että se vastaa mallin käyttöä: ajan
mukaan, laitteittain tai potilaittain. Luku 8 käsittelee näitä
datavuotoja ja jakauman muutosta.

## Käytännössä

- **Päätä häviö käytön perusteella.** Kysy, mitä virhe maksaa: ovatko
  suuret virheet suhteessa kalliimpia, ja onko yli- ja aliarvio yhtä
  paha?
- **Erota testijoukko heti alussa** ja pidä se sivussa, kunnes malli on
  valittu. Jos testitulosta katsotaan toistuvasti ja mallia muutetaan sen
  perusteella, testijoukosta on tullut validointijoukko.
- **Tee jako sen mukaan, miten mallia käytetään.** Ennustemallille jako
  on ajallinen, laitekohtaiselle mallille laitteittainen.
- **Vertaa aina yksinkertaiseen perustasoon**: vakioennusteeseen
  (keskiarvo tai yleisin luokka) ja suoraan. Monimutkaisen mallin hyöty
  on ero perustasoon, ei sen virhe sellaisenaan.
- **Katso opetus- ja validointivirhettä rinnakkain.** Molemmat suuria:
  malli on liian jäykkä tai piirteet eivät riitä. Suuri ero: malli on
  liian joustava datan määrään nähden.
- **Arvioi kohinan taso**, jos mahdollista, esimerkiksi toistomittausten
  hajonnasta. Se kertoo, milloin parantaminen kannattaa lopettaa.

## Itsearviointi

- Osaat määritellä häviön, riskin ja empiirisen riskin ja selittää,
  miksi empiirisen riskin minimi aliarvioi riskin.
- Osaat perustella, miksi neliöhäviö johtaa keskiarvoon ja
  itseisarvohäviö mediaaniin, ja valita häviön käytön mukaan.
- Osaat jakaa aineiston opetus-, validointi- ja testijoukkoon ja
  kertoa, mihin kutakin saa käyttää.
- Osaat tunnistaa ali- ja ylisovituksen opetus- ja validointivirheestä.
- Osaat nimetä tilanteita, joissa satunnainen jako antaa liian hyvän
  tuloksen.
