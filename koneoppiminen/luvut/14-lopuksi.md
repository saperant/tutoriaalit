# Lopuksi {.runko-lahteet}

Tutoriaalin menetelmät ovat saman kaavan muunnelmia: valitaan
funktioperhe, häviö ja tapa rajoittaa joustavuutta, minimoidaan häviö
opetusdatassa ja mitataan tulos datalla, jota ei käytetty mihinkään
valintaan. Menetelmät vaihtuvat, mutta tämä runko ja sen sudenkuopat
pysyvät.

## Nyrkkisäännöt

1. **Opetusvirhe ei kerro mitään.** Vain virhe näkemättömällä datalla
   merkitsee, ja sekin vain, jos data vastaa käyttöä.
2. **Perustaso ensin.** Vakioennuste ja lineaarinen malli kertovat,
   kuinka vaikea tehtävä on ja paljonko monimutkaisuus tuo lisää.
3. **Testijoukko erotetaan alussa ja käytetään kerran.**
4. **Kaikki dataan sovitettava kuuluu putkeen**, myös vakiointi ja
   piirteiden valinta.
5. **Kaksi virhettä, kaksi korjausta.** Harhaan auttaa joustavampi
   malli tai parempi piirre, varianssiin lisädata tai regularisointi.
6. **Mittari valitaan päätöksen mukaan**, ja kynnys on päätös.
   Epätasapainoisessa tehtävässä osuvuus ei kelpaa.
7. **Tulos ilmoitetaan epävarmuuden kanssa ja ryhmittäin.**
8. **Data ja piirteet ratkaisevat useammin kuin algoritmi.**
9. **Liian hyvä tulos on vuoto, kunnes toisin osoitetaan.**
10. **Jakauma muuttuu.** Mallin arvio vanhenee, ja sitä on seurattava.

## Menetelmän valinta

Taulukko on lähtökohta, ei sääntö: ehdokkaat verrataan aina
validoinnilla ja perustasoon.

| Tilanne | Ensimmäinen kokeiltava |
|---|---|
| Lukuarvon ennuste, vähän dataa, tulkinta tärkeä | lineaarinen regressio, harjanne |
| Paljon piirteitä, vain osa vaikuttaa | lasso tai elastinen verkko |
| Luokittelu, todennäköisyydet tarpeen | logistinen regressio |
| Taulukkodata, epälineaarisia riippuvuuksia | satunnaismetsä, sitten gradienttitehostus |
| Päätös on pystyttävä selittämään | matala päätöspuu tai lineaarinen malli |
| Keskikokoinen aineisto, paljon piirteitä | tukivektorikone |
| Vähän piirteitä, paikallinen rakenne | lähimmät naapurit |
| Ei vastauksia, etsitään ryhmiä | k-means, Gaussinen sekoitemalli |
| Visualisointi tai tiivistys | pääkomponenttianalyysi |
| Kuvat, ääni, teksti | neuroverkot (taito *Neuroverkot ja syväoppiminen*) |

## Oma toteutus ja scikit-learn

Tutoriaalin omat toteutukset ja niitä vastaavat kirjaston luokat:

| Käsite | Tämän tutoriaalin esimerkki | scikit-learn |
|---|---|---|
| Pienin neliösumma | `np.linalg.lstsq` | `LinearRegression` |
| Harjanne, lasso | `harjanne`, `lasso` | `Ridge`, `Lasso`, `ElasticNet` |
| Gradienttimenetelmä | `laskeudu`, `sgd` | `SGDRegressor`, `SGDClassifier` |
| Logistinen regressio | `opeta` | `LogisticRegression` |
| Mittarit ja ROC | `mittarit`, `roc`, `auc` | `sklearn.metrics` |
| Ristiinvalidointi | `ristiinvalidoi` | `cross_val_score`, `GridSearchCV` |
| Lähimmät naapurit | `knn` | `KNeighborsClassifier` |
| Päätöspuu | `kasvata` | `DecisionTreeClassifier` |
| Metsä, tehostus | `pussita`, `tehosta` | `RandomForest*`, `HistGradientBoosting*` |
| Tukivektorikone | `ratkaise_duaali` | `SVC`, `LinearSVC` |
| Klusterointi | `kmeans` | `KMeans`, `GaussianMixture` |
| Pääkomponentit | `pca` | `PCA` |
| Esikäsittely ja putki | käsin lasketut `ka`, `haj` | `StandardScaler`, `Pipeline` |

## Jatkotaidot

- *Neuroverkot ja syväoppiminen*: monikerroksiset verkot,
  takaisinlevitys, konvoluutio- ja muuntaja-arkkitehtuurit sekä
  kielimallien toimintaperiaate. Rakentuu tämän tutoriaalin häviöiden,
  gradienttimenetelmän ja regularisoinnin päälle.
- *Tekoälyn perusteet: haku, päättely ja päätöksenteko*: hakualgoritmit,
  logiikka, Bayes-verkot ja vahvistusoppimisen perusteet.
- *Konenäkö (OpenCV)*: kuvien piirteet, klassinen luokittelu ja
  neuroverkkomallien käyttö kuvankäsittelyn osana.
- *Numeeriset menetelmät*: optimointimenetelmien suppeneminen,
  ehtoluku ja lineaaristen yhtälöryhmien ratkaisun tarkkuus.
- *Todennäköisyys ja tilastot*: hypoteesien testaus ja A/B-testit, kun
  mallin vaikutus on mitattava käytössä.

## Lähteet ja lisälukemista

- Trevor Hastie, Robert Tibshirani ja Jerome Friedman: *The Elements of
  Statistical Learning*, 2. painos. Springer 2009; tekijöiden
  julkaisema PDF on vapaasti luettavissa. Tilastollisen oppimisen
  perusteos.
- Gareth James, Daniela Witten, Trevor Hastie, Robert Tibshirani ja
  Jonathan Taylor: *An Introduction to Statistical Learning with
  Applications in Python*. Springer 2023; vapaasti luettavissa.
  Edellistä helpompi johdatus samoihin aiheisiin.
- Shai Shalev-Shwartz ja Shai Ben-David: *Understanding Machine
  Learning: From Theory to Algorithms*. Cambridge University Press
  2014; vapaasti luettavissa. Oppimisen teoria: PAC-oppiminen,
  VC-ulottuvuus ja yleistysrajat.
- Marc Peter Deisenroth, A. Aldo Faisal ja Cheng Soon Ong: *Mathematics
  for Machine Learning*. Cambridge University Press 2020; vapaasti
  luettavissa. Lineaarialgebra, analyysi ja todennäköisyys
  koneoppimisen tarpeisiin.
- scikit-learn: *User Guide*. Kirjaston dokumentaatio (BSD-lisenssi)
  kuvaa jokaisen menetelmän taustan, parametrit ja sudenkuopat.
- Christoph Molnar: *Interpretable Machine Learning*. Avoin kirja
  (CC BY-NC-SA 4.0). Mallien tulkinta ja piirteiden tärkeys.
- David H. Wolpert: ”The Lack of A Priori Distinctions Between Learning
  Algorithms”. *Neural Computation* 8(7), 1996. No free lunch -lause.
- Margaret Mitchell ym.: ”Model Cards for Model Reporting”.
  *Proceedings of FAT\** 2019. Mallin dokumentoinnin rakenne.

Lähteitä on käytetty asiasisällön tarkistamiseen. Teksti, esimerkit ja
kuvat on kirjoitettu tätä tutoriaalia varten.

## Lisenssi

Tämän tutoriaalin lisenssi on Creative Commons Nimeä–JaaSamoin 4.0
Kansainvälinen (CC BY-SA 4.0). Esimerkkikoodi on vapaasti käytettävissä
samoin ehdoin.
