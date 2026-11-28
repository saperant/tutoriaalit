# Johdanto {.runko-johdanto}

Koneoppiminen on tekoälyn (keinoälyn) osa-alue, jossa ohjelman
toimintaa ei kirjoiteta sääntöinä vaan se sovitetaan esimerkkeihin.
Roskapostisuodatin, vikaantuvan laakerin tunnistus värähtelystä ja
sähkönkulutuksen ennuste ovat samaa tehtävää: on dataa, jossa syötteen
rinnalla on oikea vastaus, ja halutaan funktio, joka antaa hyvän
vastauksen myös syötteille, joita ei ole nähty.

Viimeinen sivulause on koko alan ydin. Esimerkit voi aina opetella
ulkoa, joten virhe opetusaineistossa ei kerro mitään. Kiinnostava suure
on virhe uudella datalla, ja sitä ei voi laskea, vain arvioida. Tämä
tutoriaali käsittelee koneoppimista tästä näkökulmasta:

1. **Malli ja häviö.** Mitä funktioita harkitaan, ja millä luvulla
   mitataan, kuinka huono ennuste on?
2. **Optimointi.** Miten häviön minimoivat parametrit löydetään?
3. **Yleistäminen.** Miksi pieni virhe opetusdatassa ei takaa pientä
   virhettä uudella datalla, ja miten todellista virhettä arvioidaan
   rehellisesti?

Jokainen menetelmä toteutetaan ensin itse NumPylla, jotta nähdään,
mistä se koostuu. Sen jälkeen sama tehdään scikit-learnilla ja
tarkistetaan, että tulokset ovat samat. Tuotannossa käytetään
kirjastoa. Oma toteutus on olemassa ymmärtämistä varten.

## Esitiedot ja rajaus

Tutoriaali olettaa taidot *Todennäköisyys ja tilastot* (jakaumat,
odotusarvo ja varianssi, Bayesin kaava, estimointi ja luottamusvälit,
korrelaatio ja yhden selittäjän regressio) ja *Differentiaali- ja
integraalilaskenta* (derivaatta, osittaisderivaatat ja gradientti).
Matriisit, pienimmän neliösumman sovitus ja singulaariarvohajotelma
kuuluvat taitoon *Lineaarialgebra*. Niitä käytetään luvuissa 3, 5 ja
11, ja tulokset kerrataan lyhyesti siellä, missä niitä tarvitaan.
NumPyn perusteet ovat taidossa *Matematiikan perusteet ohjelmallisesti*.

Seuraavat aiheet kuuluvat muihin taitoihin, ja niihin vain viitataan:

- **Neuroverkot**, takaisinlevitys, konvoluutio- ja
  muuntaja-arkkitehtuurit sekä kielimallit: *Neuroverkot ja
  syväoppiminen*. Tässä tutoriaalissa neuroverkoista esiintyy vain
  perseptroni lineaarisen luokittimen esimerkkinä.
- **Haku, logiikka, Bayes-verkot ja vahvistusoppiminen**: *Tekoälyn
  perusteet: haku, päättely ja päätöksenteko*.
- **Optimointimenetelmien** suppenemisteoria, Newtonin menetelmä ja
  BFGS: *Numeeriset menetelmät*.
- **Naiivi Bayes -luokittelija** ja hypoteesien testaus:
  *Todennäköisyys ja tilastot*.
- **Kuvien** piirteet, luokittelu ja esikäsittely: *Konenäkö (OpenCV)*.

Koneoppiminen jaetaan tavallisesti kolmeen lajiin. **Ohjatussa
oppimisessa** jokaisella esimerkillä on oikea vastaus, ja se on tämän
tutoriaalin pääaihe (luvut 2–10). **Ohjaamattomassa oppimisessa**
vastauksia ei ole, ja datasta etsitään rakennetta (luku 11).
**Vahvistusoppimisessa** ohjelma saa palautetta vasta toimintansa
seurauksista, ja se käsitellään taidossa *Tekoälyn perusteet*.

## Työkalut

Esimerkit ovat Pythonia ja käyttävät kirjastoja NumPy, SciPy ja
**scikit-learn** (versio 1.9.1). Scikit-learn on klassisen
koneoppimisen yleisin avoin kirjasto. Sen kaikilla malleilla on sama
rajapinta: `fit(X, y)` sovittaa mallin, `predict(X)` ennustaa ja
`score(X, y)` arvioi. Piirrematriisin `X` rivit ovat havaintoja ja
sarakkeet piirteitä.

Aineistot ovat joko synteettisiä tai scikit-learnin mukana tulevia
pieniä aineistoja, joten esimerkit toimivat ilman verkkoyhteyttä.
Synteettisessä aineistossa oikea vastaus tunnetaan, ja siksi voidaan
tarkistaa, löytääkö menetelmä sen. Jokainen satunnaisuutta käyttävä
esimerkki kiinnittää siemenen, joten tulosteet toistuvat samoina.
Luvut on pyöristetty niin, etteivät lineaarialgebrakirjaston (BLAS)
erot eri koneilla näy niissä. Kuvat on piirretty Matplotlibilla samasta
koodista ja datasta kuin tulosteet (`make kuvat`).

## Ensimmäinen esimerkki: ulkomuisti ja suora

Ennustetaan asunnon vuokra pinta-alasta 40 esimerkin perusteella.
Verrataan kahta mallia. *Ulkomuisti* palauttaa sen opetusaineiston
asunnon vuokran, jonka pinta-ala on lähinnä kysyttyä. *Suora* sovittaa
dataan suoran pienimmällä neliösummalla.

```{.python tiedosto="esimerkit/01-ensimmainen.py" osa="mallit"}
```

Virhettä mitataan neliöllisen keskivirheen neliöjuurella (RMSE, root
mean squared error), jonka yksikkö on sama kuin vuokran.

```{.python tiedosto="esimerkit/01-ensimmainen.py" osa="vertailu"}
```

```{.tuloste tiedosto="esimerkit/01-ensimmainen.odotettu"}
```

![Ulkomuisti kulkee jokaisen opetuspisteen kautta ja toistaa niiden
kohinan. Suora ei osu yhteenkään pisteeseen tarkasti mutta on lähellä
todellista riippuvuutta.](kuvat/ensimmainen.png){width=66%}

Ulkomuistin opetusvirhe on nolla, ja silti se ennustaa uusien
asuntojen vuokrat huonommin kuin suora. Se on oppinut myös aineiston
kohinan: yksittäisen asunnon poikkeuksellisen halpa vuokra siirtyy
sellaisenaan ennusteeseen. Suoralla on vain kaksi parametria, joten se
ei pysty toistamaan kohinaa, ja sen opetusvirhe (57 €) ja virhe uusilla
asunnoilla (85 €) ovat samaa suuruusluokkaa.

Kolmas rivi on yhtä tärkeä. Aineisto on tehty niin, että vuokrassa on
80 euron satunnainen osa, jota pinta-ala ei selitä. Mikään malli ei voi
ennustaa sitä, joten 80 € on virheen alaraja. Suoran 85 € on siis
lähes paras mahdollinen tulos, ja parempaa mallia ei kannata etsiä.
Oikeassa aineistossa alarajaa ei tunneta, mutta se on aina olemassa.

## Merkinnät

| Merkintä | Merkitys |
|---|---|
| $n$, $d$ | havaintojen ja piirteiden määrä |
| $\mathbf{x} \in \mathbb{R}^d$, $y$ | yhden havainnon piirteet ja oikea vastaus |
| $X$ | piirrematriisi, $n \times d$, rivit havaintoja |
| $\hat y = f_{\mathbf{w}}(\mathbf{x})$ | mallin ennuste parametreilla $\mathbf{w}$ |
| $\mathbf{w}$, $b$ | painot ja vakiotermi |
| $L(\hat y, y)$ | häviö yhdelle ennusteelle |
| $\hat R(\mathbf{w})$, $R(\mathbf{w})$ | keskimääräinen häviö opetusdatassa ja uudella datalla |
| $\lambda$, $\eta$ | regularisointikerroin ja askelpituus |

Desimaalierotin on tekstissä pilkku ja koodissa ja tulosteissa piste.

## Tutoriaalin rakenne

1. Johdanto
2. Oppiminen datasta – häviö, riski, opetus-, validointi- ja
   testijoukko, yli- ja alisovitus
3. Lineaarinen regressio ja piirteet – usean selittäjän malli,
   kantafunktiot, kertoimien tulkinta
4. Gradienttimenetelmä – askelpituus, ehtoluku ja skaalaus,
   stokastinen gradienttimenetelmä
5. Regularisointi ja harha–varianssi – harjanneregressio, lasso,
   virheen hajotelma toistokokeella
6. Luokittelu: logistinen regressio – ristientropia, softmax,
   perseptroni
7. Luokittimen arviointi – mittarit, kynnys, ROC-käyrä, kalibrointi,
   luokkien epätasapaino
8. Mallin valinta ja arviointi – ristiinvalidointi, datavuoto,
   tuloksen epävarmuus, jakauman muutos
9. Naapurit, puut ja metsät – ulottuvuuksien kirous, päätöspuu,
   satunnaismetsä, gradienttitehostus
10. Tukivektorikone ja ytimet – marginaali, duaali, ydintemppu
11. Ohjaamaton oppiminen – k-means, pääkomponenttianalyysi
12. Oppimisen teoria – yleistysrajat, VC-ulottuvuus, ei ilmaista
    lounasta
13. Työnkulku ja vastuu – putki alusta loppuun, osaryhmät, käyttöönotto
14. Lopuksi – nyrkkisäännöt, menetelmän valinta, jatkotaidot, lähteet
