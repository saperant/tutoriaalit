# Perseptronista monikerrosverkkoon

Yksi neuroni laskee painotetun summan ja vie sen epälineaarisen
funktion läpi. Tämä luku näyttää, miksi yksi neuroni ei riitä, mitä
toinen kerros muuttaa ja mitä epälineaarisuudelta vaaditaan.

## Neuroni ja kerros

Taidon *Koneoppiminen* perseptroni ja logistinen regressio ovat yksi
neuroni: $a = g(\mathbf{w}^T\mathbf{x} + b)$. Perseptronissa $g$ on
kynnys, logistisessa regressiossa sigmoidi. **Kerros** on joukko
neuroneita, jotka saavat saman syötteen. Kun neuronien painovektorit
kootaan matriisin $W$ sarakkeiksi, koko kerros koko erälle on yksi
matriisitulo:

$$A = g(XW + \mathbf{b}) .$$

Jos $X$ on $n \times d$ ja kerroksessa on $m$ neuronia, $W$ on
$d \times m$, $\mathbf{b}$ on $m$-pituinen ja $A$ on $n \times m$.
Funktio $g$ lasketaan alkioittain. **Monikerrosverkko** (engl. multilayer
perceptron, MLP) on näiden yhdistelmä: edellisen kerroksen ulostulo on
seuraavan syöte.

$$A_0 = X, \qquad A_l = g(A_{l-1} W_l + \mathbf{b}_l), \qquad
  l = 1, \dots, K .$$

Ensimmäistä ja viimeistä lukuun ottamatta kerrokset ovat
**piilokerroksia**: niiden arvoille ei ole opetusdatassa oikeaa
vastausta. Viimeinen kerros jätetään yleensä ilman aktivointifunktiota.
Sen ulostulo on regressiossa ennuste ja luokittelussa logitit, joista
softmax tekee todennäköisyydet.

```{.dot otsikko="Monikerrosverkko funktioiden yhdistelmänä (periaatekuva). Jokainen laatikko on matriisitulo, vakiotermin lisäys ja aktivointifunktio." leveys="88%"}
digraph {
  rankdir=LR; nodesep=0.3; ranksep=0.35;
  node [shape=box];
  x [label="syöte X\nn × d", shape=plaintext];
  k1 [label="kerros 1\ng(X W₁ + b₁)"];
  k2 [label="kerros 2\ng(A₁ W₂ + b₂)"];
  k3 [label="lähtökerros\nA₂ W₃ + b₃"];
  y [label="logitit\nn × K", shape=plaintext];
  x -> k1;
  k1 -> k2 [label="A₁"];
  k2 -> k3 [label="A₂"];
  k3 -> y;
}
```

Verkon **leveys** on kerroksen neuronien määrä ja **syvyys** kerrosten
määrä. Parametreja on kerroksessa $dm + m$, joten leveiden kerrosten
välinen matriisi hallitsee määrää: kerros 1000 → 1000 sisältää miljoona
painoa.

## Miksi yksi kerros ei riitä: XOR

Yksi neuroni jakaa syöteavaruuden kahtia suoralla (tasolla). Funktiota
XOR, joka on tosi täsmälleen silloin kun syötteistä yksi on tosi, ei voi
esittää näin: pisteet $(0,1)$ ja $(1,0)$ ovat suoran samalla puolella
vain, jos myös $(0,0)$ tai $(1,1)$ on. Tarkistetaan käymällä läpi
tiheä joukko suoria:

```{.python tiedosto="esimerkit/02-xor.py" osa="lineaarinen"}
```

Kaksi piiloneuronia riittää. Molemmat laskevat summan $x_1 + x_2$, mutta
eri kynnyksellä: ensimmäinen aktivoituu, kun vähintään yksi syöte on
tosi, toinen vasta, kun molemmat ovat. Lähtö vähentää jälkimmäisen
kahdesti.

```{.python tiedosto="esimerkit/02-xor.py" osa="verkko"}
```

```{.tuloste tiedosto="esimerkit/02-xor.odotettu" rivit="1-7"}
```

![XOR syöteavaruudessa ja piilokerroksen jälkeen. Piilokerros kuvaa pisteet (0,1) ja (1,0) samaan paikkaan, ja luokat erottuvat suoralla.](kuvat/xor.png){width=68%}

Piilokerros ei siis ratkaise tehtävää itse. Se muuttaa koordinaatiston
sellaiseksi, että viimeisen kerroksen lineaarinen malli riittää. Sama
tapahtui johdannon kaarille, ja sama tapahtuu jokaisessa verkossa:
kaikki kerrokset viimeistä lukuun ottamatta ovat piirremuunnos.

## Aktivointifunktio on välttämätön

Ilman funktiota $g$ kerrosten pinoaminen ei lisää mitään, koska
lineaaristen kuvausten yhdistelmä on lineaarinen:

$$(XW_1 + \mathbf{b}_1) W_2 + \mathbf{b}_2
  = X (W_1 W_2) + (\mathbf{b}_1 W_2 + \mathbf{b}_2) .$$

Esimerkki tarkistaa tämän satunnaisilla matriiseilla:

```{.tuloste tiedosto="esimerkit/02-xor.odotettu" rivit="9-9"}
```

Tuhatkerroksinen verkko ilman aktivointifunktiota on siis yksi
lineaarinen malli. Epälineaarisuus on se, mikä tekee syvyydestä
hyödyllisen. Kolme funktiota kattaa lähes kaiken käytön:

| Funktio | Kaava | Derivaatta | Käyttö |
|---|---|---|---|
| sigmoidi | $\sigma(z) = 1/(1+e^{-z})$ | $\sigma(1-\sigma)$, enintään 0,25 | portit ja todennäköisyydet |
| tanh | $\tanh z$ | $1 - \tanh^2 z$, enintään 1 | takaisinkytketyt verkot, pienet verkot |
| ReLU | $\max(0, z)$ | 0 tai 1 | piilokerrosten oletus |

![Aktivointifunktiot ja niiden derivaatat. Sigmoidin ja tanh:n derivaatta lähestyy nollaa, kun syöte on itseisarvoltaan suuri: neuroni on kyllästynyt.](kuvat/aktivoinnit.png){width=80%}

Derivaatalla on väliä, koska takaisinlevitys (luku 3) kertoo
gradientin jokaisessa kerroksessa aktivointifunktion derivaatalla.
Sigmoidin derivaatta on enintään 0,25, joten kymmenen kerroksen
jälkeen gradientista on jäljellä korkeintaan $0{,}25^{10} \approx 10^{-6}$.
ReLU:n (engl. rectified linear unit) derivaatta on aktiivisella
puolella tasan 1, eikä se kyllästy. Tämä on tärkein syy sen asemaan.
Haittapuoli on, että neuroni, jonka summa on negatiivinen kaikilla
syötteillä, saa aina gradientin nolla eikä enää opi ("kuollut" neuroni).
Muunnelmat, joissa negatiivisella puolella on pieni kulmakerroin
(vuotava ReLU) tai sileä taitos (GELU), korjaavat tämän, ja jälkimmäinen
on tavallinen transformer-malleissa.

## Mitä verkko pystyy esittämään

**Universaali approksimaatiolause** sanoo, että yhden piilokerroksen
verkko voi approksimoida mitä tahansa jatkuvaa funktiota suljetulla ja
rajoitetulla alueella mielivaltaisen tarkasti, kun piiloneuroneita on
tarpeeksi. Intuitio: jokainen tanh-neuroni on yksi pehmeä porras, jonka
paikan ja jyrkkyyden määräävät $w$ ja $b$. Riittävän monesta portaasta
voi summata minkä tahansa käyrän, samaan tapaan kuin paloittain
vakiofunktio approksimoi integroitavaa funktiota.

Kokeillaan tätä erottamalla esityskyky opetuksesta. Piilokerroksen
painot arvotaan, ja vain viimeinen kerros sovitetaan. Se on lineaarinen
tehtävä, jonka harjanneregressio ratkaisee tarkasti:

```{.python tiedosto="esimerkit/02-approksimaatio.py" osa="sovitus"}
```

```{.python tiedosto="esimerkit/02-approksimaatio.py" osa="ajo"}
```

```{.tuloste tiedosto="esimerkit/02-approksimaatio.odotettu"}
```

![Yhden piilokerroksen sovitus kolmella leveydellä. Sovitusvälillä (tausta) 16 ja 64 neuronia seuraavat kohdetta. Välin ulkopuolella jokainen malli tekee jotain muuta.](kuvat/approksimaatio.png){width=82%}

Sovitusvälillä virhe pienenee leveyden kasvaessa, kuten lause lupaa.
Kuvasta näkyy kaksi lauseen rajaa, jotka on syytä muistaa:

- **Lause koskee aluetta, jolta dataa on.** Välin ulkopuolella verkko
  ei jatka siniaaltoa, vaan tekee jotain, minkä sen portaat sattuvat
  määräämään. Neuroverkko interpoloi. Ekstrapolointiin ei ole takuuta.
- **Lause on olemassaolotulos.** Se ei kerro, kuinka monta neuronia
  tarvitaan, eikä sitä, löytääkö gradienttimenetelmä hyvät painot.
  Tässä viimeinen kerros ratkaistiin suoraan. Kun kaikki painot
  opetetaan, tehtävä ei ole enää konveksi.

## Miksi syvyys

Jos yksi piilokerros riittää periaatteessa, miksi verkot ovat syviä?
Koska syvä verkko esittää monet funktiot paljon pienemmällä
parametrimäärällä. Kerrokset rakentavat edellisten päälle: kuvassa
ensimmäinen kerros tunnistaa reunoja, toinen reunojen yhdistelmiä,
kolmas osia. Jokaista välitulosta käytetään uudelleen monessa
myöhemmässä piirteessä. Yhden kerroksen verkon pitäisi esittää jokainen
yhdistelmä erikseen, ja joillekin funktioille tarvittava leveys kasvaa
eksponentiaalisesti syvyyden korvaamiseksi.

Syvyyden hinta on opetuksen vaikeus: gradientin on kuljettava kaikkien
kerrosten läpi. Luvut 5 ja 6 käsittelevät keinoja, joilla tämä saadaan
toimimaan.

## Käytännössä

- **Piilokerrosten oletusaktivointi on ReLU** tai sen sileä muunnelma.
  Sigmoidia käytetään lähdössä, kun tarvitaan todennäköisyys, ja
  porteissa (luku 9).
- **Viimeinen kerros jätetään lineaariseksi.** Softmax tai sigmoidi
  lasketaan häviön yhteydessä, jolloin se on numeerisesti vakaa
  (luku 4).
- **Vakioi syötteet.** Aktivointifunktiot toimivat nollan lähellä:
  pikselit välille 0–1 tai piirteet nollakeskiarvoisiksi ja
  yksikkövarianssiin, kuten taidossa *Koneoppiminen*.
- **Aloita pienestä.** Yksi tai kaksi piilokerrosta ja muutama kymmenen
  neuronia riittää yllättävän moneen taulukkomuotoiseen tehtävään, ja
  pieni verkko on helppo saada toimimaan.
- **Älä oleta ekstrapolointia.** Tarkista, että käytön aikaiset syötteet
  ovat samalta alueelta kuin opetusdata.

## Itsearviointi

- Osaat kirjoittaa monikerrosverkon eteenpäin kulun matriisimuodossa ja
  laskea sen parametrien määrän.
- Osaat perustella, miksi XOR ei ratkea yhdellä neuronilla, ja rakentaa
  käsin kahden kerroksen verkon, joka ratkaisee sen.
- Osaat näyttää, että kerrokset ilman aktivointifunktiota supistuvat
  yhdeksi lineaariseksi kerrokseksi.
- Osaat vertailla sigmoidia, tanh:ta ja ReLU:ta derivaatan
  käyttäytymisen perusteella.
- Osaat kertoa, mitä universaali approksimaatiolause lupaa ja mitä se
  jättää lupaamatta.
