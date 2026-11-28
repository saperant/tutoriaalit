---
title: Koneoppiminen
subtitle: Pikaopas · häviöt, mallit, arviointi ja scikit-learn
---

# Runko

| Käsite | Sisältö |
|------|------------------|
| empiirinen riski | $\hat R(\mathbf{w}) = \frac1n \sum_i L(f_{\mathbf{w}}(\mathbf{x}_i), y_i)$; minimoidaan opetusdatassa |
| riski | $R(\mathbf{w}) = \mathrm{E}[L]$ uudella datalla; arvioidaan testijoukolla |
| jako | opetus: parametrit · validointi: valinnat · testi: kerran |
| virheen osat | harha² + varianssi + kohina |
| gradienttiaskel | $\mathbf{w} \leftarrow \mathbf{w} - \eta \nabla \hat R$; suppenee, kun $\eta < 2/L$ |
| SGD | gradientti erästä; askel pienenee; sekoitus joka epookilla |
| yleistysraja | ero $\lesssim \sqrt{\ln(2M/\delta)/(2n)}$; VC: $\sqrt{d_{VC} \ln n / n}$ |

# Häviöt

| Häviö | Kaava | Käyttö |
|-----------------|------------------------|------------------------------|
| neliö | $(\hat y - y)^2$ | regressio; ennustaa keskiarvon |
| itseisarvo | $\lvert \hat y - y \rvert$ | regressio; mediaani, sietää poikkeamia |
| ristientropia | $-y \ln p - (1-y)\ln(1-p)$ | luokittelu; todennäköisyydet |
| sarana | $\max(0, 1 - y f(\mathbf{x}))$, $y = \pm1$ | tukivektorikone |
| L2-sakko | $\lambda \lVert \mathbf{w} \rVert^2$ | kutistaa kertoimia (ridge) |
| L1-sakko | $\lambda \sum \lvert w_j \rvert$ | nollaa kertoimia (lasso) |

# Mallit

| Malli | Joustavuuden säädin | scikit-learn |
|------------------|--------------------------|------------------------------|
| lineaarinen regressio | piirteet, $\lambda$ | `LinearRegression`, `Ridge`, `Lasso` |
| logistinen regressio | `C` $= 1/\lambda$ | `LogisticRegression` |
| lähimmät naapurit | $k$ (pieni = joustava) | `KNeighborsClassifier` |
| päätöspuu | syvyys, lehden koko | `DecisionTreeClassifier` |
| satunnaismetsä | puiden määrä, `max_features` | `RandomForestClassifier` |
| gradienttitehostus | kierrokset, askel, puun koko | `HistGradientBoostingClassifier` |
| tukivektorikone | `C`, `gamma`, ydin | `SVC`, `LinearSVC` |
| k-means | $k$, alustukset | `KMeans` |
| PCA | komponenttien määrä | `PCA` |

Vakioi piirteet: lineaariset mallit regularisoinnilla, gradienttimenetelmä,
$k$-NN, SVM, k-means, PCA. Puut eivät tarvitse vakiointia.

# Mittarit

| Mittari | Kaava | Huomio |
|-----------------|------------------------|------------------------------|
| RMSE | $\sqrt{\frac1n\sum(\hat y_i - y_i)^2}$ | vasteen yksikössä |
| selitysaste $R^2$ | $1 - \sum(y - \hat y)^2 / \sum(y - \bar y)^2$ | testijoukosta |
| osuvuus | $(TP + TN)/n$ | ei epätasapainoiselle datalle |
| tarkkuus | $TP/(TP + FP)$ | hälytysten laatu |
| saanti | $TP/(TP + FN)$ | löydettyjen osuus |
| F1 | $2PR/(P + R)$ | tarkkuuden ja saannin harmoninen keskiarvo |
| AUC | $P(\text{pos} > \text{neg})$ | järjestys; ei kynnystä, ei kalibrointia |
| kynnys | $p > c_{FP}/(c_{FP} + c_{FN})$ | vaatii kalibroidut todennäköisyydet |

# Diagnoosi

| Havainto | Syy | Korjaus |
|--------------------------|----------------|--------------------------------|
| opetus- ja validointivirhe suuria | harha | joustavampi malli, piirteet, pienempi $\lambda$ |
| opetusvirhe pieni, validointivirhe suuri | varianssi | lisää dataa, suurempi $\lambda$, vähemmän piirteitä |
| validointi hyvä, käyttö huono | vuoto tai jakauman muutos | putki, ajallinen tai ryhmäjako, seuranta |
| epäilyttävän hyvä tulos | vastaus piirteissä | tarkista piirteiden tärkeydet |
| häviö kasvaa tai on `nan` | liian suuri askel | pienennä askelta, vakioi piirteet |
| hyvä AUC, huonot todennäköisyydet | kalibrointi | perusosuuden korjaus, `CalibratedClassifierCV` |
| kokonaistulos hyvä, ryhmä huono | aliedustus | erittele ryhmittäin, lisää piirre tai dataa |

# Putki ja haku

```{.python tiedosto="esimerkit/13-putki.py" osa="haku"}
```

| Tarve | scikit-learn |
|------------------------|----------------------------------------------|
| jako | `train_test_split(..., stratify=y)` |
| taitokset | `KFold`, `StratifiedKFold`, `GroupKFold`, `TimeSeriesSplit` |
| ristiinvalidointi | `cross_val_score(malli, X, y, cv=...)` |
| esikäsittely | `StandardScaler`, `OneHotEncoder`, `ColumnTransformer` |
| mittarit | `confusion_matrix`, `roc_auc_score`, `precision_recall_curve` |
| perustaso | `DummyClassifier`, `DummyRegressor` |
| piirteiden tärkeys | `permutation_importance` |

# Työnkulku

1. Määritä päätös, mittari ja perustaso ennen ensimmäistä mallia.
2. Erota testijoukko käytön mukaisella jaolla (aika, ryhmä, ositus).
3. Rakenna koko putki yksinkertaisimmalla mallilla datasta tulokseen.
4. Vertaa ehdokkaita ristiinvalidoinnilla opetusdatan sisällä.
5. Hae hyperparametrit logaritmisesta ruudukosta.
6. Aja testi kerran; raportoi epävarmuus ja tulos ryhmittäin.
7. Valitse kynnys kustannuksista validointidatalla.
8. Seuraa käytössä syötteiden ja ennusteiden jakaumia.

# Hyperparametrien haku

| Malli | Parametri | Tyypillinen ruudukko |
|------------------|------------------|--------------------------------|
| harjanne, lasso | `alpha` | $10^{-4} \dots 10^{2}$, kymmenen potenssit |
| logistinen regressio | `C` | $10^{-2} \dots 10^{2}$ |
| lähimmät naapurit | `n_neighbors` | 1, 3, 5, 9, 15, 31 |
| päätöspuu | `max_depth`, `min_samples_leaf` | 2–10; 1–50 |
| satunnaismetsä | `n_estimators`, `max_features` | 200–500; `"sqrt"`, 0,3–1,0 |
| tehostus | `learning_rate`, `max_iter` | 0,03–0,3; aikainen keskeytys |
| SVM (RBF) | `C`, `gamma` | $10^{-1} \dots 10^{3}$; $10^{-4} \dots 10^{1}$ |
| PCA | `n_components` | selitetty varianssi 90–99 % tai validointi |

# Datavuodot

| Vuoto | Tunnusmerkki | Korjaus |
|------------------|----------------------|--------------------------------|
| esikäsittely koko datalla | CV parempi kuin testi | `Pipeline`, sovitus taitoksen sisällä |
| piirteiden valinta ennen CV:tä | hyvä tulos kohinalla | valinta putkeen |
| vastaus piirteissä | lähes täydellinen tulos | poista jälkikäteen kirjatut sarakkeet |
| aika | tulos romahtaa käytössä | `TimeSeriesSplit`, opetus menneellä |
| ryhmät, kaksoiskappaleet | sama kohde molemmin puolin | `GroupKFold`, poista kaksoiskappaleet |
| testijoukon toisto | testitulos paranee kokeilemalla | uusi testijoukko, valinnat CV:llä |

# Jakauman muutos

| Laji | Mikä muuttuu | Havaitseminen ja korjaus |
|------------------|----------------------|--------------------------------|
| syötteet | $P(\mathbf{x})$ | piirteiden jakaumien vertailu (KS-testi); lisää dataa uudelta alueelta |
| luokkien osuudet | $P(y)$ | ennusteiden jakauma; perusosuuden korjaus, uusi kynnys |
| riippuvuus | $P(y \mid \mathbf{x})$ | vain oikeilla vastauksilla; uudelleenopetus |

# Oletukset

| Menetelmä | Olettaa |
|------------------|------------------------------------------|
| lineaarinen malli | vaste on piirteiden painotettu summa |
| regularisointi | pienet kertoimet ovat todennäköisempiä |
| lähimmät naapurit, RBF-ydin | lähellä olevilla pisteillä on sama vastaus |
| päätöspuu | vaste riippuu muutaman piirteen kynnyksistä |
| k-means | pyöreät, samankokoiset ryhmät |
| PCA | hyödyllinen rakenne on lineaarinen ja suurivarianssinen |
| kaikki | opetusdata ja käyttö ovat samasta jakaumasta |

# Teoria

| Tulos | Sisältö |
|------------------|------------------------------------------|
| Hoeffding | $P(\lvert \hat R - R \rvert > \varepsilon) \le 2e^{-2n\varepsilon^2}$ kiinteälle hypoteesille |
| yhdisteraja | $M$ hypoteesia: $\varepsilon = \sqrt{\ln(2M/\delta)/(2n)}$ |
| VC-ulottuvuus | suurin hajotettava pistejoukko; lineaarinen luokitin $d + 1$ |
| harha–varianssi | $\mathrm{E}[(y - \hat f)^2] = \text{harha}^2 + \mathrm{Var}(\hat f) + \sigma^2$ |
| keskiarvon varianssi | $\rho\sigma^2 + (1 - \rho)\sigma^2/B$, kun korrelaatio on $\rho$ |
| ei ilmaista lounasta | ilman oletuksia jokainen oppija on arvauksen tasolla |

# Nyrkkisäännöt

- Opetusvirhe ei kerro mitään; vertaa validointivirheeseen.
- Perustaso ensin: vakioennuste ja lineaarinen malli.
- Kaikki dataan sovitettava kuuluu putkeen.
- Epätasapainoisessa tehtävässä osuvuus ei kelpaa mittariksi.
- Eron puolittaminen vaatii nelinkertaisen datan ($1/\sqrt{n}$).
- Liian hyvä tulos on vuoto, kunnes toisin osoitetaan.
- Valitse yksinkertaisempi malli, kun ero on kohinan sisällä.
