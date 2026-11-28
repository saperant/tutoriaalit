# Tukivektorikone ja ytimet

Perseptroni tyytyi mihin tahansa erottavaan suoraan.
**Tukivektorikone** (support vector machine, SVM) valitsee suoran,
joka on mahdollisimman kaukana molemmista luokista. Menetelmä on
kiinnostava kahdesta syystä. Ratkaisu riippuu vain pienestä osasta
dataa, ja se riippuu datasta vain pisteiden välisten sisätulojen
kautta. Jälkimmäinen havainto johtaa **ydintemppuun**, jolla
lineaarisesta menetelmästä saadaan epälineaarinen ilman, että piirteitä
lasketaan.

## Suurin marginaali

Merkitään luokkia arvoilla $y_i = \pm 1$ ja luokitinta
$f(\mathbf{x}) = \mathbf{w}^{\mathsf T}\mathbf{x} + b$. Piste on oikein
luokiteltu, kun $y_i f(\mathbf{x}_i) > 0$. Skaalataan $\mathbf{w}$
niin, että lähimmillä pisteillä $y_i f(\mathbf{x}_i) = 1$. Silloin
luokkien väliin jäävän kaistan eli **marginaalin** leveys on
$2/\lVert\mathbf{w}\rVert$, ja suurin marginaali saadaan minimoimalla
$\lVert\mathbf{w}\rVert^2$.

Koska luokat menevät yleensä päällekkäin, rikkomukset sallitaan mutta
niistä sakotetaan. Tämä **pehmeän marginaalin** tehtävä on

$$\min_{\mathbf{w}, b}\; \tfrac12 \lVert \mathbf{w} \rVert^2 +
  C \sum_{i=1}^{n} \max\bigl(0,\; 1 - y_i f(\mathbf{x}_i)\bigr) .$$

Summan termi on **saranahäviö** (hinge loss): nolla, kun piste on
oikealla puolella marginaalin ulkopuolella, ja muuten lineaarisesti
kasvava. Tehtävä on siis jälleen häviö ja L2-regularisointi, ja `C` on
regularisoinnin käänteisluku kuten logistisessa regressiossa. Ero on
häviön muodossa: ristientropia ei ole koskaan tarkalleen nolla, joten
jokainen piste vaikuttaa ratkaisuun hieman. Saranahäviö on nolla
kaikille selvästi oikein luokitelluille pisteille, eivätkä ne vaikuta
lainkaan.

## Duaali ja tukivektorit

Lagrangen kertojilla (taito *Differentiaali- ja integraalilaskenta*)
tehtävä muuttuu **duaalimuotoon**, jossa on yksi muuttuja $\alpha_i$
jokaista opetuspistettä kohden:

$$\max_{\boldsymbol\alpha}\; \sum_i \alpha_i - \tfrac12 \sum_{i,j}
  \alpha_i \alpha_j\, y_i y_j\, \mathbf{x}_i^{\mathsf T}\mathbf{x}_j,
  \qquad 0 \le \alpha_i \le C,\quad \sum_i \alpha_i y_i = 0 .$$

Painovektori on $\mathbf{w} = \sum_i \alpha_i y_i \mathbf{x}_i$, ja
ennuste uudelle pisteelle on

$$f(\mathbf{x}) = \sum_i \alpha_i y_i\, \mathbf{x}_i^{\mathsf T}\mathbf{x} + b .$$

Duaali on toisen asteen optimointitehtävä lineaarisin rajoittein.
Esimerkissä se ratkaistaan SciPyn yleisellä SQP-ratkaisijalla, mikä
riittää kymmenille pisteille. Scikit-learnin `SVC` käyttää tehtävään
erikoistunutta LIBSVM-kirjastoa.

```{.python tiedosto="esimerkit/10-duaali.py" osa="duaali"}
```

```{.python tiedosto="esimerkit/10-duaali.py" osa="lineaarinen"}
```

```{.tuloste tiedosto="esimerkit/10-duaali.odotettu" rivit="1-3"}
```

Suurin osa kertoimista $\alpha_i$ on nollia. Pisteet, joilla
$\alpha_i > 0$, ovat **tukivektoreita**: ne ovat marginaalin reunalla
tai sen väärällä puolella, ja ne yksin määräävät ratkaisun. Tässä niitä
on 8 pisteestä 40. Muut 32 pistettä voisi poistaa, eikä luokitin
muuttuisi. Viisi tukivektoria on ylärajalla $\alpha_i = C$: ne ovat
marginaalin sisällä tai väärällä puolella.

![Vasemmalla lineaarinen tukivektorikone: päätösraja, marginaalin
reunat ja ympyröidyt tukivektorit. Oikealla sama menetelmä RBF-ytimellä
aineistossa, jota suora ei
erota.](kuvat/svm.png){width=100%}

## Ydintemppu

Duaalissa ja ennusteessa data esiintyy *vain sisätuloina*
$\mathbf{x}_i^{\mathsf T}\mathbf{x}_j$. Jos piirteet korvataan
kantafunktioilla $\varphi(\mathbf{x})$, tarvitaan vain sisätulot
$\varphi(\mathbf{x}_i)^{\mathsf T}\varphi(\mathbf{x}_j)$. **Ydin**
(kernel) on funktio $K(\mathbf{x}, \mathbf{z})$, joka laskee tämän
sisätulon suoraan alkuperäisistä pisteistä muodostamatta piirteitä.

Esimerkiksi toisen asteen polynomiydin
$K(\mathbf{x}, \mathbf{z}) = (\mathbf{x}^{\mathsf T}\mathbf{z})^2$
vastaa kahdessa ulottuvuudessa piirteitä
$(x_1^2,\ \sqrt2\,x_1x_2,\ x_2^2)$:

```{.python tiedosto="esimerkit/10-ydin.py" osa="ydin"}
```

```{.tuloste tiedosto="esimerkit/10-ydin.odotettu"}
```

Sadalla piirteellä viidennen asteen piirreavaruudessa on 92 miljoonaa
termiä, mutta ydin lasketaan sadalla kertolaskulla ja yhdellä
potenssilla. Tärkein ydin on **RBF-ydin** (Gaussin ydin)

$$K(\mathbf{x}, \mathbf{z}) = \exp\bigl(-\gamma \lVert \mathbf{x} -
  \mathbf{z} \rVert^2\bigr),$$

jonka piirreavaruus on ääretönulotteinen. Sen arvo on 1 samalle
pisteelle ja lähestyy nollaa etäisyyden kasvaessa, joten se on
samankaltaisuuden mitta. Ennuste on tukivektorien painotettu äänestys,
jossa lähellä olevat tukivektorit painavat eniten. Tukivektorikone
RBF-ytimellä muistuttaa siis lähimpien naapurien menetelmää, jossa
naapurit ja niiden painot on valittu optimoimalla.

Duaalin ratkaisija ei muutu lainkaan: sille annetaan sisätulomatriisin
tilalle ydinmatriisi.

```{.python tiedosto="esimerkit/10-duaali.py" osa="ydin"}
```

```{.tuloste tiedosto="esimerkit/10-duaali.odotettu" rivit="4-6"}
```

Sisäkkäisiä renkaita ei voi erottaa suoralla: lineaarinen ydin jää
osuvuuteen 0,61, ja lähes kaikki 80 pistettä ovat tukivektoreita, mikä
on merkki huonosti sopivasta mallista. RBF-ytimellä osuvuus on 0,99
ja tukivektoreita 25.

RBF-ytimellä on kaksi hyperparametria. Kerroin $\gamma$ määrää yhden
tukivektorin vaikutusalueen: suuri $\gamma$ tekee rajasta
yksityiskohtaisen ja lopulta ulkomuistin, pieni tekee siitä sileän.
Kerroin $C$ määrää, kuinka paljon rikkomuksista sakotetaan. Ne valitaan
yhdessä ristiinvalidoinnilla logaritmisesta ruudukosta.

Ydintemppu ei rajoitu tukivektorikoneeseen. Harjanneregressio,
pääkomponenttianalyysi ja monet muut menetelmät voidaan kirjoittaa
sisätulojen avulla. Ytimen voi määritellä myös merkkijonoille ja
verkoille, joille piirrevektoria ei ole luontevaa muodostaa.

## Rajoitukset

Ydinmatriisissa on $n^2$ alkiota, ja opetusaika kasvaa suunnilleen
kuten $n^2$–$n^3$. Ydinmenetelmät sopivat siksi tuhansien tai
kymmenien tuhansien havaintojen aineistoille, eivät miljoonien.
Lineaarinen tukivektorikone (`LinearSVC`) skaalautuu suuriin
aineistoihin, mutta käyttäytyy silloin käytännössä kuten logistinen
regressio. Tukivektorikoneen pisteet eivät ole todennäköisyyksiä, ja ne
on kalibroitava erikseen, jos todennäköisyyksiä tarvitaan (luku 7).

Suurilla aineistoilla ydinmenetelmien paikan ovat ottaneet tehostetut
puut ja neuroverkot. Keskikokoisilla aineistoilla, joissa piirteitä on
paljon suhteessa havaintoihin, tukivektorikone on edelleen
kilpailukykyinen. Sen käsitteet, marginaali ja ydin, esiintyvät
laajasti muussa koneoppimisen teoriassa.

## Käytännössä

- **Vakioi piirteet aina.** Sekä marginaali että RBF-ydin perustuvat
  etäisyyksiin.
- **Kokeile ensin lineaarista ydintä tai logistista regressiota.** Jos
  ne riittävät, epälineaarista ydintä ei tarvita.
- **Hae $C$ ja $\gamma$ yhdessä** ruudukosta, jossa arvot ovat kymmenen
  potensseja, esimerkiksi $C \in 10^{-1} \dots 10^{3}$ ja
  $\gamma \in 10^{-4} \dots 10^{1}$.
- **Katso tukivektorien osuutta.** Jos lähes kaikki pisteet ovat
  tukivektoreita, malli on liian jäykkä, luokat menevät vahvasti
  päällekkäin tai $\gamma$ on liian suuri.
- **Varaudu opetusaikaan.** Yli sadantuhannen havainnon aineistolla
  valitse lineaarinen malli tai puumenetelmä.

## Itsearviointi

- Osaat määritellä marginaalin ja kirjoittaa pehmeän marginaalin
  tehtävän saranahäviön avulla.
- Osaat selittää, mitä tukivektorit ovat ja miksi muut pisteet eivät
  vaikuta ratkaisuun.
- Osaat perustella ydintempun: miksi sisätulon korvaaminen ytimellä
  vastaa piirremuunnosta.
- Osaat kuvata, miten $C$ ja $\gamma$ vaikuttavat RBF-ytimisen
  tukivektorikoneen päätösrajaan.
- Osaat kertoa, milloin tukivektorikone on hyvä valinta ja milloin ei.
