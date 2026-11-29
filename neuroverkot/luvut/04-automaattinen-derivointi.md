# Automaattinen derivointi

Edellisessä luvussa derivaatat johdettiin käsin yhdelle
verkkorakenteelle. Jokainen uusi kerrostyyppi vaatisi uuden johdon ja
uuden tarkistuksen. **Automaattinen derivointi** poistaa tämän työn:
jokainen alkeisoperaatio osaa oman derivaattansa, ja ohjelma yhdistää
ne ketjusäännöllä. Tässä luvussa kirjoitetaan sellainen itse. Tuloksena
on pieni kirjasto `pienverkko`, jota tutoriaalin loppuosa käyttää.

Automaattinen derivointi ei ole numeerista derivointia (differenssejä)
eikä symbolista derivointia (kaavojen käsittelyä). Se laskee derivaatan
tarkat arvot samalla tarkkuudella kuin itse funktion arvon, mutta
kaavaa se ei koskaan muodosta.

## Tensori muistaa, mistä se on laskettu

Kirjaston ydin on luokka `Tensori`. Se käärii NumPy-taulukon ja
tallettaa kolme lisätietoa: häviön derivaatan omien alkioidensa suhteen
(`grad`), tensorit, joista se laskettiin (`vanhemmat`), ja funktion,
joka osaa viedä derivaatan vanhemmille (`_taakse`).

```{.python tiedosto="esimerkit/04-pienverkko/pienverkko.py" osa="tensori"}
```

Laskentagraafi syntyy itsestään, kun ohjelma laskee: jokainen operaatio
luo uuden tensorin, joka viittaa syötteisiinsä. Metodi `taaksepain` käy
graafin läpi käänteisessä laskentajärjestyksessä. Järjestyksellä on
väliä: solmun derivaatta on valmis vasta, kun kaikki sitä käyttäneet
solmut on käsitelty. **Topologinen järjestys** takaa tämän.

Operaatio määritellään kahdessa osassa. Ensin lasketaan arvo, sitten
kerrotaan, miten tuloksen derivaatta `g` jaetaan syötteille:

```{.python tiedosto="esimerkit/04-pienverkko/pienverkko.py" osa="aritmetiikka"}
```

Kolme asiaa kannattaa huomata:

- **Derivaatat lisätään** (`+=`), niitä ei sijoiteta. Jos tensoria
  käytetään kahdessa paikassa, sen derivaatta on molempia reittejä
  tulevien summa.
- **Matriisitulon säännöt** ovat edellisen luvun kaavat: tulokselle
  $C = AB$ pätee $\partial L/\partial A = G B^T$ ja $\partial L/\partial B
  = A^T G$, missä $G = \partial L/\partial C$. Transpoosi otetaan
  kahdesta viimeisestä akselista, jolloin sama koodi toimii myös
  matriisipinoille (luku 10).
- **Yleislähetys** (engl. broadcasting) on käsiteltävä erikseen. Kun
  vakiotermi $\mathbf{b}$ lisätään jokaiselle erän riville, se on
  monistettu $n$ kertaa, ja sen derivaatta on rivien summa. Apufunktio
  `_supista` summaa derivaatan niiden akselien yli, joilla arvo
  monistettiin.

Aktivointifunktiot ovat alkioittaisia, joten niiden taaksepäin kulku on
yksi kertolasku: tanh:lle `self.grad += g * (1.0 - t * t)` ja
ReLU:lle `self.grad += g * (self.arvo > 0.0)`. Samaan tapaan
kirjastossa on sigmoidi, eksponentti, logaritmi, potenssi, summa ja
keskiarvo akselin yli, muodon muutos ja alkioiden poiminta. Vähennys ja
jako on koottu näistä: $a - b = a + (-1)b$ ja $a/b = a\,b^{-1}$.

## Lauseke ja sen graafi

Kokeillaan lauseketta $f(a, b) = \tanh(ab + a)$:

```{.python tiedosto="esimerkit/04-pienverkko/main.py" osa="lauseke"}
```

```{.tuloste tiedosto="esimerkit/04-pienverkko.odotettu" rivit="1-3"}
```

```{.dot otsikko="Lausekkeen tanh(ab + a) laskentagraafi (periaatekuva). Muuttujaa a käytetään kahdesti, joten sen derivaatta on kahden reitin summa." leveys="62%"}
digraph {
  rankdir=LR; nodesep=0.3; ranksep=0.45;
  node [shape=box];
  a [shape=plaintext]; b [shape=plaintext];
  tulo [label="a · b"];
  summa [label="a b + a"];
  f [label="tanh"];
  a -> tulo; b -> tulo;
  tulo -> summa;
  a -> summa;
  summa -> f;
}
```

Käsin laskien $\partial f/\partial a = (1 - f^2)(b + 1)$ ja
$\partial f/\partial b = (1 - f^2)\,a$. Kun $a = 2$ ja $b = -0{,}5$,
saadaan $0{,}42 \cdot 0{,}5 = 0{,}21$ ja $0{,}42 \cdot 2 = 0{,}84$, kuten
tulosteessa. Termi $b + 1$ on juuri kahden reitin summa: $b$ tulon
kautta ja 1 suoraan.

## Häviö: softmax ja ristientropia yhdessä

Luokittelun häviö voitaisiin koota operaatioista `exp`, `summa` ja
`log`. Kirjastossa se on silti yksi operaatio kahdesta syystä.
Yhdistetty derivaatta on yksinkertainen, $(P - Y)/n$. Ja erikseen
laskettuna suuri logitti vuotaisi eksponentissa yli ja pieni
todennäköisyys antaisi logaritmille nollan.

```{.python tiedosto="esimerkit/04-pienverkko/pienverkko.py" osa="softmax"}
```

Rivin maksimin vähentäminen ei muuta softmaxin tulosta, mutta pitää
eksponentin argumentit ei-positiivisina. Kaikki kehykset tekevät saman
yhdistämisen, ja siksi verkon viimeinen kerros palauttaa logitteja eikä
todennäköisyyksiä.

## Kerros ja verkko

Kerros on enää kolme riviä: parametrit ovat tensoreita, ja eteenpäin
kulku on tavallinen lauseke. Taaksepäin kulkua ei kirjoiteta ollenkaan.

```{.python tiedosto="esimerkit/04-pienverkko/pienverkko.py" osa="kerros"}
```

Alustuksen hajonnan valinta perustellaan luvussa 6.

## Jokainen operaatio tarkistetaan

Automaattinen derivointi on juuri niin luotettava kuin sen
alkeisoperaatiot. Sama numeerinen tarkistus kuin luvussa 3 kirjoitetaan
nyt yleisessä muodossa: se saa funktion, joka laskee häviön, ja listan
tensoreita, joiden gradientti tarkistetaan.

```{.python tiedosto="esimerkit/04-pienverkko/pienverkko.py" osa="tarkistus"}
```

Jokaiselle operaatiolle rakennetaan pieni lauseke, esimerkiksi
`(a.tanh() * paino).summa()`, ja verrataan gradienttia differenssiin.
Mukana ovat myös myöhemmissä luvuissa esiteltävät operaatiot:

```{.tuloste tiedosto="esimerkit/04-pienverkko.odotettu" rivit="5-19"}
```

Testilausekkeissa tulos kerrotaan satunnaisella painomatriisilla ennen
summaa. Pelkkä summa antaisi kaikille alkioille saman derivaatan, ja
esimerkiksi väärä transpoosi jäisi huomaamatta.

## Verkon opetus kirjastolla

Opetussilmukassa on neljä vaihetta: gradientit nollataan, häviö
lasketaan, derivaatat levitetään taaksepäin ja parametrit päivitetään.
Mini-erät tuottaa apufunktio `erat`, joka sekoittaa havainnot ja jakaa
ne paloihin, ja päivityksen tekee optimoija:

```{.python tiedosto="esimerkit/04-pienverkko/pienverkko.py" osa="sgd"}
```

```{.python tiedosto="esimerkit/04-pienverkko/main.py" osa="opetus"}
```

```{.tuloste tiedosto="esimerkit/04-pienverkko.odotettu" rivit="21-21"}
```

Tulos on sama kuin luvun 3 käsin kirjoitetulla takaisinlevityksellä:
sama verkko, samat alkuarvot ja samat erät. Ero on siinä, että nyt
rakennetta voi muuttaa koskematta derivaattoihin.

## Käänteinen ja etenevä moodi

Tässä toteutettu tapa on automaattisen derivoinnin **käänteinen
moodi**: derivaatat kulkevat tuloksesta syötteisiin. Yksi taaksepäin
kulku antaa yhden tuloksen derivaatat kaikkien syötteiden suhteen.
**Etenevä moodi** kuljettaa derivaattaa laskennan mukana syötteestä
tulokseen ja antaa yhdellä kululla kaikkien tulosten derivaatat yhden
syötteen suhteen.

Neuroverkon opetuksessa tuloksia on yksi (häviö) ja syötteitä miljoonia
(parametrit), joten käänteinen moodi on ainoa järkevä. Sen hinta on
muisti: koko graafi välituloksineen on säilytettävä taaksepäin kulkuun
asti. Etenevä moodi ei tarvitse muistia, ja se sopii tehtäviin, joissa
syötteitä on vähän ja tuloksia paljon.

## Käytännössä

- **Nollaa gradientit ennen jokaista taaksepäin kulkua.** Derivaatat
  kertyvät summaamalla, joten unohtunut nollaus sekoittaa edellisen
  erän gradientin uuteen. Tämä on yleisin virhe myös kehyksillä.
- **Älä muuta tensorin arvoa graafin rakentamisen ja taaksepäin kulun
  välissä.** Taaksepäin kulku käyttää eteenpäin kulun arvoja.
  Optimoija muuttaa arvoja vasta kulkujen jälkeen.
- **Arvioinnissa graafia ei tarvita.** Tässä kirjastossa se syntyy
  aina. Kehyksissä graafin kirjaamisen voi kytkeä pois, mikä säästää
  muistia ja aikaa.
- **Yhdistä numeerisesti arat operaatiot.** Softmax ja logaritmi sekä
  sigmoidi ja logaritmi lasketaan aina yhdessä.
- **Uusi operaatio saa aina gradienttitestin.** Tarkistus kuuluu
  testeihin, ei kertakäyttöiseen kokeiluun.

## Itsearviointi

- Osaat selittää, mitä tietoja laskentagraafin solmu tallettaa ja miksi
  taaksepäin kulku tarvitsee topologisen järjestyksen.
- Osaat kirjoittaa uudelle alkioittaiselle operaatiolle eteen- ja
  taaksepäin kulun ja tarkistaa sen differenssillä.
- Osaat perustella, miksi derivaatat lisätään eikä sijoiteta ja miten
  yleislähetys vaikuttaa derivaatan muotoon.
- Osaat kertoa, miksi softmax ja ristientropia lasketaan yhtenä
  operaationa.
- Osaat verrata käänteistä ja etenevää moodia ja perustella, kumpaa
  neuroverkon opetus tarvitsee.
