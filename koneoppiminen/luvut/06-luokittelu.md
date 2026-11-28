# Luokittelu: logistinen regressio

Luokittelussa vastaus on luokka: vika tai ei vikaa, roskaposti tai
viesti, yksi kymmenestä numerosta. Pelkkä luokka on kuitenkin usein
liian vähän. Päätöksentekoon tarvitaan *todennäköisyys*, koska vian
hinta ja turhan huoltokäynnin hinta ovat eri suuruisia. **Logistinen
regressio** on lineaarisen regression vastine luokittelulle: se antaa
todennäköisyyden, sen kertoimet voi tulkita, ja se on perustaso, johon
muita luokittimia verrataan.

## Sigmoidi ja logit

Lineaarinen lauseke $z = \mathbf{w}^{\mathsf T}\mathbf{x} + b$ voi olla
mikä tahansa luku, mutta todennäköisyyden on oltava välillä 0–1.
Logistinen regressio puristaa lausekkeen tälle välille
**sigmoidilla**:

$$P(y = 1 \mid \mathbf{x}) = \sigma(z) = \frac{1}{1 + e^{-z}} .$$

Käänteisesti $z = \ln\frac{p}{1-p}$ on **logit** eli vetosuhteen
logaritmi. Malli olettaa siis, että vetosuhteen logaritmi riippuu
piirteistä lineaarisesti. Luokkien raja $p = 0{,}5$ on kohdassa
$z = 0$, joka on suora tai korkeammassa ulottuvuudessa taso:
logistinen regressio on **lineaarinen luokitin**.

## Ristientropia

Neliöhäviö sopii todennäköisyyksille huonosti: se ei juuri rankaise
varmaa mutta väärää ennustetta. Oikea häviö saadaan suurimman
uskottavuuden periaatteesta. Jos malli antaa luokalle 1
todennäköisyyden $p_i$, havainnon $y_i \in \{0, 1\}$ todennäköisyys on
$p_i^{y_i}(1-p_i)^{1-y_i}$. Koko aineiston uskottavuuden negatiivinen
logaritmi keskiarvona on **ristientropia** (log-häviö):

$$\hat R(\mathbf{w}) = -\frac1n \sum_{i=1}^n \bigl[\, y_i \ln p_i +
  (1 - y_i) \ln (1 - p_i) \,\bigr] .$$

Jos malli antaa oikealle luokalle todennäköisyyden 0,5, häviö on
$\ln 2 \approx 0{,}69$. Todennäköisyys 0,01 oikealle luokalle maksaa
4,6, ja nolla maksaa äärettömästi. Ristientropia rankaisee siis
nimenomaan väärää varmuutta.

```{.python tiedosto="esimerkit/06-logistinen.py" osa="malli"}
```

Gradientti on $\frac1n A^{\mathsf T}(\mathbf{p} - \mathbf{y})$ eli
täsmälleen sama lauseke kuin lineaarisessa regressiossa, kun ennusteen
paikalla on todennäköisyys. Suljettua ratkaisua ei ole, mutta häviö on
konveksi, joten luvun 4 gradienttimenetelmä löytää minimin.

```{.python tiedosto="esimerkit/06-logistinen.py" osa="opetus"}
```

Esimerkissä ennustetaan pumpun vikaantuminen seuraavan kuukauden aikana
laakerin lämpötilasta ja tärinästä. Opetuksessa on 400 pumppua.

```{.python tiedosto="esimerkit/06-logistinen.py" osa="ajo"}
```

```{.python tiedosto="esimerkit/06-logistinen.py" osa="tulkinta"}
```

```{.tuloste tiedosto="esimerkit/06-logistinen.odotettu"}
```

![Vasemmalla sigmoidi. Oikealla opetusaineisto ja mallin kolme
tasa-arvosuoraa: vian todennäköisyys 0,1, 0,5 ja
0,9.](kuvat/logistinen.png){width=100%}

Aineisto on tehty logitilla $-17 + 0{,}2 \cdot \text{lämpö} + 0{,}9
\cdot \text{tärinä}$, ja sovitus löytää kertoimet kohtuullisesti.
Kertoimen tulkinta kulkee vetosuhteen kautta: yksi mm/s lisää tärinää
kasvattaa logitia 1,05:llä eli kertoo vetosuhteen luvulla
$e^{1{,}05} \approx 2{,}8$. Todennäköisyyden muutos riippuu
lähtötasosta: sigmoidi on jyrkin kohdassa $p = 0{,}5$ ja loiva
ääripäissä.

Osuvuus 0,83 voi näyttää vaatimattomalta, mutta luokat menevät kuvassa
aidosti päällekkäin, eikä mikään luokitin erota niitä täysin. Kun
todelliset todennäköisyydet ovat lähellä arvoa 0,5, parempi osuvuus ei
ole mahdollinen. Luokittelussa kohinan alaraja on nimeltään
**Bayes-virhe**.

Scikit-learnin `LogisticRegression` päätyy samoihin kertoimiin, kun
regularisointi kytketään pois (`C=np.inf`). Oletuksena se regularisoi
(`C=1`), mille on hyvä syy: jos luokat erottuvat täysin, ristientropia
pienenee rajatta, kun painoja kasvatetaan, eikä minimiä ole. Sakko
pitää painot äärellisinä.

## Monta luokkaa: softmax

Kun luokkia on $K$, jokaiselle lasketaan oma lineaarinen pistemäärä
$z_k = \mathbf{w}_k^{\mathsf T}\mathbf{x} + b_k$, ja pisteet muutetaan
todennäköisyyksiksi **softmax-funktiolla**:

$$P(y = k \mid \mathbf{x}) = \frac{e^{z_k}}{\sum_{j=1}^{K} e^{z_j}} .$$

Todennäköisyydet ovat positiivisia ja summautuvat ykköseen. Häviö on
oikean luokan todennäköisyyden negatiivinen logaritmi, ja gradientti on
jälleen muotoa ”ennuste miinus oikea vastaus”. Kahdella luokalla
softmax palautuu sigmoidiksi.

```{.python tiedosto="esimerkit/06-softmax.py" osa="softmax"}
```

Suurimman pistemäärän vähentäminen ennen eksponenttia ei muuta tulosta
mutta estää ylivuodon. Esimerkkinä on scikit-learnin mukana tuleva
kurjenmiekka-aineisto: 150 kukkaa, neljä mittaa ja kolme lajia.

```{.python tiedosto="esimerkit/06-softmax.py" osa="ajo"}
```

```{.tuloste tiedosto="esimerkit/06-softmax.odotettu"}
```

**Sekaannusmatriisi** kertoo, mitkä luokat sekoittuvat keskenään:
*setosa* erottuu täysin, ja kaikki neljä virhettä ovat lajien
*versicolor* ja *virginica* välillä. Pelkkä osuvuus 0,92 ei kertoisi
tätä. Oma toteutus ja kirjasto antavat samat todennäköisyydet, kun
regularisointi on sama.

Softmax ja ristientropia ovat myös neuroverkkoluokittimen viimeinen
kerros. Neuroverkossa lineaarisen lausekkeen syötteenä ovat verkon itse
oppimat piirteet käsin valittujen sijaan (taito *Neuroverkot ja
syväoppiminen*).

## Perseptroni

**Perseptroni** on lineaaristen luokittimien varhaisin oppimisalgoritmi
1950-luvulta. Se ei laske todennäköisyyksiä. Sääntö on: jos piste
luokittuu väärin, siirrä painoja pisteen suuntaan.

```{.python tiedosto="esimerkit/06-perseptroni.py" osa="perseptroni"}
```

```{.tuloste tiedosto="esimerkit/06-perseptroni.odotettu"}
```

Jos luokat voidaan erottaa suoralla, perseptroni löytää erottavan suoran
äärellisellä määrällä päivityksiä, ja päivitysten määrä kasvaa, kun
luokkien väli kapenee. Jos luokat menevät päällekkäin, algoritmi ei
pysähdy koskaan, ja lopputulos riippuu siitä, mihin se sattuu
keskeytymään. Lisäksi erottuvassa tapauksessa perseptroni tyytyy
mihin tahansa erottavaan suoraan, vaikka se kulkisi aivan pisteiden
vierestä.

Logistinen regressio korjaa ensimmäisen puutteen sileällä häviöllä ja
luvun 10 tukivektorikone toisen valitsemalla suoran, jonka marginaali
on suurin. Perseptronin merkitys on historiallinen ja rakenteellinen:
painotettu summa ja kynnys on neuroverkon yksi neuroni.

Lineaarisen luokittimen voi johtaa myös toista kautta. Taidon
*Todennäköisyys ja tilastot* naiivi Bayes -luokittelija mallintaa
ensin, miltä kunkin luokan piirteet näyttävät, ja kääntää sitten
ehdollisen todennäköisyyden Bayesin kaavalla. Se on **generatiivinen**
malli. Logistinen regressio on **diskriminatiivinen**: se mallintaa
suoraan luokan todennäköisyyden eikä ota kantaa piirteiden jakaumaan.

## Käytännössä

- **Aloita logistisesta regressiosta.** Jos monimutkaisempi malli ei
  voita sitä selvästi, käytä sitä.
- **Vakioi piirteet.** Regularisointi ja ratkaisijan suppeneminen
  riippuvat mittakaavasta. Varoitus `ConvergenceWarning` kertoo
  yleensä vakioimattomista piirteistä.
- **Käytä todennäköisyyksiä (`predict_proba`), älä pelkkää luokkaa.**
  Kynnys 0,5 on oletus, ei päätös (luku 7).
- **Tulkitse kertoimet vetosuhteina** ja muista samat varaukset kuin
  lineaarisessa regressiossa: korreloivat piirteet ja puuttuvat tekijät.
- **Lisää kantafunktioita, jos raja ei ole suora.** Logistinen
  regressio polynomipiirteillä tuottaa kaarevan rajan samalla tavalla
  kuin luvussa 3.
- **Katso sekaannusmatriisi**, kun luokkia on monta. Se kertoo, mihin
  lisädata tai uusi piirre kannattaa kohdistaa.

## Itsearviointi

- Osaat kirjoittaa logistisen regression mallin ja selittää sigmoidin,
  logitin ja vetosuhteen yhteyden.
- Osaat johtaa ristientropian Bernoulli-jakauman uskottavuudesta ja
  kertoa, miksi se sopii todennäköisyyksille paremmin kuin neliöhäviö.
- Osaat toteuttaa logistisen regression gradienttimenetelmällä ja
  verrata tulosta scikit-learniin.
- Osaat selittää, miksi täysin erottuvat luokat vaativat
  regularisointia.
- Osaat yleistää mallin usealle luokalle softmaxilla ja lukea
  sekaannusmatriisia.
- Osaat kuvata perseptronin säännön ja sen kaksi puutetta.
