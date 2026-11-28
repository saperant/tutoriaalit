# Lineaarinen regressio ja piirteet

Lineaarinen regressio on koneoppimisen perusmalli. Se on usein riittävä,
sen kertoimet voi tulkita, ja lähes jokainen myöhempi menetelmä on sen
laajennus. Yhden selittäjän suora, kertoimien luottamusvälit ja
jäännösten tarkastelu on käsitelty taidossa *Todennäköisyys ja
tilastot*, ja pienimmän neliösumman ratkaisu matriisihajotelmilla
taidossa *Lineaarialgebra*. Tässä luvussa malli yleistetään usealle
piirteelle ja näytetään, miten *piirteiden valinta* tekee lineaarisesta
mallista joustavan.

## Malli ja ratkaisu

Ennuste on piirteiden painotettu summa ja vakiotermi:

$$\hat y = w_1 x_1 + \dots + w_d x_d + b = \mathbf{w}^{\mathsf T}\mathbf{x} + b.$$

Vakiotermi käsitellään lisäämällä piirrematriisiin ykkösten sarake,
jolloin ennusteet kaikille havainnoille ovat $\hat{\mathbf{y}} =
A\mathbf{w}$. Empiirinen riski neliöhäviöllä on

$$\hat R(\mathbf{w}) = \frac1n \lVert A\mathbf{w} - \mathbf{y} \rVert^2 .$$

Se on $\mathbf{w}$:n toisen asteen funktio, jonka gradientti on
$\frac2n A^{\mathsf T}(A\mathbf{w} - \mathbf{y})$. Gradientin nollakohta
antaa **normaaliyhtälöt** $A^{\mathsf T}A\,\mathbf{w} =
A^{\mathsf T}\mathbf{y}$. Niitä ei ratkaista sellaisenaan, koska
$A^{\mathsf T}A$:n ehtoluku on $A$:n ehtoluvun neliö (taito *Numeeriset
menetelmät*). NumPyn `lstsq` ja scikit-learnin `LinearRegression`
käyttävät singulaariarvohajotelmaa.

Esimerkissä ennustetaan omakotitalon vuotuinen lämmitysenergia
pinta-alasta, rakennusvuodesta ja sisälämpötilasta.

```{.python tiedosto="esimerkit/03-regressio.py" osa="sovitus"}
```

```{.python tiedosto="esimerkit/03-regressio.py" osa="tulos"}
```

```{.python tiedosto="esimerkit/03-regressio.py" osa="kirjasto"}
```

```{.tuloste tiedosto="esimerkit/03-regressio.odotettu" rivit="1-3"}
```

Aineisto on tehty kertoimilla 95, −60 ja 900, ja sovitus löytää ne
200 havainnosta kohtuullisella tarkkuudella. **Selitysaste** $R^2$ on
se osuus vasteen varianssista, jonka malli selittää: 1 on täydellinen
ja 0 yhtä hyvä kuin keskiarvon ennustaminen. Tässä se lasketaan
testijoukosta. Opetusjoukosta laskettu $R^2$ kasvaa aina, kun
piirteitä lisätään, joten se ei kerro mallin hyvyydestä.

## Kertoimien tulkinta

Kerroin kertoo, kuinka paljon ennuste muuttuu, kun piirre kasvaa
yhdellä yksiköllä *ja muut piirteet pysyvät ennallaan*. Kertoimen
suuruus riippuu yksiköstä: lämpötilan kerroin 1012 näyttää suurimmalta,
mutta lämpötila vaihtelee aineistossa vain muutaman asteen.
Vertailukelpoisiksi kertoimet saadaan **vakioimalla** piirteet eli
vähentämällä keskiarvo ja jakamalla keskihajonnalla.

```{.python tiedosto="esimerkit/03-regressio.py" osa="vakiointi"}
```

```{.tuloste tiedosto="esimerkit/03-regressio.odotettu" rivit="4-4"}
```

Vakioituna pinta-ala on selvästi tärkein: yhden keskihajonnan muutos
siinä muuttaa ennustetta 4062 kWh.

Tulkinnassa on kolme rajoitusta:

- **Korreloivat piirteet.** Jos kaksi piirrettä kulkee lähes yhdessä
  (pinta-ala ja huoneluku), data ei kerro, kumpi vaikuttaa. Kertoimet
  voivat olla suuria ja vastakkaismerkkisiä, ja ne muuttuvat paljon
  pienestä datan muutoksesta. Ennuste voi silti olla hyvä. Ilmiö näkyy
  piirrematriisin suurena ehtolukuna, ja luvun 5 regularisointi hillitsee
  sitä.
- **Puuttuvat piirteet.** Kerroin sisältää myös kaikkien niiden
  mallista puuttuvien tekijöiden vaikutuksen, jotka korreloivat piirteen
  kanssa.
- **Kausaalisuus.** Kerroin kuvaa yhteisvaihtelua aineistossa. Se ei
  kerro, mitä tapahtuu, jos piirrettä muutetaan. Syy-seuraussuhteen
  osoittaminen vaatii kokeen, kuten taidon *Todennäköisyys ja tilastot*
  A/B-testi.

## Piirteet ja kantafunktiot

Malli on lineaarinen *kertoimissaan*, ei välttämättä alkuperäisissä
muuttujissa. Piirteeksi käy mikä tahansa syötteestä laskettu luku:
$x^2$, $\log x$, $\sin x$ tai kahden muuttujan tulo. Luvun 2
polynomisovitus oli lineaarista regressiota piirteillä $x, x^2, \dots$
Tällaisia syötteen muunnoksia kutsutaan **kantafunktioiksi**.

Esimerkissä ennustetaan kiinteistön päivittäistä sähkönkulutusta
vuodenpäivästä ja tiedosta, onko päivä viikonloppu.

```{.python tiedosto="esimerkit/03-kantafunktiot.py" osa="piirteet"}
```

```{.python tiedosto="esimerkit/03-kantafunktiot.py" osa="vertailu"}
```

```{.tuloste tiedosto="esimerkit/03-kantafunktiot.odotettu"}
```

![Arkipäivien ja viikonloppujen kulutus sekä kahden mallin ennuste
arkipäivälle. Päivän numero sellaisenaan antaa suoran, joka ei voi
seurata vuodenaikaa.](kuvat/kantafunktiot.png){width=72%}

Päivän numero 0–364 sellaisenaan on huono piirre kahdesta syystä.
Kulutus ei kasva tai vähene tasaisesti vuoden mittaan, ja vuoden
viimeinen ja ensimmäinen päivä ovat mallin mielestä kaukana toisistaan,
vaikka ne ovat peräkkäiset. Sini ja kosini samasta kulmasta korjaavat
molemmat: ne ovat jaksollisia, ja niiden lineaarikombinaatio on
siniaalto, jonka vaiheen sovitus valitsee. Virhe putoaa 88 kWh:sta
kohinan tasolle 25 kWh. Malli on sama, ja vain piirteet vaihtuivat.

Yleisimmät piirremuunnokset:

| Tilanne | Muunnos |
|---|---|
| Jaksollinen suure (kellonaika, kulma, vuodenpäivä) | sini ja kosini jaksosta |
| Luokkamuuttuja (väri, laitemalli) | yksi 0/1-sarake luokkaa kohden (one-hot) |
| Vino, positiivinen suure (hinta, tulo, viive) | logaritmi |
| Käyrä riippuvuus | polynomi, splini tai paloittain vakio |
| Kahden piirteen yhteisvaikutus | piirteiden tulo |

Luokkamuuttujaa ei koodata numeroin 1, 2, 3, koska se väittäisi luokkien
olevan järjestyksessä ja tasavälein. Yksi sarake luokkaa kohden antaa
jokaiselle luokalle oman kertoimen.

Piirteiden suunnittelu on usein tehokkain tapa parantaa mallia, koska
siinä tuodaan mukaan tietoa, jota datassa ei ole: sähkönkulutus
noudattaa vuodenaikaa. Vastapainona jokainen lisätty piirre lisää
joustavuutta ja ylisovituksen riskiä, ja siksi piirteetkin valitaan
validointijoukolla.

## Käytännössä

- **Aloita lineaarisesta mallista.** Se on nopea, sen virheet on
  helppo ymmärtää, ja se on perustaso, johon muita verrataan.
- **Piirrä jäännökset** ennustetta ja jokaista piirrettä vastaan.
  Käyrä kuvio jäännöksissä kertoo puuttuvasta kantafunktiosta.
- **Vakioi piirteet**, kun vertaat kertoimia, käytät regularisointia
  (luku 5) tai gradienttimenetelmää (luku 4). Laske keskiarvo ja
  keskihajonta vain opetusjoukosta.
- **Älä tulkitse korreloivien piirteiden kertoimia erikseen.** Katso
  piirteiden korrelaatiomatriisi ja ehtoluku ennen tulkintaa.
- **Älä ekstrapoloi.** Lineaarinen malli jatkaa suoraa ja polynomi
  karkaa heti opetusdatan alueen ulkopuolella.
- **Kirjaa piirremuunnokset koodiin**, ei käsin tehtyyn taulukkoon,
  jotta sama muunnos tehdään ennustettaessa. Luvun 13 putki tekee tämän.

## Itsearviointi

- Osaat kirjoittaa lineaarisen regression matriisimuodossa ja johtaa
  normaaliyhtälöt gradientin nollakohdasta.
- Osaat sovittaa usean piirteen mallin NumPylla ja scikit-learnilla ja
  laskea RMSE:n ja selitysasteen testijoukosta.
- Osaat tulkita kertoimen ja kertoa, miksi vakiointi tarvitaan
  kertoimien vertailuun.
- Osaat selittää, miksi korreloivien piirteiden kertoimet ovat
  epäluotettavia.
- Osaat valita kantafunktiot jaksolliselle suureelle,
  luokkamuuttujalle ja käyrälle riippuvuudelle.
