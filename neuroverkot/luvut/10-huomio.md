# Huomiomekanismi

Takaisinkytketty verkko kuljettaa tiedon jonon läpi askel kerrallaan.
**Huomiomekanismi** (engl. attention) antaa jokaisen kohdan hakea
tarvitsemansa tiedon suoraan mistä tahansa muusta kohdasta. Se on
transformer-arkkitehtuurin ja kaikkien nykyisten kielimallien
laskennallinen ydin, ja se on yllättävän pieni: kaksi matriisituloa ja
softmax.

## Kysely, avain ja arvo

Huomio on pehmeä haku. Tavallisessa hakutaulussa kysely joko täsmää
avaimeen tai ei, ja tulos on täsmäävän avaimen arvo. Huomiossa kysely
täsmää jokaiseen avaimeen jossain määrin, ja tulos on kaikkien arvojen
painotettu keskiarvo.

Olkoon kysely $\mathbf{q}$ ja avaimet $\mathbf{k}_1, \dots,
\mathbf{k}_T$ vektoreita ulottuvuudessa $d$, ja jokaisella avaimella
arvo $\mathbf{v}_j$. Yhteensopivuus mitataan pistetulolla, pisteet
muutetaan painoiksi softmaxilla ja arvot summataan painoilla:

$$s_j = \frac{\mathbf{q} \cdot \mathbf{k}_j}{\sqrt{d}}, \qquad
  \alpha_j = \frac{e^{s_j}}{\sum_{i} e^{s_i}}, \qquad
  \mathbf{o} = \sum_j \alpha_j \mathbf{v}_j .$$

Kun kyselyt, avaimet ja arvot kootaan matriisien $Q$, $K$ ja $V$
riveiksi, kaikki kyselyt lasketaan kerralla. Tämä on **skaalattu
pistetulohuomio**:

$$\mathrm{Huomio}(Q, K, V) = \mathrm{softmax}\!\left(
  \frac{Q K^T}{\sqrt{d}} \right) V .$$

Softmax lasketaan riveittäin. Matriisin $QK^T$ alkio $(i, j)$ on
kyselyn $i$ ja avaimen $j$ pistetulo, ja painomatriisin rivi $i$ kertoo,
mihin kysely $i$ katsoo.

```{.python tiedosto="esimerkit/10-huomio.py" osa="huomio"}
```

```{.python tiedosto="esimerkit/10-huomio.py" osa="esimerkki"}
```

```{.tuloste tiedosto="esimerkit/10-huomio.odotettu" rivit="1-2"}
```

Kysely $(0{,}5;\ 3)$ osoittaa lähes samaan suuntaan kuin toinen avain
$(0, 1)$, joten se saa painon 0,80, ja tulos 19,3 on lähellä toisen
avaimen arvoa 20. Muut arvot vaikuttavat pienemmillä painoilla. Koska
kaikki vaiheet ovat derivoituvia, verkko voi oppia, millaisia kyselyjä
ja avaimia sen kannattaa tuottaa.

## Miksi jaetaan luvulla $\sqrt{d}$

Jos kyselyn ja avaimen alkiot ovat riippumattomia ja niiden varianssi on
yksi, pistetulo on $d$ termin summa ja sen varianssi on $d$. Suuressa
ulottuvuudessa pisteet ovat siis itseisarvoltaan suuria, ja softmax
suurista luvuista antaa lähes kaiken painon yhdelle avaimelle.

Arvotaan 200 kyselyä ja 16 avainta kolmessa ulottuvuudessa ja
lasketaan, kuinka suuren painon suurin avain keskimäärin saa:

```{.tuloste tiedosto="esimerkit/10-huomio.odotettu" rivit="4-8"}
```

Pistetulon hajonta on $\sqrt{d}$, kuten laskettiin. Ilman skaalausta
suurin paino on ulottuvuudessa 1024 jo 0,96, vaikka kyselyt ja avaimet
ovat pelkkää kohinaa. Kyllästynyt softmax on opetuksen kannalta sama
ongelma kuin kyllästynyt sigmoidi: sen derivaatta on lähes nolla, eikä
gradientti kerro, mihin painoa pitäisi siirtää. Jako luvulla $\sqrt{d}$
pitää pisteiden hajonnan ykkösessä ulottuvuudesta riippumatta. Se on
sama varianssin säilyttämisen ajatus kuin luvun 6 alustuksessa.

## Itsehuomio

**Itsehuomiossa** (engl. self-attention) kyselyt, avaimet ja arvot
lasketaan kaikki samasta jonosta. Jos $X$ on jonon vektorit riveinä
($T \times d$), jokainen rivi tuottaa kolme vektoria kolmella opittavalla
lineaarisella kerroksella:

$$Q = X W_Q, \qquad K = X W_K, \qquad V = X W_V .$$

Jokainen kohta siis kysyy jotain (kysely), tarjoaa tunnisteen, jolla
muut löytävät sen (avain), ja sisällön, jonka se antaa löytäjälle
(arvo). Tulos on uusi $T \times d$ -matriisi, jossa jokaisen kohdan
vektoriin on sekoitettu tietoa niistä kohdista, joihin se katsoi.

```{.python tiedosto="esimerkit/04-pienverkko/pienverkko.py" osa="huomio"}
```

Koodi käsittelee koko erän kerralla: `x` on kolmiulotteinen taulukko, ja
luvun 4 matriisitulo toimii sen kahdelle viimeiselle akselille.
Verrattuna takaisinkytkentään itsehuomiolla on kaksi etua ja yksi hinta:

- **Etäisyys on aina yksi.** Kohta 30 saa tiedon kohdasta 1 yhdellä
  askeleella, ei kolmenkymmenen tilapäivityksen läpi. Gradientilla on
  yhtä lyhyt reitti takaisin.
- **Kaikki kohdat lasketaan rinnakkain.** Laskenta on matriisituloja
  ilman silmukkaa jonon yli.
- **Työ kasvaa jonon pituuden neliössä.** Painomatriisissa on
  $T \times T$ alkiota. Tästä tulee kielimallien konteksti-ikkunan raja
  (luku 12).

## Huomio ei näe järjestystä

Huomion kaavassa ei ole mitään, mikä riippuisi kohtien järjestyksestä.
Jos jonon alkiot sekoitetaan, tulos on sama mutta samalla tavalla
sekoitettuna:

```{.python tiedosto="esimerkit/10-huomio.py" osa="jarjestys"}
```

```{.tuloste tiedosto="esimerkit/10-huomio.odotettu" rivit="10-11"}
```

Lauseet "koira puri miestä" ja "mies puri koiraa" eroavat juuri
järjestykseltään (ja suomessa sijamuodoilta), joten paikkatieto on
lisättävä syötteeseen itse. **Paikkakoodaus** antaa jokaiselle jonon
paikalle oman vektorin, joka lasketaan yhteen merkin upotuksen kanssa.
Tapoja on kaksi:

- **Opittu paikkaupotus:** taulukko, jossa on yksi opittava vektori
  jokaista paikkaa kohti, kuten merkkien upotuksessa. Yksinkertainen,
  mutta toimii vain opetuksessa nähtyyn pituuteen asti. Tämän
  tutoriaalin mallit käyttävät tätä.
- **Sinimuotoinen koodaus:** kiinteät sini- ja kosiniaallot, joiden
  aallonpituus kasvaa geometrisesti ulottuvuuden mukana:

$$P_{t,\,2i} = \sin\!\left(\frac{t}{10000^{2i/d}}\right), \qquad
  P_{t,\,2i+1} = \cos\!\left(\frac{t}{10000^{2i/d}}\right) .$$

```{.python tiedosto="esimerkit/10-huomio.py" osa="paikkakoodaus"}
```

Nopeat aallot erottavat vierekkäiset paikat, hitaat kertovat karkean
sijainnin, samaan tapaan kuin luvun numerot ykkösistä tuhansiin.
Tulosteen viimeinen rivi näyttää koodauksen hyödyllisen ominaisuuden:
kahden paikan koodien pistetulo riippuu vain paikkojen etäisyydestä,
ei siitä, missä kohdassa jonoa ollaan. Huomio voi siis oppia
katsomaan "kolme paikkaa taaksepäin" yhdellä säännöllä.

## Koe: jonon kääntäminen

Tehtävä: malli saa kahdeksan merkin jonon ja sen on tuotettava sama
jono käännettynä. Tulosteen paikan $i$ on siis haettava merkki
syötteen paikasta $7 - i$. Malli on upotus, yksi itsehuomiokerros ja
lähtökerros:

```{.python tiedosto="esimerkit/10-kaanto.py" osa="malli"}
```

Malli opetetaan satunnaisilla jonoilla. Häviö on ristientropia
jokaisessa paikassa, ja oikea vastaus on käännetty jono
(`jonot[:, ::-1]`).

```{.tuloste tiedosto="esimerkit/10-kaanto.odotettu"}
```

![Vasemmalla opitut huomiopainot jonon kääntötehtävässä, keskiarvo sadan jonon yli: jokainen tulosteen paikka katsoo täsmälleen yhtä syötteen paikkaa. Oikealla sinimuotoinen paikkakoodaus: jokainen sarake on yhden paikan koodi.](kuvat/huomio.png){width=86%}

Malli oppii tehtävän täydellisesti, ja huomiopainoista näkee miten:
paikka 0 katsoo paikkaa 7, paikka 1 paikkaa 6 ja niin edelleen. Kukaan
ei kertonut mallille tätä sääntöä. Gradienttimenetelmä löysi
paikkaupotukset ja kysely- ja avainmatriisit, joilla paikan $i$ kysely
sopii yhteen paikan $7 - i$ avaimen kanssa, ja arvo kuljettaa merkin
perille.

Ilman paikkaupotusta sama malli ei opi tehtävää. Se ei johdu
opetuksesta vaan rakenteesta: malli ei erota paikkoja toisistaan,
joten se ei voi tietää, minkä paikan merkkiä kysytään.

Huomiopainot ovat harvinainen ikkuna verkon sisään: niistä voi lukea,
mihin malli katsoo. Tulkinnassa on silti oltava varovainen. Yhden
kerroksen lelutehtävässä kuva kertoo koko mekanismin. Syvässä mallissa
painot kertovat, mistä tietoa siirtyi, mutta eivät sitä, mitä tietoa
tai miten sitä käytettiin (luku 14).

## Monta päätä

Yksi softmax voi keskittyä kunnolla vain yhteen asiaan kerrallaan.
**Monipäinen huomio** (engl. multi-head attention) laskee useita
huomioita rinnakkain, jokaisen omilla matriiseillaan $W_Q$, $W_K$ ja
$W_V$ ja pienemmällä ulottuvuudella $d/h$, ja liittää tulokset
peräkkäin. Eri päät voivat seurata eri suhteita: yksi edellistä sanaa,
toinen lauseen verbiä. Laskentatyö pysyy suunnilleen samana.
Tutoriaalin toteutuksessa päitä on yksi, mikä riittää näihin
tehtäviin.

## Käytännössä

- **Paikkatieto on lisättävä aina.** Jos huomiomalli käyttäytyy kuin
  se ei välittäisi sanajärjestyksestä, tarkista tämä ensin.
- **Skaalaus kuuluu kaavaan.** Sen unohtaminen ei kaada ohjelmaa,
  mutta opetus hidastuu tai pysähtyy kyllästyneeseen softmaxiin.
- **Peitä kohdat, joihin ei saa katsoa**, lisäämällä pisteisiin suuri
  negatiivinen luku ennen softmaxia. Näin käsitellään eripituisten
  jonojen täyte ja tulevat kohdat (luku 11).
- **Muisti kasvaa jonon pituuden neliössä.** Kaksinkertainen jono vie
  nelinkertaisen muistin huomiopainoille.
- **Piirrä huomiopainot pienessä tehtävässä.** Se on nopein tapa
  tarkistaa, että malli on oppinut sen, mitä luulet.

## Itsearviointi

- Osaat kirjoittaa skaalatun pistetulohuomion kaavan ja laskea sen
  käsin pienelle esimerkille.
- Osaat perustella jaon luvulla $\sqrt{d}$ pistetulon varianssin ja
  softmaxin kyllästymisen avulla.
- Osaat selittää, mitä kysely, avain ja arvo ovat itsehuomiossa ja
  mistä ne lasketaan.
- Osaat näyttää, että itsehuomio ei riipu järjestyksestä, ja esitellä
  kaksi tapaa lisätä paikkatieto.
- Osaat verrata itsehuomiota ja takaisinkytkentää etäisyyden,
  rinnakkaisuuden ja laskentatyön suhteen.
