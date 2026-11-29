# Ongelma tila-avaruutena

Hakualgoritmi ei tiedä mitään palapeleistä, kartoista tai roboteista.
Se osaa kysyä kolme asiaa: mistä aloitetaan, mihin tilasta pääsee ja
ollaanko perillä. Kun ongelma on kirjoitettu tähän muotoon, sama
algoritmi ratkaisee liukupalapelin, reitin ja tuotantosuunnitelman.
Tässä luvussa opetellaan muotoilu ja mitataan, miksi sokea haku ei
riitä pitkälle.

## Muotoilu

Hakuongelma koostuu viidestä osasta:

- **tilat** (*states*): kaikki tilanteet, joissa maailma voi olla
- **alkutila**
- **toiminnot** (*actions*): mitä kussakin tilassa voi tehdä
- **siirtymämalli** (*transition model*): mihin tilaan toiminto vie ja
  mitä se maksaa
- **maalitesti**: onko tila ratkaisu.

Ratkaisu on toimintojono alkutilasta maalitilaan ja sen hinta
askelten hintojen summa. Tilat ja siirtymät muodostavat suunnatun
graafin, **tila-avaruuden**. Graafia ei rakenneta etukäteen muistiin:
se on olemassa vain funktiona, joka tuottaa tilan seuraajat, ja haku
luo solmuja sitä mukaa kuin etenee. Kirjastossa muotoilu on rajapinta,
jonka toteuttava luokka kelpaa kaikille hakualgoritmeille:

```{.python tiedosto="esimerkit/kirjasto/haku.py" osa="ongelma"}
```

Esimerkkinä on kahdeksan palan peli: 3 × 3 -ruudukossa on kahdeksan
numeroitua palaa ja yksi tyhjä ruutu, ja palat pitää liu'uttaa
järjestykseen. Tila on yhdeksän luvun monikko, jossa 0 on tyhjä ruutu.
Toiminto kannattaa ajatella tyhjän ruudun siirtona: silloin
toimintoja on enintään neljä, kun palojen siirtoina niitä pitäisi
kuvata kahdeksalle palalle erikseen.

```{.python tiedosto="esimerkit/kirjasto/haku.py" osa="kahdeksan"}
```

Tilan täytyy olla muuttumaton ja tiivistettävä (*hashable*), koska
haku tallettaa käydyt tilat sanakirjaan; siksi monikko eikä lista.
Alkutila tehdään sekoittamalla maalia sallituilla siirroilla, jolloin
se on varmasti ratkeava:

```{.python tiedosto="esimerkit/02-muotoilu.py" osa="muotoilu"}
```

```{.tuloste tiedosto="esimerkit/02-muotoilu.odotettu" rivit="1-9"}
```

Hyvä muotoilu on **abstraktio**: tilaan otetaan vain se, mikä
vaikuttaa ratkaisuun. Palan tarkka sijainti millimetreinä ei kuulu
tilaan. Mitä vähemmän
tilassa on tietoa, sitä pienempi on avaruus, mutta liian karkea tila
kadottaa ratkaisun: jos varastorobotin tilasta jätetään akun varaus
pois, haku löytää reitin, jota robotti ei jaksa ajaa.

## Hakupuu ja reunajoukko

Haku rakentaa **hakupuuta**, jonka juuri on alkutila. Solmun
**laajentaminen** tarkoittaa sen seuraajien tuottamista. Tuotetut
mutta vielä laajentamattomat solmut ovat **reunajoukko** (*frontier*),
ja hakualgoritmit eroavat vain siinä, mikä reunajoukon solmu
laajennetaan seuraavaksi. Leveyshaku ottaa vanhimman, syvyyshaku
uusimman ja tasahintainen haku (Dijkstran algoritmi) sen, jonka polku
on halvin. Algoritmit ovat tuttuja taidosta *Algoritmit*; tässä
niihin lisätään mittarit.

```{.python tiedosto="esimerkit/kirjasto/haku.py" osa="leveyshaku"}
```

Sanakirja `vanhempi` on samalla käytyjen tilojen joukko. Ilman sitä
haku palaisi jatkuvasti samoihin tiloihin, sillä jokaisen siirron voi
perua: sama tila esiintyy hakupuussa lukemattomia kertoja, vaikka
tila-avaruudessa se on yksi solmu. Leveyshaku löytää siirtomäärältään
lyhimmän ratkaisun:

```{.python tiedosto="esimerkit/02-muotoilu.py" osa="ratkaisu"}
```

```{.tuloste tiedosto="esimerkit/02-muotoilu.odotettu" rivit="10-11"}
```

## Sokean haun hinta

Sokea haku (*uninformed search*) ei käytä muuta tietoa kuin
muotoilun. Sen työmäärä kasvaa eksponentiaalisesti ratkaisun syvyyden
mukaan: jos jokaisella tilalla on $b$ seuraajaa ja ratkaisu on
syvyydellä $d$, leveyshaku tuottaa pahimmillaan $b + b^2 + \dots +
b^d$ solmua. Mittaus neljällä eri syvyisellä alkutilalla:

```{.python tiedosto="esimerkit/02-muotoilu.py" osa="kasvu"}
```

```{.tuloste tiedosto="esimerkit/02-muotoilu.odotettu" rivit="12-16"}
```

Kuusi lisäsiirtoa syvyydestä 8 syvyyteen 14 kasvattaa työn
yli 20-kertaiseksi. Kasvu taittuu vasta, kun tilat loppuvat kesken.
Kahdeksan palan pelissä niitä on vähän:

```{.python tiedosto="esimerkit/02-muotoilu.py" osa="avaruus"}
```

```{.tuloste tiedosto="esimerkit/02-muotoilu.odotettu" rivit="17-17"}
```

Yhdeksän ruudun järjestyksiä on $9! = 362\,880$, ja niistä tasan
puolet on saavutettavissa maalista, koska siirto ei muuta palojen
järjestyksen pariteettia. Viidentoista palan pelissä tiloja on jo
noin $10^{13}$ ja Rubikin kuutiossa noin $4{,}3 \cdot 10^{19}$, eikä
niitä voi luetella.

Hakustrategioita verrataan neljällä ominaisuudella: **täydellisyys**
(löytääkö haku ratkaisun aina, kun sellainen on), **optimaalisuus**
(onko löydetty ratkaisu halvin), aika ja muisti.

| Haku | Täydellinen | Optimaalinen | Aika | Muisti |
|------|-------------|--------------|------|--------|
| leveyshaku | kyllä | kun askelet samanhintaisia | $O(b^d)$ | $O(b^d)$ |
| tasahintainen | kyllä | kyllä | $O(b^{1 + C^*/\varepsilon})$ | sama |
| syvyyshaku | äärellisessä avaruudessa | ei | $O(b^m)$ | $O(bm)$ |
| iteratiivinen syvennys | kyllä | kun askelet samanhintaisia | $O(b^d)$ | $O(bd)$ |

Taulukossa $C^*$ on halvimman ratkaisun hinta, $\varepsilon$ pienin
askelhinta ja $m$ avaruuden suurin syvyys. Syvyyshaun etu on muisti:
se tallettaa vain nykyisen polun ja sen sisarukset. **Iteratiivinen
syvennys** yhdistää edut ajamalla syvyysrajoitetun syvyyshaun rajoilla
1, 2, 3, … Ylempien tasojen toistaminen näyttää tuhlaukselta, mutta
eksponentiaalisessa puussa valtaosa solmuista on alimmalla tasolla,
joten toisto maksaa vain vakiokertoimen, noin $b/(b-1)$.

Kaikkien rivien aikavaativuus on silti eksponentiaalinen. Strategian
vaihto ei auta; tarvitaan tietoa siitä, missä suunnassa maali on.
Se on seuraavan luvun aihe.

## Käytännössä

- **Käytä aikaa muotoiluun.** Tilan valinta ratkaisee enemmän kuin
  algoritmin valinta. Kysy, voiko kaksi tilannetta, joista ratkaisu
  jatkuu samalla tavalla, esittää samana tilana.
- **Pidä tila muuttumattomana ja pienenä.** Monikko tai `frozenset`
  kelpaa sanakirjan avaimeksi; tilan koko kertautuu miljoonilla
  solmuilla.
- **Tuota seuraajat laiskasti.** Generaattori riittää; tila-avaruutta
  ei rakenneta graafiksi etukäteen.
- **Arvioi avaruuden koko ennen ajoa.** Haarautumiskerroin ja
  ratkaisun syvyys kertovat, onko sokea haku mahdollinen. Jos
  $b^d$ on yli $10^9$, tarvitaan heuristiikka tai toinen muotoilu.
- **Mittaa solmuja, älä sekunteja.** Laajennettujen solmujen määrä
  ei riipu koneesta eikä toteutuksen yksityiskohdista, joten sillä
  voi verrata algoritmeja.

## Itsearviointi

- Osaat muotoilla ongelman tiloina, toimintoina, siirtymämallina ja
  maalitestinä ja perustella, mitä tilaan kuuluu.
- Osaat selittää hakupuun ja tila-avaruuden eron ja sen, miksi käydyt
  tilat talletetaan.
- Osaat arvioida sokean haun työmäärän haarautumiskertoimesta ja
  syvyydestä.
- Osaat verrata leveyshakua, syvyyshakua ja iteratiivista syvennystä
  täydellisyyden, optimaalisuuden ja muistin kannalta.
