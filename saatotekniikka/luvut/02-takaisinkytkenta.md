# Takaisinkytkentä ja säätöpiiri

Ennen yhtäkään säädintä tarvitaan sanasto ja kuva: mitä signaaleja
säätöpiirissä kulkee, mistä häiriöt tulevat sisään ja miten ne näkyvät
lähdössä. Tässä luvussa säätöpiiri piirretään lohkokaaviona, kaavio
sievennetään siirtofunktioiksi ja niistä luetaan, mitä takaisinkytkentä
parantaa ja mitä se maksaa.

## Säätöpiirin signaalit

```{.dot otsikko="Säätöpiiri: säädin C, prosessi G, kuormitushäiriö d ja mittauskohina n."}
digraph {
  rankdir=LR; ranksep=0.35;
  r [label="asetusarvo r", shape=plaintext, style=""];
  e [label="+\n-", shape=circle, width=0.45, fixedsize=true];
  c [label="säädin\nC(s)"];
  sd [label="+", shape=circle, width=0.35, fixedsize=true];
  g [label="prosessi\nG(s)"];
  y [label="lähtö y", shape=plaintext, style=""];
  d [label="häiriö d", shape=plaintext, style=""];
  sn [label="+", shape=circle, width=0.35, fixedsize=true];
  n [label="kohina n", shape=plaintext, style=""];
  { rank=same; c; d; }
  { rank=same; g; sn; }
  { rank=same; y; n; }
  r -> e;
  e -> c [label="e"];
  c -> sd [label="u"];
  d -> sd;
  sd -> g;
  g -> y;
  g -> sn;
  n -> sn [constraint=false];
  sn -> e [label="mittaus", constraint=false];
}
```

- **Asetusarvo** $r$ on se, mitä halutaan: 150 °C, 1 000 kierrosta
  minuutissa.
- **Lähtö** $y$ on säädettävä suure sellaisena kuin se todella on.
- **Erosuure** $e = r - \text{mittaus}$ on säätimen tulo.
- **Ohjaus** $u$ on säätimen lähtö: lämmitysteho, moottorin jännite,
  venttiilin asento. Sen toteuttaa **toimilaite**, jolla on aina rajat.
- **Kuormitushäiriö** $d$ on kaikki se, mikä muuttaa lähtöä säätimestä
  riippumatta: avattu ovi, moottorin kuorma, säiliöstä otettu virtaus.
  Kaaviossa se summautuu prosessin tuloon, mikä on tavallisin tapaus.
- **Mittauskohina** $n$ on mittauksen ja todellisen lähdön ero. Säädin
  ei erota sitä todellisesta muutoksesta.

Säätötehtäviä on kahta päätyyppiä. **Seurannassa** asetusarvo muuttuu
ja lähdön pitää seurata sitä (robotin nivel, asemointi). **Häiriön
kompensoinnissa** asetusarvo on vakio ja säätimen työ on pitää lähtö
paikallaan häiriöistä huolimatta (uuni, säiliö, jännitelähde).
Teollisuuden säätöpiireistä suurin osa on jälkimmäisiä.

## Lohkokaavion sieventäminen

Lohkokaavio on kuva yhtälöistä. Kolme sääntöä riittää useimpiin
kaavioihin: peräkkäiset lohkot kerrotaan, rinnakkaiset lasketaan yhteen,
ja takaisinkytketty silmukka sievenee muotoon

$$\frac{\text{suora haara}}{1 + \text{silmukan kaikkien lohkojen tulo}}.$$

Viimeinen sääntö on taidosta *Differentiaaliyhtälöt ja Laplace-muunnos*
tuttu suljetun silmukan kaava. Kun siirtofunktio esitetään osoittaja- ja
nimittäjäpolynomina, säännöt ovat polynomien kerto- ja yhteenlaskua:

```{.python tiedosto="esimerkit/02-lohkot.py" osa="lohko"}
```

## Säätöpiirin neljä siirtofunktiota

Säätöpiirissä on kolme tuloa ($r$, $d$, $n$) ja kaksi kiinnostavaa
lähtöä ($y$ ja $u$). Kaikki niiden väliset siirtofunktiot saadaan
neljästä perusfunktiosta, joissa on sama nimittäjä $1 + G C$:

| Funktio | Kaava | Kertoo |
|:---|:---|:---|
| Komplementaarinen herkkyys $T$ | $GC/(1+GC)$ | $r \to y$, $n \to y$ |
| Herkkyys $S$ | $1/(1+GC)$ | $r \to e$, mallivirhe |
| Kuormitusherkkyys $GS$ | $G/(1+GC)$ | $d \to y$ |
| Ohjausherkkyys $CS$ | $C/(1+GC)$ | $r \to u$, $n \to u$ |

Tulo $L = GC$ on **silmukkavahvistus**. Koska nimittäjä on kaikissa
sama, piirin stabiilisuus on yksi kysymys: missä ovat yhtälön
$1 + L(s) = 0$ juuret.

```{.python tiedosto="esimerkit/02-lohkot.py" osa="silmukka"}
```

```{.tuloste tiedosto="esimerkit/02-lohkot.odotettu" asti="navat: -0.0250"}
```

Staattiset vahvistukset kertovat, mihin piiri asettuu. P-säätimellä
$T(0) = 0{,}8$: lähtö jää 80 %:iin asetusarvosta, mikä on johdannon
120 °C. Kuormitushäiriöstä jää näkyviin 0,4 astetta jokaista häiriön
prosenttia kohti. PI-säätimellä $T(0) = 1$ ja $GS(0) = 0$: lähtö
asettuu asetusarvoon ja vakiohäiriö poistuu kokonaan. Syy on
integraattori, joka tekee silmukkavahvistuksesta äärettömän
nollataajuudella.

Funktioista kaksi on sidottu toisiinsa:

$$S(s) + T(s) = 1.$$

Taajuudella, jolla piiri seuraa asetusarvoa hyvin ($T \approx 1$), se
myös päästää mittauskohinan lähtöön sellaisenaan. Taajuudella, jolla
kohina vaimenee ($T \approx 0$), häiriöt eivät vaimene lainkaan
($S \approx 1$). Säädön suunnittelu on pohjimmiltaan sen päättämistä,
millä taajuuksilla $S$ on pieni ja millä $T$.

![PI-säädetyn uunin herkkyysfunktiot. Matalilla taajuuksilla $S$ on
pieni: hitaat häiriöt vaimenevat. Korkeilla taajuuksilla $T$ on pieni:
kohina ei pääse lähtöön. Välissä on alue, jossa $S$ on suurempi kuin
yksi ja säätö vahvistaa häiriöitä.](kuvat/nelikko.png){width=68%}

## Herkkyys mallivirheelle

Herkkyysfunktion nimi tulee siitä, että se kertoo, kuinka paljon
prosessin muutos näkyy suljetussa silmukassa:

$$\frac{\Delta T}{T} \approx S\,\frac{\Delta G}{G}.$$

Avoimessa ohjauksessa prosessin 10 %:n muutos on 10 %:n muutos lähdössä.
Takaisinkytkettynä muutos kerrotaan herkkyydellä.

```{.python tiedosto="esimerkit/02-lohkot.py" osa="herkkyys"}
```

```{.tuloste tiedosto="esimerkit/02-lohkot.odotettu" alkaen="avoin ohjaus"}
```

P-säätimellä $S(0) = 0{,}2$, joten 10 %:n mallivirheestä jää noin 2 %.
Sama ajatus toimii toiseenkin suuntaan: operaatiovahvistinkytkennän
vahvistus määräytyy vastuksista eikä vahvistimesta, koska suuri
silmukkavahvistus tekee herkkyydestä pienen (taito
*Analogiaelektroniikka*).

## Sama python-controlilla

`python-control`-kirjastossa siirtofunktio on olio, jolle kerto- ja
yhteenlasku sekä takaisinkytkentä on määritelty valmiiksi:

```{.python tiedosto="esimerkit/02-control.py" osa="control"}
```

```{.tuloste tiedosto="esimerkit/02-control.odotettu"}
```

Navat ovat samat kuin käsin lasketut. Funktio `step_info` laskee
askelvasteen tunnusluvut, joihin palataan luvussa 4. Kirjaston
siirtofunktio-olio on rationaalinen, joten viive pitää korvata
approksimaatiolla (luku 7); tässä uuni on siksi ilman viivettä.

## Käytännössä

- **Piirrä lohkokaavio ennen kuin lasket.** Merkitse siihen, mistä
  häiriöt tulevat ja mitä todella mitataan. Useimmat väärinkäsitykset
  säätöongelmasta näkyvät jo kuvassa.
- **Kysy, kumpi tehtävä on tärkeämpi:** asetusarvon seuranta vai
  häiriöiden kompensointi. Ne johtavat eri viritykseen (luku 5).
- **Katso aina myös ohjausta, älä vain lähtöä.** Kaunis lähdön
  askelvaste voi vaatia ohjauksen, jota toimilaite ei pysty
  toteuttamaan.
- **Takaisinkytkentä ei korjaa mittausvirhettä.** Säädin vie mittauksen
  asetusarvoon; jos anturi näyttää väärin, lähtö on väärä.

## Itsearviointi

- Osaat nimetä säätöpiirin signaalit ja piirtää piirin lohkokaaviona.
- Osaat sieventää sarjaan, rinnan ja takaisin kytketyt lohkot yhdeksi
  siirtofunktioksi.
- Osaat kirjoittaa siirtofunktiot asetusarvosta, kuormitushäiriöstä ja
  kohinasta lähtöön ja ohjaukseen.
- Osaat selittää yhtälön $S + T = 1$ merkityksen ja sen, miksi
  takaisinkytkentä pienentää mallivirheen vaikutusta.
