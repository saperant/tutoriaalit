# Gradienttimenetelmä

Lineaarisen regression minimi saatiin suljetussa muodossa, mutta se on
poikkeus. Logistiselle regressiolle (luku 6) ja useimmille muille
malleille kaavaa ei ole, ja kun havaintoja on miljoonia, edes
normaaliyhtälöiden muodostaminen ei ole käytännöllistä. Silloin häviö
minimoidaan iteratiivisesti. Gradienttimenetelmän perusajatus,
viivahaku ja Newtonin menetelmä on esitelty taidossa *Numeeriset
menetelmät*. Tässä luvussa menetelmää tarkastellaan koneoppimisen
kannalta: miten askelpituus valitaan, miksi piirteiden mittakaava
ratkaisee ja miksi gradientti kannattaa arvioida pienestä osasta dataa.

## Askel alamäkeen

Gradientti $\nabla \hat R(\mathbf{w})$ osoittaa suuntaan, jossa häviö
kasvaa nopeimmin. **Gradienttimenetelmä** siirtää parametreja
vastakkaiseen suuntaan:

$$\mathbf{w} \leftarrow \mathbf{w} - \eta\, \nabla \hat R(\mathbf{w}).$$

Kerroin $\eta$ on **askelpituus** eli oppimisnopeus (learning rate).
Neliöhäviölle, kun häviöksi otetaan $\frac{1}{2n}\lVert A\mathbf{w} -
\mathbf{y}\rVert^2$, gradientti on jäännösten ja piirteiden tulo:

```{.python tiedosto="esimerkit/04-gradientti.py" osa="gradientti"}
```

```{.python tiedosto="esimerkit/04-gradientti.py" osa="laskeutuminen"}
```

Neliöhäviö on **konveksi**: sillä on yksi minimi, ja riittävän pienellä
askeleella menetelmä päätyy siihen alkupisteestä riippumatta. Sama
pätee logistiselle regressiolle ja tukivektorikoneelle. Neuroverkkojen
häviö ei ole konveksi, ja siihen palataan taidossa *Neuroverkot ja
syväoppiminen*.

## Askelpituus ja ehtoluku

Häviön kaarevuuden kertoo toisten derivaattojen matriisi
$H = \frac1n A^{\mathsf T}A$. Sen suurin ominaisarvo $L$ on jyrkimmän
suunnan kaarevuus ja pienin ominaisarvo $\mu$ loivimman. Askelpituudella
on tarkka yläraja: menetelmä suppenee, kun $\eta < 2/L$, ja hajaantuu,
kun $\eta > 2/L$.

```{.python tiedosto="esimerkit/04-gradientti.py" osa="askel"}
```

```{.tuloste tiedosto="esimerkit/04-gradientti.odotettu" rivit="1-5"}
```

Liian pieni askel on hidas, sopiva nopea, lähellä rajaa menetelmä
heiluu laakson reunalta toiselle, ja rajan yli jokainen askel kasvattaa
virhettä. Käytännössä $L$:ää ei lasketa, vaan askelpituus valitaan
kokeilemalla: suurin arvo, jolla häviö vielä pienenee tasaisesti.

Askeleen rajoittaa jyrkin suunta, mutta loivimmassa suunnassa samalla
askeleella edetään hitaasti. Tarvittavien kierrosten määrä on
verrannollinen suhteeseen $\kappa = L/\mu$ eli matriisin $H$
**ehtolukuun**. Ehtoluku riippuu ennen kaikkea piirteiden mittakaavasta:

```{.python tiedosto="esimerkit/04-gradientti.py" osa="skaalaus"}
```

```{.tuloste tiedosto="esimerkit/04-gradientti.odotettu" rivit="6-7"}
```

Kun pinta-ala on neliömetreinä (20–120) ja huoneluku yksikköinä (1–6)
ja mukana on ykkösten sarake, ehtoluku on lähes 38 000, eikä menetelmä
ole perillä 200 000 kierroksen jälkeen. Vakioinnin jälkeen ehtoluku on
8 ja kierroksia tarvitaan 57. Data ja malli ovat samat, ja vain
koordinaatisto muuttui.

![Gradienttimenetelmän 30 ensimmäistä askelta häviön tasa-arvokäyrillä
(risti on minimi). Vasemmalla pinta-alapiirteen hajonta on nelinkertainen
huonelukuun verrattuna: polku heiluu jyrkässä suunnassa ja etenee
loivassa hitaasti. Oikealla piirteet on
vakioitu.](kuvat/gradientti.png){width=100%}

Vakiointi ei poista piirteiden välistä korrelaatiota, ja siksi
oikeankin kuvan käyrät ovat soikioita. Ehtoluvun vaikutuksen poistavat
toisen kertaluvun menetelmät (Newton, L-BFGS), joita scikit-learn
käyttää oletuksena logistisessa regressiossa. Ne sopivat, kun data
mahtuu muistiin ja parametreja on korkeintaan tuhansia.

## Stokastinen gradienttimenetelmä

Empiirinen riski on keskiarvo havaintojen häviöistä, joten myös sen
gradientti on keskiarvo. Keskiarvon voi arvioida otoksesta.
**Stokastinen gradienttimenetelmä** (SGD) laskee gradientin pienestä
satunnaisesta **erästä** (minibatch) ja päivittää parametrit heti. Yksi
läpikäynti koko aineistosta on **epookki**.

```{.python tiedosto="esimerkit/04-sgd.py" osa="sgd"}
```

Erän gradientti on harhaton mutta kohinainen arvio koko gradientista.
Sen keskihajonta pienenee vain kuten $1/\sqrt{m}$, kun erän koko on
$m$. Sata kertaa suurempi erä maksaa sata kertaa enemmän ja antaa vain
kymmenen kertaa tarkemman suunnan. Siksi kannattaa ottaa monta
epätarkkaa askelta.

```{.tuloste tiedosto="esimerkit/04-sgd.odotettu"}
```

![Häviön etäisyys minimistä läpikäytyjen havaintojen funktiona. Koko
aineiston gradientti (erän koko 2000) antaa yhden päivityksen epookkia
kohden. Pienet erät ovat lähellä minimiä jo ensimmäisen epookin aikana
mutta jäävät heilumaan sen ympärille.](kuvat/sgd.png){width=72%}

Samalla laskentamäärällä (viisi läpikäyntiä) koko aineiston gradientti
on vielä matkalla, kun pienet erät ovat olleet perillä ensimmäisestä
epookista asti. Hinta näkyy kuvassa: SGD ei suppene tarkasti vaan jää
kohinan vuoksi heilumaan minimin ympärille. Heilunta on sitä pienempää,
mitä pienempi askel on, ja siksi askelta pienennetään opetuksen
edetessä. Esimerkin sääntö on $\eta_t = \eta_0/(1 + 0{,}01t)$.

Koneoppimisessa tarkka minimi ei ole edes tavoite. Empiirinen riski on
itsekin vain arvio riskistä, ja sen epätarkkuus on tyypillisesti paljon
suurempi kuin SGD:n heilunta. Häviön kolmas desimaali opetusdatassa ei
näy testijoukossa.

SGD:stä on muunnelmia, jotka tasoittavat kohinaa liikemäärällä
(momentum) tai sovittavat askelpituuden jokaiselle parametrille
erikseen (Adam). Ne ovat neuroverkkojen opetuksen perustyökaluja ja
kuuluvat taitoon *Neuroverkot ja syväoppiminen*. Scikit-learnissa
`SGDRegressor` ja `SGDClassifier` opettavat lineaarisia malleja tällä
menetelmällä, ja niiden `partial_fit` käsittelee aineiston, joka ei
mahdu muistiin.

## Käytännössä

- **Vakioi piirteet ennen gradienttimenetelmää.** Se on yksittäisistä
  toimista tehokkain. Vakioinnin parametrit lasketaan opetusjoukosta.
- **Etsi askelpituus kymmenen potenssein** (1, 0,1, 0,01, …) ja valitse
  suurin, jolla häviö pienenee vakaasti. Jos häviö kasvaa tai on `nan`,
  askel on liian suuri.
- **Piirrä häviö kierrosten funktiona.** Käyrästä näkee hajaantumisen,
  liian pienen askeleen ja sen, milloin opetus kannattaa lopettaa.
- **Sekoita aineisto joka epookilla.** Jos havainnot ovat esimerkiksi
  luokittain järjestyksessä, erät eivät edusta koko aineistoa.
- **Erän koko on käytännön valinta**: 32–256 on tavallinen. Pieni erä
  antaa enemmän päivityksiä, suuri hyödyntää vektorilaskentaa.
- **Pienille ja keskikokoisille tehtäville käytä kirjaston
  oletusratkaisijaa.** SGD kannattaa, kun aineisto on suuri tai sitä
  tulee jatkuvasti lisää.

## Itsearviointi

- Osaat kirjoittaa gradienttimenetelmän päivityssäännön ja toteuttaa
  sen neliöhäviölle.
- Osaat selittää, mistä askelpituuden yläraja tulee ja miltä liian
  suuri ja liian pieni askel näyttävät häviökäyrässä.
- Osaat perustella ehtoluvun avulla, miksi piirteiden vakiointi
  nopeuttaa suppenemista.
- Osaat selittää, miksi pienestä erästä laskettu gradientti on
  laskentatyöhön nähden tehokkaampi kuin koko aineiston gradientti.
- Osaat kertoa, miksi SGD:n askelta pienennetään ja miksi tarkka minimi
  ei ole tavoite.
