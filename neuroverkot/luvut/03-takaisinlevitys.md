# Takaisinlevitys

Gradienttimenetelmä tarvitsee häviön derivaatan jokaisen painon
suhteen. Verkossa painoja on tuhansista miljardeihin, ja häviö riippuu
niistä monen kerroksen läpi. **Takaisinlevitys** (engl. backpropagation)
laskee kaikki derivaatat yhdellä kululla verkon läpi lopusta alkuun.
Se on ketjusääntö, jossa välitulokset käytetään uudelleen.

## Ketjusääntö laskentagraafissa

Aloitetaan yhdestä neuronista ja neliövirheestä. Lasku hajotetaan
alkeisoperaatioiksi, joista jokaisella on nimi:

$$z = wx + b, \qquad a = \tanh z, \qquad e = a - y, \qquad L = e^2 .$$

```{.dot otsikko="Laskentagraafi yhdelle neuronille (periaatekuva). Eteenpäin kulkevat arvot, taaksepäin häviön derivaatat." leveys="80%"}
digraph {
  rankdir=LR; nodesep=0.25; ranksep=0.4;
  node [shape=box];
  w [shape=plaintext]; x [shape=plaintext]; b [shape=plaintext];
  y [shape=plaintext];
  z [label="z = w x + b"];
  a [label="a = tanh z"];
  e [label="e = a − y"];
  L [label="L = e²"];
  w -> z; x -> z; b -> z;
  z -> a -> e -> L;
  y -> e;
}
```

**Eteenpäin kulku** laskee arvot vasemmalta oikealle ja tallettaa
välitulokset:

```{.python tiedosto="esimerkit/03-ketjusaanto.py" osa="eteen"}
```

**Taaksepäin kulku** lähtee häviöstä, jonka derivaatta itsensä suhteen
on 1, ja etenee oikealta vasemmalle. Jokaisessa solmussa seuraajalta
saatu derivaatta kerrotaan solmun omalla, paikallisella derivaatalla:

$$\frac{\partial L}{\partial z}
  = \frac{\partial L}{\partial a} \cdot \frac{\partial a}{\partial z}
  = \frac{\partial L}{\partial a} \, (1 - a^2) .$$

```{.python tiedosto="esimerkit/03-ketjusaanto.py" osa="taakse"}
```

Jokainen rivi tarvitsee vain kaksi asiaa: edellisellä rivillä lasketun
derivaatan ja eteenpäin kulussa talletetun arvon. Solmun ei tarvitse
tietää, mitä graafin muissa osissa tapahtuu. Tämä paikallisuus on syy
siihen, että sama menetelmä toimii mille tahansa verkolle.

Tulos tarkistetaan numeerisesti keskeisdifferenssillä
$(L(w + \varepsilon) - L(w - \varepsilon)) / 2\varepsilon$, joka on
derivaatan määritelmä pienellä mutta äärellisellä askeleella:

```{.tuloste tiedosto="esimerkit/03-ketjusaanto.odotettu"}
```

Differenssi tarvitsee kaksi häviön laskentaa jokaista parametria kohti.
Miljoonan parametrin verkolle se olisi kaksi miljoonaa eteenpäin kulkua
yhtä gradienttia varten. Takaisinlevitys saa kaikki derivaatat yhdellä
eteen- ja yhdellä taaksepäin kululla. Differenssi on silti korvaamaton
tarkistuskeino, ja siihen palataan alla.

Kun solmun arvoa käytetään useassa paikassa, sen derivaatta on kaikkia
reittejä pitkin tulevien derivaattojen summa. Tämä on usean muuttujan
ketjusääntö, ja se on ainoa lisäys, joka yleiseen graafiin tarvitaan.

## Yhden kerroksen derivaatat matriisimuodossa

Verkon kerros käsittelee kerralla koko erän: $Z = A_{\text{ed}} W +
\mathbf{b}$ ja $A = g(Z)$, missä $A_{\text{ed}}$ on edellisen kerroksen
ulostulo. Oletetaan, että seuraava kerros on jo antanut derivaatan
$\partial L / \partial A$, joka on samanmuotoinen matriisi kuin $A$.
Kerroksen on laskettava kolme asiaa: derivaatat omien parametriensa $W$
ja $\mathbf{b}$ suhteen sekä derivaatta syötteensä $A_{\text{ed}}$
suhteen, jonka se välittää edelliselle kerrokselle.

**Aktivointifunktio** toimii alkioittain, joten sen läpi kuljetaan
alkioittain kertomalla:

$$\Delta = \frac{\partial L}{\partial Z}
  = \frac{\partial L}{\partial A} \odot g'(Z) .$$

**Painot.** Kirjoitetaan summa auki: $z_{ij} = \sum_k a_{ik} w_{kj} +
b_j$, missä $i$ on havainto, $j$ kerroksen neuroni ja $k$ edellisen
kerroksen neuroni. Paino $w_{kj}$ vaikuttaa arvoihin $z_{ij}$ kaikilla
havainnoilla $i$, joten

$$\frac{\partial L}{\partial w_{kj}}
  = \sum_i \frac{\partial L}{\partial z_{ij}}
    \frac{\partial z_{ij}}{\partial w_{kj}}
  = \sum_i a_{ik} \, \Delta_{ij}
  \qquad\text{eli}\qquad
  \frac{\partial L}{\partial W} = A_{\text{ed}}^T \, \Delta .$$

**Vakiotermi** $b_j$ lisätään jokaiselle havainnolle, joten sen
derivaatta on $\Delta$:n sarakkeen summa: $\partial L / \partial b_j =
\sum_i \Delta_{ij}$.

**Syöte.** Arvo $a_{ik}$ vaikuttaa kaikkiin saman havainnon summiin
$z_{ij}$:

$$\frac{\partial L}{\partial a_{ik}} = \sum_j \Delta_{ij} \, w_{kj}
  \qquad\text{eli}\qquad
  \frac{\partial L}{\partial A_{\text{ed}}} = \Delta \, W^T .$$

Koko takaisinlevitys on näiden neljän kaavan toistoa kerros kerrallaan.
Kaavoja ei tarvitse muistaa ulkoa, sillä muodot määräävät ne:
$\partial L/\partial W$ on samanmuotoinen kuin $W$ ($d \times m$), ja
matriiseista $A_{\text{ed}}$ ($n \times d$) ja $\Delta$ ($n \times m$)
sen saa vain tulona $A_{\text{ed}}^T \Delta$.

**Lähtökerros.** Luokittelussa viimeisen kerroksen summat $Z$ ovat
logitteja, ja häviö on softmaxin ja ristientropian yhdistelmä.
Taidossa *Koneoppiminen* johdettiin, että sen derivaatta logittien
suhteen on ennustettujen ja oikeiden todennäköisyyksien erotus. Erän
keskiarvolle

$$\frac{\partial L}{\partial Z} = \frac{1}{n} (P - Y) ,$$

missä $P$ on softmaxin tulos ja $Y$ oikeat luokat yksi rivi yhdellä
ykkösellä. Tästä takaisinlevitys alkaa.

## Toteutus

Verkko tallettaa painomatriisit ja vakiotermit listoihin. Eteenpäin
kulku palauttaa kaikkien kerrosten ulostulot, koska taaksepäin kulku
tarvitsee ne:

```{.python tiedosto="esimerkit/03-takaisinlevitys.py" osa="verkko"}
```

Taaksepäin kulku on silmukka viimeisestä kerroksesta ensimmäiseen.
Muuttuja `delta` on $\partial L/\partial Z$ käsiteltävässä kerroksessa:

```{.python tiedosto="esimerkit/03-takaisinlevitys.py" osa="taakse"}
```

Koodissa on jokaista kaavaa kohti yksi rivi. Tanh:n derivaatta
$1 - a^2$ lasketaan talletetusta ulostulosta, joten summia $Z$ ei
tarvitse säilyttää.

## Gradientin tarkistus

Takaisinlevityksen virheet ovat salakavalia. Jos yhdestä kaavasta
puuttuu transpoosi tai kerroin, verkko usein oppii silti jotain,
vain huonommin. Siksi jokainen käsin kirjoitettu gradientti verrataan
differenssiin ennen käyttöä:

```{.python tiedosto="esimerkit/03-takaisinlevitys.py" osa="tarkistus"}
```

Vertailussa käytetään **suhteellista virhettä**, koska gradientin
alkiot ovat eri suuruusluokkaa. Askel $\varepsilon = 10^{-6}$ on
kompromissi: pienempi askel pienentäisi katkaisuvirhettä (luokkaa
$\varepsilon^2$), mutta kasvattaisi pyöristysvirhettä, kun kaksi lähes
yhtä suurta lukua vähennetään toisistaan (taito *Numeeriset
menetelmät*). Oikein toteutetulla gradientilla suhteellinen virhe on
kaksoistarkkuudella luokkaa $10^{-8}$. Jos se on $10^{-2}$, kaavassa on
virhe.

Tarkistus on hidas, joten se tehdään pienelle verkolle ja muutamalle
havainnolle. Se riittää: kaavavirhe näkyy pienessäkin verkossa.

## Opetus

Kun gradientti on oikein, opetus on stokastista gradienttimenetelmää
kuten taidossa *Koneoppiminen*: havainnot sekoitetaan joka epookilla,
ja jokaisen 32 havainnon erän jälkeen painoista vähennetään gradientti
kerrottuna askelpituudella 0,3.

```{.tuloste tiedosto="esimerkit/03-takaisinlevitys.odotettu"}
```

![Kahden piilokerroksen verkon opetus kaarille. Vasemmalla opetushäviö epookeittain (logaritminen asteikko), oikealla opitun luokan todennäköisyys ja päätösraja.](kuvat/takaisinlevitys.png){width=82%}

Häviökäyrä ei laske tasaisesti: mini-erien kohina ja suuri askelpituus
näkyvät piikkeinä. Suunta on silti selvä. Luku 5 käsittelee, mistä
piikit tulevat ja miten niitä hallitaan.

## Mitä takaisinlevitys maksaa

- **Aika.** Taaksepäin kulku tekee jokaisessa kerroksessa kaksi
  matriisituloa, eteenpäin kulku yhden. Häviö ja koko gradientti
  maksavat siis yhteensä noin kolmen eteenpäin kulun verran,
  parametrien määrästä riippumatta.
- **Muisti.** Jokaisen kerroksen ulostulo on säilytettävä taaksepäin
  kulkua varten. Opetuksen muistintarve kasvaa siksi verkon syvyyden ja
  erän koon tulona, kun pelkkä ennustaminen tarvitsee vain yhden
  kerroksen ulostulon kerrallaan. Tämä on tavallisin syy siihen, että
  opetus ei mahdu muistiin, vaikka ennustaminen mahtuu.

## Käytännössä

- **Tarkista jokainen uusi gradientti differenssillä.** Pieni verkko,
  muutama havainto, kaksoistarkkuus, suhteellinen virhe. Jätä tarkistus
  testiksi.
- **Kirjoita muodot näkyviin.** Useimmat virheet ovat väärä transpoosi
  tai summa väärän akselin yli, ja ne paljastuvat taulukoiden muodoista.
- **Kokeile ylisovittaa yksi erä.** Jos verkko ei saa häviötä lähelle
  nollaa kymmenellä havainnolla, vika on koodissa eikä datassa.
- **Tarkista häviön alkuarvo.** Satunnaisesti alustetun $K$ luokan
  luokittimen ristientropian pitää olla lähellä arvoa $\ln K$.
- **Käsin ei johdeta kuin kerran.** Kun periaate on selvä, derivointi
  annetaan koneelle. Seuraava luku tekee sen.

## Itsearviointi

- Osaat piirtää pienen lausekkeen laskentagraafin ja laskea siitä
  derivaatat taaksepäin kulkemalla.
- Osaat johtaa kerroksen $Z = AW + \mathbf{b}$ derivaatat $W$:n,
  $\mathbf{b}$:n ja $A$:n suhteen ja tarkistaa ne matriisien muodoista.
- Osaat toteuttaa monikerrosverkon takaisinlevityksen NumPylla.
- Osaat kirjoittaa gradientin numeerisen tarkistuksen ja tulkita
  suhteellisen virheen suuruusluokan.
- Osaat selittää, miksi opetus tarvitsee enemmän muistia kuin
  ennustaminen.
