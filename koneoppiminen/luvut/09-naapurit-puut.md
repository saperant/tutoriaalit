# Naapurit, puut ja metsät

Lineaarinen malli olettaa riippuvuuden muodon etukäteen. Tämän luvun
menetelmät eivät oleta: ne mukautuvat dataan paikallisesti.
Lähimpien naapurien menetelmä on niistä yksinkertaisin ja näyttää
selvimmin, miksi korkea ulottuvuus on vaikea. Päätöspuut ja niistä
kootut metsät ovat käytännössä vahvin yleismenetelmä taulukkomuotoiselle
datalle.

## Lähimmät naapurit

**$k$ lähimmän naapurin menetelmä** ($k$-NN) ei sovita mitään. Se
tallentaa opetusaineiston ja ennustaa uudelle pisteelle sen $k$
lähimmän opetuspisteen enemmistöluokan (regressiossa keskiarvon).

```{.python tiedosto="esimerkit/09-knn.py" osa="knn"}
```

Johdannon ulkomuisti oli tämä menetelmä arvolla $k = 1$. Naapurien määrä
on mallin joustavuuden säädin, ja se toimii päinvastoin kuin polynomin
aste: pieni $k$ on joustava ja suuri jäykkä.

```{.tuloste tiedosto="esimerkit/09-knn.odotettu" rivit="1-7"}
```

![Lähimpien naapurien päätösalueet 300 opetuspisteellä. Arvolla $k = 1$
jokainen kohinainen piste saa oman saarekkeensa, arvolla 151 raja
on lähes suora.](kuvat/knn.png){width=100%}

Arvolla $k = 1$ opetusosuvuus on täydet 1,000 ja validointiosuvuus
heikompi: suuri varianssi. Arvolla 151 molemmat ovat huonoja: suuri
harha, koska puolet aineistosta äänestää jokaisesta pisteestä. Paras
arvo on tässä 5–15.

Menetelmä nojaa etäisyyteen, joten piirteiden mittakaava ratkaisee
kaiken:

```{.tuloste tiedosto="esimerkit/09-knn.odotettu" rivit="8-8"}
```

Kun toinen piirre kerrotaan tuhannella (millimetrit metrien sijaan),
etäisyys määräytyy siitä yksin ja osuvuus putoaa. Vakiointi palauttaa
tuloksen.

Opetus on ilmaista, mutta ennustaminen vaatii etäisyyden jokaiseen
opetuspisteeseen. Scikit-learnin `KNeighborsClassifier` nopeuttaa hakua
puurakenteilla, jotka auttavat, kun piirteitä on vähän.

## Ulottuvuuksien kirous

”Lähin naapuri” on mielekäs käsite vain, jos lähellä on jotakin. Kun
piirteiden määrä kasvaa, avaruus tyhjenee tavalla, jota kolmiulotteinen
intuitio ei tavoita.

```{.python tiedosto="esimerkit/09-ulottuvuudet.py" osa="etaisyydet"}
```

```{.python tiedosto="esimerkit/09-ulottuvuudet.py" osa="naapurusto"}
```

```{.tuloste tiedosto="esimerkit/09-ulottuvuudet.odotettu"}
```

Tuloksessa on kolme eri näkymää samaan ilmiöön:

- **Etäisyydet tasoittuvat.** Viidestäsadasta satunnaisesta pisteestä lähin
  on tasossa 50 kertaa lähempänä kuin kaukaisin. Tuhannessa
  ulottuvuudessa lähin on 90\ % kaukaisimman etäisyydestä: kaikki pisteet
  ovat lähes yhtä kaukana.
- **Naapurusto ei ole paikallinen.** Jos halutaan kuutio, joka sisältää
  prosentin tasaisesti jakautuneesta datasta, sen sivun on tasossa
  oltava 10\ % piirteen vaihteluvälistä. Sadassa ulottuvuudessa sivu on
  95\ %. ”Lähimmät” naapurit ovat siis lähes koko aineiston laajuudelta.
- **Kohinapiirteet hukuttavat signaalin.** Kun kahden hyödyllisen
  piirteen rinnalle lisätään merkityksettömiä, 5-NN:n osuvuus putoaa
  91 prosentista 60:een.

Tasainen kattavuus vaatisi dataa eksponentiaalisesti ulottuvuuden
funktiona, eikä sitä ole koskaan. Käytännön data ei onneksi täytä
avaruutta tasaisesti vaan sijaitsee lähellä matalaulotteista pintaa,
ja menetelmät toimivat sen verran kuin ne löytävät tämän rakenteen.
Ilmiö koskee kaikkia etäisyyteen nojaavia menetelmiä, myös luvun 11
klusterointia.

## Päätöspuu

**Päätöspuu** jakaa piirreavaruuden suorakulmaisiin alueisiin
kysymyksillä muotoa ”onko piirre $j$ enintään $t$?”. Lehti ennustaa
alueensa enemmistöluokan. Puu kasvatetaan ahneesti: jokaisessa solmussa
valitaan jako, joka tekee lapsisolmuista mahdollisimman puhtaita.
Epäpuhtautta mitataan tavallisesti **Gini-indeksillä**
$1 - \sum_k p_k^2$, jossa $p_k$ on luokan $k$ osuus solmussa. Se on
todennäköisyys, että kaksi solmusta arvottua näytettä on eri luokkaa.

```{.python tiedosto="esimerkit/09-puu.py" osa="gini"}
```

```{.python tiedosto="esimerkit/09-puu.py" osa="puu"}
```

```{.tuloste tiedosto="esimerkit/09-puu.odotettu"}
```

Kahden kysymyksen puu luokittelee kurjenmiekat samalla osuvuudella kuin
luvun 6 softmax-regressio ja käyttää vain yhtä neljästä mitasta. Puun
voi lukea ja selittää, ja se on sen suurin etu. Muita etuja: piirteitä
ei tarvitse vakioida, koska vain järjestys vaikuttaa, ja puu käsittelee
epälineaarisuudet ja piirteiden yhteisvaikutukset ilman kantafunktioita.
Regressiopuu toimii samoin, mutta lehti ennustaa keskiarvon ja jako
minimoi varianssin.

Haittapuoli on varianssi. Täyteen syvyyteen kasvatettu puu erottaa
jokaisen opetuspisteen ja ylisovittaa kuten 1-NN, ja pieni muutos
datassa voi vaihtaa ensimmäisen jaon ja sen mukana koko puun. Syvyyttä
rajoitetaan (`max_depth`, `min_samples_leaf`), mutta yksittäinen puu jää
silti epävakaaksi. Seuraavat kaksi menetelmää korjaavat tämän
yhdistämällä monta puuta.

## Pussitus ja satunnaismetsä

Jos $B$ riippumatonta ennustetta, joiden varianssi on $\sigma^2$,
keskiarvoistetaan, varianssi on $\sigma^2/B$. **Pussitus** (bagging)
soveltaa tätä puihin: jokainen puu kasvatetaan omaan
bootstrap-otokseensa, ja ennusteet keskiarvoistetaan.

```{.python tiedosto="esimerkit/09-metsa.py" osa="pussitus"}
```

Puut eivät kuitenkaan ole riippumattomia, koska ne on opetettu lähes
samalla datalla. Jos ennusteiden parittainen korrelaatio on $\rho$,
keskiarvon varianssi on

$$\rho\,\sigma^2 + \frac{1-\rho}{B}\,\sigma^2 ,$$

eikä ensimmäinen termi pienene puita lisäämällä. **Satunnaismetsä**
pienentää korrelaatiota: jokaisessa jaossa puu saa valita vain
satunnaisesta osasta piirteitä, jolloin puista tulee keskenään
erilaisia.

```{.tuloste tiedosto="esimerkit/09-metsa.odotettu"}
```

Yksittäinen puu on huono (virhe 3,8, kun kohina on 1,0). Sadan puun
keskiarvo pudottaa virheen 2,2:een. Piirteiden arpominen tekee
yksittäisestä puusta huonomman (4,05) mutta metsästä paremman (2,17),
kun puita on riittävästi. Puiden lisääminen ei ylisovita: virhe
tasaantuu.

Satunnaismetsä toimii hyvin oletusasetuksilla, eikä sitä tarvitse juuri
virittää. Jokaisen puun otoksen ulkopuolelle jääneistä näytteistä
(noin 37\ %) saadaan lisäksi validointiarvio ilman erillistä jakoa
(`oob_score=True`). Tulkittavuus menetetään, ja metsän
piirteiden tärkeysluvut (`feature_importances_`) suosivat piirteitä,
joilla on paljon eri arvoja. Luotettavampi mittari on
`permutation_importance`, joka sekoittaa piirteen ja mittaa, kuinka
paljon testivirhe kasvaa.

## Gradienttitehostus

**Tehostus** (boosting) rakentaa puut peräkkäin: jokainen uusi puu
korjaa edellisten virhettä. Neliöhäviöllä tämä tarkoittaa, että uusi
puu sovitetaan senhetkisiin jäännöksiin ja siitä lisätään malliin pieni
osa.

```{.python tiedosto="esimerkit/09-tehostus.py" osa="tehostus"}
```

Jäännös on neliöhäviön negatiivinen gradientti ennusteen suhteen, joten
menetelmä on gradienttimenetelmä, jossa askel otetaan funktioiden
avaruudessa ja jokainen askel on pieni puu. Muille häviöille puu
sovitetaan vastaavaan gradienttiin. Kerroin `nopeus` on askelpituus.
Puut pidetään matalina, tässä yhden jaon **kantoina**.

```{.tuloste tiedosto="esimerkit/09-tehostus.odotettu"}
```

![Vasemmalla tehostettu malli 1, 10 ja 300 kannon jälkeen. Oikealla
opetusvirhe pienenee jatkuvasti, testivirhe pysähtyy kohinan
tuntumaan.](kuvat/tehostus.png){width=100%}

Pussitus keskiarvoistaa joustavia puita ja pienentää varianssia.
Tehostus summaa jäykkiä puita ja pienentää harhaa askel kerrallaan.
Siksi tehostus *voi* ylisovittaa: 300 kierroksen jälkeen opetusvirhe
jatkaa laskuaan kohinan tason 0,40 alle, mutta testivirhe ei enää
parane. Kierrosten määrä valitaan validointijoukolla keskeyttämällä
opetus, kun validointivirhe lakkaa pienenemästä.

Scikit-learnin `HistGradientBoostingClassifier` ja
`HistGradientBoostingRegressor` ovat nopeita toteutuksia, jotka
käsittelevät puuttuvat arvot ja luokkamuuttujat suoraan. Kirjastot
XGBoost ja LightGBM tekevät saman. Taulukkomuotoisella datalla hyvin
viritetty tehostus on useimmiten paras tai lähellä parasta menetelmää.

## Käytännössä

- **Vakioi piirteet $k$-NN:lle**, ja karsi merkityksettömät piirteet.
  Puut eivät tarvitse kumpaakaan.
- **Älä käytä etäisyyteen perustuvia menetelmiä sellaisenaan, kun
  piirteitä on satoja.** Tiivistä ensin (luku 11) tai vaihda
  menetelmää.
- **Käytä yksittäistä puuta, kun malli on pystyttävä selittämään**, ja
  rajoita syvyys muutamaan tasoon.
- **Satunnaismetsä on hyvä ensimmäinen epälineaarinen malli**: vähän
  säädettävää, ei vakiointia, kohtuullinen tulos lähes aina.
- **Viritä tehostuksessa askelpituus, puiden määrä ja puun koko**, ja
  käytä aikaista keskeytystä. Pieni askel ja paljon puita on yleensä
  parempi kuin päinvastoin.
- **Puut eivät ekstrapoloi.** Opetusalueen ulkopuolella ennuste on
  reunimmaisen lehden vakio. Trendin ennustamiseen tarvitaan muu malli
  tai trendin poisto.

## Itsearviointi

- Osaat toteuttaa $k$-NN-luokittimen ja selittää, miten $k$ vaikuttaa
  harhaan ja varianssiin.
- Osaat kuvata ulottuvuuksien kirouksen kolmella tavalla ja sen
  seuraukset etäisyyteen perustuville menetelmille.
- Osaat kasvattaa päätöspuun Gini-indeksillä ja nimetä puun edut ja
  heikkoudet.
- Osaat selittää, miksi pussitus pienentää varianssia ja mitä
  piirteiden arpominen lisää.
- Osaat kuvata gradienttitehostuksen jäännösten sovittamisena ja
  kertoa, miksi se voi ylisovittaa mutta satunnaismetsä ei.
