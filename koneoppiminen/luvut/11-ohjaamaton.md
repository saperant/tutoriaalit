# Ohjaamaton oppiminen

Ohjaamattomassa oppimisessa oikeita vastauksia ei ole. Datasta etsitään
rakennetta: ryhmiä, tiiviimpää esitystä tai poikkeavia havaintoja. Kaksi
perusmenetelmää ovat k-means-klusterointi ja pääkomponenttianalyysi.
Niitä käytetään sekä aineistoon tutustumiseen että ohjatun mallin
esikäsittelynä. Koska vastauksia ei ole, ei ole myöskään testivirhettä,
ja tuloksen hyvyys on arvioitava käyttötarkoituksen kautta.

## k-means

**k-means** jakaa aineiston $k$ ryhmään niin, että pisteiden
neliöetäisyyksien summa oman ryhmänsä keskukseen on mahdollisimman
pieni. Tätä summaa kutsutaan **inertiaksi**. Tarkan minimin etsiminen
on laskennallisesti vaikeaa, mutta **Lloydin algoritmi** löytää
paikallisen minimin vuorottelemalla kahta askelta: jokainen piste
liitetään lähimpään keskukseen, ja jokainen keskus siirretään ryhmänsä
keskiarvoon.

```{.python tiedosto="esimerkit/11-kmeans.py" osa="kmeans"}
```

Kumpikin askel pienentää inertiaa tai pitää sen ennallaan, joten
algoritmi pysähtyy aina. Aineistona on 240 asiakasta, joista tunnetaan
käyntitiheys ja keskiostos, ja ne muodostavat neljä ryhmää.

```{.tuloste tiedosto="esimerkit/11-kmeans.odotettu" rivit="1-5"}
```

![Vasemmalla k-meansin löytämät neljä ryhmää sekä alku- ja
loppukeskukset. Oikealla inertia ryhmien määrän
funktiona.](kuvat/kmeans.png){width=100%}

Inertia pienenee joka kierroksella ja pysähtyy alle kymmenessä
kierroksessa. Tulos riippuu kuitenkin alkukeskuksista: 50 satunnaisesta
alustuksesta viisi jäi selvästi huonompaan paikalliseen minimiin, jossa
inertia on jopa 768. Tästä syystä algoritmi
ajetaan useasta alustuksesta ja valitaan pienin inertia. Scikit-learnin
`KMeans` tekee näin (`n_init`) ja käyttää *k-means++*-alustusta, joka
valitsee alkukeskukset kaukaa toisistaan.

Ryhmien määrä $k$ on annettava. Inertiaa ei voi minimoida $k$:n
suhteen, koska se pienenee aina, kun ryhmiä lisätään, ja on nolla, kun
jokainen piste on oma ryhmänsä.

```{.tuloste tiedosto="esimerkit/11-kmeans.odotettu" rivit="6-14"}
```

Neljään ryhmään asti jokainen lisäys pudottaa inertiaa noin puoleen,
sen jälkeen vain kymmenyksen. Käyrän taitekohta (”kyynärpää”) on
merkki luontevasta ryhmämäärästä. Oikeassa datassa taite on harvoin
näin selvä, ja usein rehellinen vastaus on, ettei aineistossa ole
erillisiä ryhmiä vaan jatkumo. k-means jakaa silti minkä tahansa
aineiston $k$ osaan. Löydetty ryhmittely on väite, joka pitää
tarkistaa: ovatko ryhmät pysyviä, kun aineistosta otetaan toinen otos,
ja eroavatko ne jossakin, mitä ei käytetty klusterointiin?

k-meansin oletukset ovat sisäänrakennettuja. Se käyttää euklidista
etäisyyttä, joten piirteet on vakioitava, ja se suosii pyöreitä,
samankokoisia ryhmiä. Pitkänomaiset tai sisäkkäiset ryhmät se jakaa
väärin.

**Gaussinen sekoitemalli** (`GaussianMixture`) on k-meansin
todennäköisyyspohjainen yleistys. Jokainen ryhmä on normaalijakauma,
jolla on oma keskus ja kovarianssimatriisi, ja piste kuuluu jokaiseen
ryhmään jollakin todennäköisyydellä. Malli sovitetaan
**EM-algoritmilla** (expectation–maximization), joka vuorottelee samoja
kahta askelta kuin Lloydin algoritmi: lasketaan pisteiden
jäsenyystodennäköisyydet, ja päivitetään ryhmien parametrit niillä
painottaen. k-means on sen rajatapaus, jossa jäsenyys on kova ja
ryhmät pyöreitä.

## Pääkomponenttianalyysi

**Pääkomponenttianalyysi** (PCA) etsii suunnat, joissa data vaihtelee
eniten, ja esittää datan niiden avulla. Menetelmä on johdettu taidossa
*Lineaarialgebra*: pääkomponentit ovat keskitetyn datamatriisin
singulaariarvohajotelman $X = U\Sigma V^{\mathsf T}$ oikeanpuoleiset
singulaarivektorit eli kovarianssimatriisin ominaisvektorit, ja
komponentin varianssi on $\sigma_i^2/(n-1)$.

```{.python tiedosto="esimerkit/11-pca.py" osa="pca"}
```

Esimerkkinä ovat scikit-learnin käsinkirjoitetut numerot: 8 × 8
pikselin harmaasävykuvia, eli jokainen kuva on piste 64-ulotteisessa
avaruudessa.

```{.tuloste tiedosto="esimerkit/11-pca.odotettu" rivit="1-6"}
```

Kymmenen suuntaa 64:stä kattaa kolme neljäsosaa vaihtelusta ja 21
suuntaa 90\ %. Kuvat eivät täytä pikseliavaruutta vaan sijaitsevat
lähellä paljon matalampiulotteista aliavaruutta, koska naapuripikselit
korreloivat ja reunapikselit ovat lähes aina tyhjiä. Tämä on sama
rakenne, jonka ansiosta oppiminen korkeassa ulottuvuudessa ylipäätään
onnistuu (luku 9).

![Vasemmalla 400 numerokuvaa kahden ensimmäisen pääkomponentin tasossa,
merkkinä kuvan numero. Oikealla selitetyn varianssin
kertymä.](kuvat/pca.png){width=100%}

Kahden komponentin tasossa osa numeroista (0, 4, 6) erottuu omiksi
ryhmikseen, vaikka PCA ei tiedä luokista mitään. Tällainen kuva on
PCA:n tavallisin käyttö: nopea katsaus siihen, onko aineistossa
rakennetta, ryhmiä tai poikkeavia havaintoja.

PCA on myös häviöllinen tiivistys. Kuva esitetään $m$ luvulla, ja siitä
palautetaan likiarvo kertomalla komponenteilla takaisin.

```{.python tiedosto="esimerkit/11-pca.py" osa="tiivistys"}
```

```{.tuloste tiedosto="esimerkit/11-pca.odotettu" rivit="7-13"}
```

![Kahdeksan testikuvaa alkuperäisinä ja palautettuina kymmenestä ja
kahdesta pääkomponentista.](kuvat/numerot.png){width=80%}

Kymmenellä komponentilla lähimpien naapurien luokitin yltää osuvuuteen
0,970, kun kaikilla 64 pikselillä tulos on 0,980. Malli on kuusi kertaa
pienempi ja etäisyydet lasketaan avaruudessa, jossa ulottuvuuksien
kirous on lievempi. Kahdella komponentilla tietoa on hävinnyt liikaa.

PCA:lla on kolme rajoitusta, jotka on hyvä muistaa:

- **Se on lineaarinen.** Kaarevalla pinnalla sijaitsevaa dataa se ei
  suorista.
- **Suuri varianssi ei tarkoita hyödyllistä.** PCA ei näe vastetta, ja
  luokkia erotteleva suunta voi olla pienen varianssin komponentissa.
  Komponenttien määrä valitaan siksi validoinnilla, kun PCA on ohjatun
  mallin esikäsittely.
- **Se riippuu mittakaavasta.** Piirre, jonka lukuarvot ovat suuria,
  hallitsee ensimmäistä komponenttia. Erilaisissa yksiköissä olevat
  piirteet vakioidaan ensin. Numerokuvissa pikselit ovat valmiiksi
  samassa asteikossa.

Visualisointiin käytetään myös epälineaarisia menetelmiä, kuten t-SNE
ja UMAP. Ne tuottavat näyttäviä ryhmiä, mutta niiden kuvissa etäisyydet
ja ryhmien koot eivät vastaa alkuperäistä dataa, eikä niitä pidä
tulkita.

## Poikkeamien havaitseminen

Kolmas ohjaamaton tehtävä on löytää havainnot, jotka eivät muistuta
muita: viallinen anturi, epätavallinen maksutapahtuma tai virheellinen
rivi. Molemmat edellä olevat menetelmät antavat siihen luontevan
mittarin. k-meansissa poikkeama on kaukana kaikista keskuksista.
PCA:ssa poikkeaman **palautusvirhe** on suuri, koska se ei sijaitse
aliavaruudessa, jossa tavallinen data on. Scikit-learnissa on myös
erikoistuneita menetelmiä, kuten `IsolationForest`.

Poikkeamien havaitsemista on vaikea arvioida, koska poikkeamia on vähän
eikä niitä ole merkitty. Jos merkittyjä esimerkkejä on edes kymmeniä,
ohjattu luokitin luvun 7 mittareilla on yleensä parempi lähtökohta.

## Käytännössä

- **Vakioi piirteet ennen k-meansia ja PCA:ta**, jos ne ovat eri
  yksiköissä.
- **Aja k-means useasta alustuksesta** ja tarkista ryhmittelyn
  pysyvyys toisella otoksella tai siemenellä.
- **Älä luota ryhmiin vain siksi, että algoritmi palautti ne.** Katso
  ryhmien keskukset, koot ja muutama esimerkki jokaisesta, ja kysy,
  onko jaolla käyttöä.
- **Katso aineisto kahden pääkomponentin tasossa** ennen mallinnusta.
  Kuva paljastaa usein mittausvirheet ja kaksoiskappaleet.
- **Sovita PCA vain opetusdataan** ja sijoita se putkeen, kuten muukin
  esikäsittely (luku 8).
- **Valitse komponenttien määrä tarkoituksen mukaan**: visualisointiin
  kaksi, tiivistykseen selitetyn varianssin perusteella,
  esikäsittelyyn validoinnilla.

## Itsearviointi

- Osaat toteuttaa Lloydin algoritmin ja selittää, miksi se pysähtyy ja
  miksi tulos riippuu alustuksesta.
- Osaat kertoa, miksi ryhmien määrää ei voi valita minimoimalla
  inertiaa ja mitä k-means olettaa ryhmien muodosta.
- Osaat kuvata Gaussisen sekoitemallin ja EM-algoritmin k-meansin
  yleistyksenä.
- Osaat laskea pääkomponentit singulaariarvohajotelmalla ja tulkita
  selitetyn varianssin.
- Osaat käyttää PCA:ta visualisointiin, tiivistykseen ja
  esikäsittelyyn ja nimetä sen rajoitukset.
