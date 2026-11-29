# Pelit ja vastustajahaku

Tähän asti agentti on ollut ympäristössään yksin. Pelissä vastapuoli
valitsee joka toisen siirron ja pyrkii päinvastaiseen tulokseen, joten
ratkaisu ei ole polku vaan **strategia**: siirto jokaiseen tilanteeseen,
johon vastustaja voi pelin viedä. Tässä luvussa lasketaan pelipuun arvo
minimaxilla, karsitaan puusta suurin osa alfa–beeta-menetelmällä ja
mitataan, kuinka paljon siirtojen järjestys vaikuttaa.

## Peli hakuongelmana

Käsitellään kahden pelaajan vuoropohjaisia **nollasummapelejä**, joissa
molemmat näkevät koko tilanteen eikä sattumaa ole: ristinolla, neljän
suora, tammi, shakki ja go. Nollasumma tarkoittaa, että toisen voitto
on toisen tappio, joten yksi luku riittää kuvaamaan lopputuloksen.
Pelaajat nimetään arvon mukaan: MAX pyrkii suureen arvoon, MIN pieneen.

```{.python tiedosto="esimerkit/kirjasto/pelit.py" osa="peli"}
```

## Minimax

**Minimax-arvo** on pelin tulos, kun molemmat pelaavat parhaalla
mahdollisella tavalla. Se määritellään rekursiivisesti: lopputilan
arvo on pelin tulos, MAXin vuorolla arvo on seuraajien arvojen
maksimi ja MINin vuorolla minimi.

```{.python tiedosto="esimerkit/kirjasto/pelit.py" osa="minimax"}
```

Algoritmi on syvyyshaku koko pelipuun läpi. Ristinollassa se on vielä
mahdollista:

```{.python tiedosto="esimerkit/05-ristinolla.py" osa="puu"}
```

```{.tuloste tiedosto="esimerkit/05-ristinolla.odotettu" rivit="1-3"}
```

Pelin arvo on 0: virheettömässä pelissä ristinolla päättyy tasan.
Minimax kävi läpi 549 946 solmua. Tulos on takuu pahimman tapauksen
varalle: minimax-siirto varmistaa vähintään pelin arvon, pelasipa
vastustaja miten tahansa. Heikkoa vastustajaa vastaan jokin muu siirto
voisi tuottaa enemmän, mutta sitä minimax ei tavoittele.

```{.python tiedosto="esimerkit/05-ristinolla.py" osa="ottelu"}
```

```{.tuloste tiedosto="esimerkit/05-ristinolla.odotettu" rivit="4-6"}
```

## Alfa–beeta-karsinta

Suurin osa pelipuusta on turhaa. Kun MAX on jo löytänyt siirron, jonka
arvo on 5, ja toista siirtoa tutkiessaan huomaa, että MIN saa siinä
vastauksellaan arvon 3, loput MINin vastaukset eivät kiinnosta: haara
on joka tapauksessa huonompi kuin 5. **Alfa–beeta-karsinta** pitää
kirjaa kahdesta rajasta. **Alfa** on paras arvo, jonka MAX on polun
varrella jo varmistanut, ja **beeta** paras, jonka MIN on varmistanut.
Kun solmun arvo ei enää voi osua näiden väliin, sen loput lapset
jätetään tutkimatta.

```{.dot tiedosto="esimerkit/05-puu.odotettu" otsikko="Alfa–beeta pienessä puussa, lapset vasemmalta oikealle. Katkoviivalla piirretyt lehdet jäävät tutkimatta. Keskimmäisessä haarassa ensimmäinen lehti 3 riittää: haaran arvo on enintään 3, ja MAXilla on jo 5."}
```

Kaavio on esimerkin `05-puu.py` tuloste. Lehtien arvot ovat:

```{.python tiedosto="esimerkit/05-puu.py" osa="puu"}
```

Karsinta ei muuta tulosta: juuren arvo on täsmälleen sama kuin
minimaxilla, koska karsitut solmut eivät olisi voineet vaikuttaa
siihen. Toteutus on minimax kahdella lisäparametrilla:

```{.python tiedosto="esimerkit/kirjasto/pelit.py" osa="alfabeeta"}
```

Ristinollassa karsinta pudotti solmujen määrän 549 946:sta 18 297:ään
ja järkevä siirtojärjestys (keskiruutu, kulmat, reunat) edelleen
7 275:een.

## Paras ja huonoin tapaus

Karsinnan teho riippuu siitä, missä järjestyksessä siirrot tutkitaan.
Olkoon haarautumiskerroin $b$ ja syvyys $d$, jolloin minimax tutkii
$b^d$ lehteä.

**Huonoin tapaus.** Jos jokaisessa solmussa paras siirto tutkitaan
viimeisenä, rajat eivät koskaan tiukkene ajoissa eikä mitään karsita:
$b^d$ lehteä kuten minimaxilla.

**Paras tapaus.** Jos paras siirto tutkitaan aina ensin, tutkittavia
lehtiä on
$$b^{\lceil d/2 \rceil} + b^{\lfloor d/2 \rfloor} - 1 \approx
2\,b^{d/2}.$$
Perustelu: osoittaakseen, että juuren arvo on $v$, MAXin täytyy
näyttää yksi oma siirto, jolla arvo on vähintään $v$, mutta jokaista
MINin vastausta vastaan. Omissa solmuissa riittää siis yksi lapsi ja
vastustajan solmuissa tarvitaan kaikki $b$; puu haarautuu vain joka
toisella tasolla. Sama pätee toisin päin ylärajalle.

Eksponentti puolittuu: samassa ajassa haku ulottuu kaksi kertaa niin
syvälle. Tehollinen haarautumiskerroin putoaa arvosta $b$ arvoon
$\sqrt{b}$, shakissa noin 35:stä kuuteen.

Mittaus tehdään neljän suoralla 5 × 4 -laudalla. Nappula pudotetaan
sarakkeeseen, ja neljä omaa peräkkäin vaaka-, pysty- tai
vinosuunnassa voittaa. Peli on kirjaston luokka `NeljanSuora`, joka
toteuttaa saman rajapinnan kuin ristinolla. Siirrot järjestetään
arviointifunktiolla, joka esitellään seuraavassa kohdassa:

```{.python tiedosto="esimerkit/05-nelja.py" osa="jarjestys"}
```

```{.python tiedosto="esimerkit/05-nelja.py" osa="mittaus"}
```

```{.tuloste tiedosto="esimerkit/05-nelja.odotettu" rivit="1-5"}
```

![Tutkittujen solmujen määrä hakusyvyyden mukaan. Suoran
kulmakerroin logaritmisella asteikolla on tehollinen
haarautumiskerroin: hyvä järjestys loiventaa
sitä.](kuvat/karsinta.png){width=58%}

Syvyydellä 8 minimax tutkii 459 009 solmua ja hyvin järjestetty
alfa–beeta 6 178, eli 1,3 prosenttia. Huonoimmalla järjestyksellä
solmuja on lähes nelinkertainen määrä parhaaseen verrattuna. Edes se
ei ole teoreettinen pahin tapaus, koska arviointifunktio ei ole
täydellinen kumpaankaan suuntaan. Ideaalitapauksen lehtimäärä olisi
$2 \cdot 5^4 - 1 = 1\,249$.

Käytännön peliohjelmat saavat hyvän järjestyksen **iteratiivisella
syvennyksellä**: haku ajetaan ensin syvyydelle 1, sitten 2 ja niin
edelleen, ja edellisen kierroksen paras siirto tutkitaan seuraavalla
ensimmäisenä. Samalla haun voi keskeyttää milloin tahansa ja pelata
viimeksi valmistuneen kierroksen siirron. Lisäksi **transpositiotaulu** tallettaa jo tutkittujen
asemien arvot, koska sama asema syntyy usealla siirtojärjestyksellä.

## Syvyysraja ja arviointifunktio

Isossa pelissä puuta ei voi tutkia loppuun. Haku katkaistaan
syvyysrajaan, ja lehden arvoksi otetaan **arviointifunktion**
(*evaluation function*) antama luku: heuristinen arvio siitä, kumpi
on voitolla. Neljän suorassa lasketaan avoimet suorat, joissa on vain
toisen pelaajan nappuloita. Lista `IKKUNAT` sisältää laudan kaikki
neljän ruudun suorat:

```{.python tiedosto="esimerkit/kirjasto/pelit.py" osa="arvio"}
```

Arvio pidetään avoimella välillä $(-1, 1)$, jotta varma voitto tai
tappio on aina arviota vahvempi. Arviointifunktio on pelien
heuristiikka, mutta takuuta siitä ei seuraa: syvyysrajoitettu haku
laskee tarkasti väärän pelin, jossa arvio on totuus. Syvempi haku
korjaa arvion virheitä, koska todelliset voitot ja tappiot tulevat
näkyviin:

```{.python tiedosto="esimerkit/05-nelja.py" osa="ottelu"}
```

```{.tuloste tiedosto="esimerkit/05-nelja.odotettu" rivit="6-9"}
```

Yhden siirron haku häviää satunnaiselle pelaajalle viisi peliä
60:stä; kahden siirron haku näkee vastustajan välittömän voittosiirron,
torjuu sen ja häviää enää yhden. Kiinteän syvyysrajan heikkous on **horisontti-ilmiö**:
haku voi lykätä väistämätöntä tappiota rajan taakse siirroilla,
jotka vain pahentavat asemaa. Siksi rajalla jatketaan hakua
levottomissa asemissa, esimerkiksi shakissa kesken lyöntisarjan.

Sattumaa sisältävissä peleissä puuhun lisätään sattumasolmut, joiden
arvo on lasten odotusarvo (*expectiminimax*). Piilotetun tiedon
pelit, kuten pokeri, vaativat toisenlaisia menetelmiä.

## Käytännössä

- **Panosta siirtojärjestykseen.** Se on halvin tapa syventää hakua:
  hyvä järjestys voi puolittaa eksponentin. Lyönnit, uhkaukset ja
  edellisen kierroksen paras siirto ensin.
- **Testaa karsinta minimaxia vasten.** Alfa–beetan on annettava
  sama arvo kuin minimaxin jokaisessa asemassa. Yhden merkin virhe
  rajoissa tuottaa ohjelman, joka pelaa melkein oikein.
- **Pidä arviointifunktio nopeana.** Se lasketaan jokaisessa lehdessä.
  Syvempi haku yksinkertaisella arviolla voittaa usein matalan haun
  hienolla arviolla.
- **Mittaa pelaamalla.** Muutos todetaan paremmaksi vain otteluilla,
  joissa on riittävästi pelejä ja aloitusvuoro vaihtuu.

## Itsearviointi

- Osaat laskea pienen pelipuun minimax-arvon ja selittää, mitä arvo
  takaa.
- Osaat toteuttaa alfa–beeta-karsinnan ja näyttää puusta, mitkä
  haarat karsiutuvat ja miksi tulos ei muutu.
- Osaat johtaa karsinnan parhaan ja huonoimman tapauksen ja selittää
  siirtojärjestyksen merkityksen.
- Osaat suunnitella arviointifunktion ja kuvata syvyysrajan
  aiheuttamat virheet.
