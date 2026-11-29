# Lopuksi {.runko-lahteet}

Tutoriaalin verkot olivat pieniä, mutta jokainen osa on sama kuin
suurissa malleissa: takaisinlevitys, optimoija, alustus, normalisointi,
jäännöskytkentä, konvoluutio, huomio. Suuri malli on näitä osia
enemmän, ja sen opettaminen on enimmäkseen insinöörityötä, jolla
laskenta saadaan mahtumaan muistiin ja aikaan.

## Nyrkkisäännöt

1. **Aloita vertailumallista.** Lineaarinen malli tai laskuri kertoo,
   mitä verkon pitää voittaa.
2. **Tarkista häviön alkuarvo.** $K$ luokalla sen pitää olla lähellä
   arvoa $\ln K$.
3. **Ylisovita yksi erä.** Jos häviö ei mene nollaan kymmenellä
   esimerkillä, vika on koodissa.
4. **Hae askelpituus ensin,** logaritmisella asteikolla. Se ratkaisee
   enemmän kuin arkkitehtuurin yksityiskohdat.
5. **Piirrä opetus- ja validointihäviö.** Lähes jokainen ongelma näkyy
   käyristä.
6. **Mittaa gradientit ja aktivaatiot kerroksittain,** jos syvä verkko
   ei opi.
7. **Regularisoi vasta, kun malli ylisovittaa.** Alisovittavaa mallia
   regularisointi vain huonontaa.
8. **Muuta yhtä asiaa kerrallaan** ja kiinnitä siemenet. Muuten et
   tiedä, mikä auttoi.
9. **Pidä testijoukko koskemattomana** viimeiseen asti.
10. **Epäile liian hyvää tulosta.** Tavallisin syy on tiedon vuoto
    opetus- ja testijoukon välillä.

## Kun verkko ei opi

| Oire | Todennäköinen syy | Kokeile |
|---|---|---|
| Häviö ei muutu lainkaan | gradientti on nolla tai sitä ei käytetä | gradientin tarkistus, alustus, askelpituus |
| Häviö kasvaa tai on `nan` | askel liian suuri, räjähtävä gradientti | pienempi askel, lämmittely, gradientin leikkaus |
| Häviö jää arvoon $\ln K$ | signaali ei kulje verkon läpi | alustus, normalisointi, jäännöskytkennät |
| Opetushäviö laskee, validointi ei | ylisovitus | lisää dataa, datan lisäys, vaimennus, dropout |
| Molemmat jäävät korkeiksi | alisovitus tai virhe datassa | suurempi malli, pidempi opetus, tarkista luokat |
| Tulos vaihtelee ajosta toiseen | siemen, dropout päällä arvioinnissa | kiinnitä siemenet, tarkista opetus- ja käyttötila |
| Hyvä validointi, huono käytössä | jakauman siirtymä tai vuoto | vertaa käytön dataa opetusdataan |

## Oma toteutus ja kehykset

Oikeat verkot opetetaan kehyksillä, joista yleisimmät ovat PyTorch,
JAX ja TensorFlow. Niiden peruskäsitteet ovat samat kuin tämän
tutoriaalin kirjastossa:

| Tässä tutoriaalissa | Kehyksessä |
|---|---|
| `Tensori`: arvo, `grad` ja laskentagraafi | tensori, joka kirjaa operaatiot derivointia varten |
| `havio.taaksepain()` | automaattinen derivointi käänteisessä moodissa |
| `Lineaarinen`, `konvoluutio`, `Itsehuomio`, `Lohko` | valmiit kerrokset |
| `ristientropia(logitit, luokat)` | häviö, joka ottaa logitit ja yhdistää softmaxin |
| `SGD`, `Adam`; `nollaa()` ja `paivita()` | optimoijat; gradienttien nollaus ja askel |
| `erat(...)` | aineiston lataaja: sekoitus, erät, rinnakkainen esikäsittely |
| `pudotus(..., opetus=True)` | mallin opetus- ja arviointitila |
| `gradientin_tarkistus` | sama tarkistus kehyksen omille uusille operaatioille |

Kehys lisää neljä asiaa, joita tässä ei ole. Laskenta tehdään
grafiikkasuorittimella, jolle jokaiselle operaatiolle on käsin viritetty
toteutus (taito *GPU-laskenta*). Luvut ovat 32- tai 16-bittisiä
liukulukuja, mikä puolittaa muistin ja nopeuttaa laskentaa mutta
vaatii huolellisuutta numeerisen vakauden kanssa. Mallin ja optimoijan
tila voidaan tallettaa ja ladata. Ja opetus voidaan jakaa usealle
suorittimelle ja koneelle.

Kehyksen käyttö ei muuta mitään siitä, mitä tässä on opittu.
Opetussilmukka on sama neljä riviä, viat ovat samoja, ja niiden
selvittämiseen tarvitaan samat mittaukset.

## Jatkotaidot

- *GPU-laskenta*: miksi matriisitulo rinnakkaistuu, muistin ja
  laskennan rajat ja niiden mittaaminen.
- *Konenäkö (OpenCV)*: kuvien esikäsittely, klassiset piirteet ja
  valmiiden neuroverkkomallien käyttö osana kuvankäsittelyä.
- *Tekoälyn perusteet: haku, päättely ja päätöksenteko*: haku,
  suunnittelu, todennäköisyyspäättely ja vahvistusoppiminen, joissa
  neuroverkko on yksi osa.
- *Koneoppiminen*: mallin valinta, ristiinvalidointi ja mittarit
  tarkemmin, sekä yksinkertaiset mallit vertailukohdiksi.
- *Numeeriset menetelmät*: liukulukujen tarkkuus, ehtoluku ja
  optimoinnin suppeneminen.
- *Digitaalinen signaalinkäsittely*: konvoluutio ja suotimet
  signaalien näkökulmasta sekä äänen esikäsittely verkkoa varten.

## Lähteet ja lisälukemista

Oppikirjat:

- Ian Goodfellow, Yoshua Bengio ja Aaron Courville: *Deep Learning*.
  MIT Press 2016; vapaasti luettavissa verkossa. Alan perusteos.
- Christopher M. Bishop ja Hugh Bishop: *Deep Learning: Foundations and
  Concepts*. Springer 2024; vapaasti luettavissa verkossa.
- Simon J. D. Prince: *Understanding Deep Learning*. MIT Press 2023;
  vapaasti luettavissa verkossa. Selkeä ja ajantasainen johdatus.

Alkuperäisartikkelit luvuittain:

- David E. Rumelhart, Geoffrey E. Hinton ja Ronald J. Williams:
  ”Learning representations by back-propagating errors”.
  *Nature* 323, 1986. Takaisinlevitys.
- George Cybenko: ”Approximation by superpositions of a sigmoidal
  function”. *Mathematics of Control, Signals and Systems* 2, 1989.
  Universaali approksimaatio.
- Atılım Güneş Baydin ym.: ”Automatic differentiation in machine
  learning: a survey”. *Journal of Machine Learning Research* 18, 2018.
- Diederik P. Kingma ja Jimmy Ba: ”Adam: A method for stochastic
  optimization”. ICLR 2015. Ilya Loshchilov ja Frank Hutter:
  ”Decoupled weight decay regularization”. ICLR 2019.
- Xavier Glorot ja Yoshua Bengio: ”Understanding the difficulty of
  training deep feedforward neural networks”. AISTATS 2010. Kaiming He
  ym.: ”Delving deep into rectifiers”. ICCV 2015. Alustus.
- Sergey Ioffe ja Christian Szegedy: ”Batch normalization”. ICML 2015.
  Jimmy Lei Ba ym.: ”Layer normalization”. 2016. Kaiming He ym.: ”Deep
  residual learning for image recognition”. CVPR 2016.
- Nitish Srivastava ym.: ”Dropout: a simple way to prevent neural
  networks from overfitting”. *Journal of Machine Learning Research*
  15, 2014. Mikhail Belkin ym.: ”Reconciling modern machine-learning
  practice and the classical bias–variance trade-off”. *PNAS* 116, 2019.
  Kaksoislaskeuma.
- Yann LeCun ym.: ”Gradient-based learning applied to document
  recognition”. *Proceedings of the IEEE* 86, 1998. Konvoluutioverkot.
- Sepp Hochreiter ja Jürgen Schmidhuber: ”Long short-term memory”.
  *Neural Computation* 9, 1997. Kyunghyun Cho ym.: ”Learning phrase
  representations using RNN encoder–decoder for statistical machine
  translation”. EMNLP 2014. GRU.
- Dzmitry Bahdanau, Kyunghyun Cho ja Yoshua Bengio: ”Neural machine
  translation by jointly learning to align and translate”. ICLR 2015.
  Ashish Vaswani ym.: ”Attention is all you need”. NeurIPS 2017.
- Rico Sennrich, Barry Haddow ja Alexandra Birch: ”Neural machine
  translation of rare words with subword units”. ACL 2016.
  Tavuparien yhdistäminen.
- Jonathan Ho, Ajay Jain ja Pieter Abbeel: ”Denoising diffusion
  probabilistic models”. NeurIPS 2020.
- Ian J. Goodfellow, Jonathon Shlens ja Christian Szegedy: ”Explaining
  and harnessing adversarial examples”. ICLR 2015.

Aineisto:

- E. Alpaydin ja C. Kaynak: *Optical Recognition of Handwritten
  Digits*. UCI Machine Learning Repository, 1998 (CC BY 4.0).
  Numeroaineisto on tämän aineiston testiosa scikit-learnin
  (BSD-lisenssi) mukana jaeltuna.

Lähteet ovat lisälukemista. Teksti, esimerkit, kuvat ja kielimallin
opetusteksti on kirjoitettu tätä tutoriaalia varten.

## Lisenssi

Tämän tutoriaalin lisenssi on Creative Commons Nimeä–JaaSamoin 4.0
Kansainvälinen (CC BY-SA 4.0). Esimerkkikoodi on vapaasti käytettävissä
samoin ehdoin.
