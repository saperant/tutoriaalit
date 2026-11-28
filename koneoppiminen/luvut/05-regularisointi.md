# Regularisointi ja harha–varianssi

Luvussa 2 ylisovitusta hallittiin valitsemalla polynomin aste. Se on
karkea säädin: piirre on joko mukana tai ei. **Regularisointi** on
hienojakoisempi. Malli pidetään joustavana, mutta häviöön lisätään
sakko suurista kertoimista. Tämän luvun lopussa virhe jaetaan harhaan
ja varianssiin, mikä selittää, miksi sekä liian jäykkä että liian
joustava malli ennustavat huonosti.

## Harjanneregressio

**Harjanneregressio** (ridge regression) lisää neliöhäviöön kertoimien
neliösumman:

$$\hat R_\lambda(\mathbf{w}) = \lVert A\mathbf{w} - \mathbf{y}\rVert^2
  + \lambda \lVert \mathbf{w} \rVert^2 .$$

Regularisointikerroin $\lambda \ge 0$ on hyperparametri. Kun
$\lambda = 0$, saadaan tavallinen pienin neliösumma, ja kun $\lambda$
kasvaa, kertoimet kutistuvat kohti nollaa. Minimi on edelleen suljetussa
muodossa: $(A^{\mathsf T}A + \lambda I)\,\mathbf{w} =
A^{\mathsf T}\mathbf{y}$. Lisätty $\lambda I$ kasvattaa jokaista
ominaisarvoa $\lambda$:lla, joten yhtälöryhmän ehtoluku paranee.
Vakiotermiä ei sakoteta, koska vasteen taso ei ole ylisovitusta. Se
hoidetaan keskittämällä.

```{.python tiedosto="esimerkit/05-ridge.py" osa="ridge"}
```

Kokeessa on 25 havaintoa käyrältä $\sin 3x$ ja astetta 12 oleva
polynomi, eli lähes yhtä monta parametria kuin havaintoa.

```{.tuloste tiedosto="esimerkit/05-ridge.odotettu"}
```

![Vasemmalla sama 12. asteen polynomi kolmella regularisointikertoimella.
Oikealla opetus- ja validointivirhe kertoimen
funktiona.](kuvat/ridge.png){width=100%}

Ilman regularisointia kertoimien normi on yli 10 000: polynomi kulkee
pisteiden kautta suurten, toisensa kumoavien termien avulla, ja
validointivirhe on 75. Jo $\lambda = 10^{-6}$ pudottaa normin
sadasosaan. Paras validointivirhe 0,29 saadaan arvolla $10^{-2}$, ja
sitä suuremmilla arvoilla malli jäykistyy liikaa ja alkaa alisovittaa.
Opetusvirhe kasvaa koko ajan, koska sakko vie mallia pois opetusdatan
minimistä. Se on tarkoitus.

Scikit-learnin `Ridge(alpha=λ)` ratkaisee saman tehtävän. Luokittelussa
`LogisticRegression` käyttää käänteistä kerrointa `C` $= 1/\lambda$,
jolloin pieni `C` tarkoittaa vahvaa regularisointia.

Sakko riippuu piirteiden mittakaavasta. Jos pituus vaihdetaan metreistä
millimetreihin, sen kerroin pienenee tuhannesosaan ja sakko sen mukana.
Piirteet vakioidaan siksi ennen regularisointia.

Harjanneregressiolla on myös tilastollinen tulkinta. Jos kertoimille
asetetaan normaalijakautunut priori, jonka odotusarvo on nolla,
posteriorijakauman huippu on täsmälleen harjanneregression ratkaisu.
Regularisointi on siis ennakko-oletus siitä, että kertoimet ovat pieniä.

## Lasso ja harvat mallit

**Lasso** sakottaa kertoimien itseisarvojen summaa:

$$\hat R_\lambda(\mathbf{w}) = \frac{1}{2n}\lVert X\mathbf{w} -
  \mathbf{y}\rVert^2 + \lambda \sum_j \lvert w_j \rvert .$$

Ero harjanneregressioon näyttää pieneltä, mutta seuraus on suuri:
lasso asettaa osan kertoimista *tarkalleen nollaksi* ja tekee siten
piirrevalinnan. Syy näkyy yhden kertoimen tapauksessa. Neliösakon
derivaatta $2\lambda w$ häviää, kun $w$ lähestyy nollaa, joten
kerrointa ei kannata viedä perille asti. Itseisarvosakon derivaatta on
vakio $\pm\lambda$, ja jos piirteen hyöty on tätä pienempi, kerroin
päätyy nollaan. Yhden kertoimen ratkaisu on **pehmeä kynnystys**:

```{.python tiedosto="esimerkit/05-lasso.py" osa="lasso"}
```

Itseisarvo ei ole derivoituva nollassa, joten tehtävä ratkaistaan
**koordinaattilaskeutumisella**: yksi kerroin kerrallaan optimoidaan
tarkasti muiden pysyessä paikallaan. Aineistossa on 20 piirrettä,
joista vain kolme (0, 5 ja 12) vaikuttaa vasteeseen.

```{.tuloste tiedosto="esimerkit/05-lasso.odotettu"}
```

![Kertoimet regularisointikertoimen funktiona. Kolme todellista
piirrettä on korostettu. Harjanneregressio kutistaa kaikkia kertoimia
tasaisesti, lasso pudottaa ne nollaan yksi
kerrallaan.](kuvat/lasso.png){width=100%}

Arvolla $\lambda = 0{,}5$ jäljellä on täsmälleen oikeat kolme piirrettä.
Samalla niiden kertoimet ovat kutistuneet (2,24, kun oikea arvo on 3):
lasso valitsee piirteet hyvin mutta aliarvioi kertoimet. Tavallinen
korjaus on sovittaa valituille piirteille lopuksi tavallinen regressio.
Jos piirteet korreloivat keskenään, lasso valitsee ryhmästä
mielivaltaisesti yhden. **Elastinen verkko** (`ElasticNet`) yhdistää
molemmat sakot ja käyttäytyy tässä vakaammin.

## Harha ja varianssi

Miksi sopivasti rajoitettu malli ennustaa paremmin kuin vapaa?
Ajatellaan, että koko opetus toistetaan monta kertaa uudella otoksella
samasta lähteestä. Jokainen otos antaa hieman eri mallin. Ennusteen
odotettu neliövirhe uudessa pisteessä jakautuu kolmeen osaan:

$$\mathrm{E}\bigl[(y - \hat f(x))^2\bigr] =
  \underbrace{\bigl(\mathrm{E}[\hat f(x)] - f(x)\bigr)^2}_{\text{harha}^2}
  + \underbrace{\mathrm{Var}\bigl(\hat f(x)\bigr)}_{\text{varianssi}}
  + \underbrace{\sigma^2}_{\text{kohina}} .$$

**Harha** on virhe, joka jää, vaikka otoksia olisi rajattomasti: malli
ei pysty esittämään kohdetta. **Varianssi** kertoo, kuinka paljon
ennuste vaihtelee otoksesta toiseen: malli seuraa yksittäisen otoksen
kohinaa. **Kohina** on datan oma satunnaisuus, johon malli ei vaikuta.

Synteettisellä datalla hajotelman voi mitata suoraan toistamalla
sovituksen 2000 kertaa.

```{.python tiedosto="esimerkit/05-harha-varianssi.py" osa="koe"}
```

```{.tuloste tiedosto="esimerkit/05-harha-varianssi.odotettu"}
```

![Harhan neliö pienenee ja varianssi kasvaa, kun polynomin aste
kasvaa. Niiden ja kohinan summa on virhe uudella
datalla.](kuvat/harha-varianssi.png){width=66%}

Kahden viimeisen sarakkeen yhtäpitävyys vahvistaa hajotelman. Suoralla
(aste 1) lähes koko virhe on harhaa. Asteesta 5 alkaen harha on
käytännössä nolla, ja joustavuuden lisääminen tuo vain varianssia.
Asteella 14 varianssi on jo kaksinkertainen kohinaan verrattuna.
Pienin kokonaisvirhe on kohdassa, jossa harha on juuri ehtinyt hävitä.

Hajotelmasta seuraa käytännön päättelysääntö:

| Havainto | Syy | Mikä auttaa |
|---|---|---|
| Opetus- ja validointivirhe molemmat suuria | harha | joustavampi malli, paremmat piirteet, pienempi $\lambda$ |
| Opetusvirhe pieni, validointivirhe suuri | varianssi | lisää dataa, suurempi $\lambda$, vähemmän piirteitä |
| Molemmat lähellä kohinan tasoa | – | malli on valmis |

Lisädata pienentää varianssia mutta ei harhaa. Regularisointi vaihtaa
varianssia harhaan: kutistetut kertoimet ovat hieman vääriä mutta
vaihtelevat otoksesta toiseen vähemmän. Sama vaihtokauppa on
polynomin asteen, naapurien määrän (luku 9) ja puun syvyyden takana.

## Käytännössä

- **Regularisoi oletuksena.** Pieni $\lambda$ maksaa vähän ja suojaa
  korreloivilta piirteiltä ja huonolta ehtoluvulta. Scikit-learnin
  `LogisticRegression` regularisoi oletuksena (`C=1`).
- **Vakioi piirteet ennen regularisointia** ja jätä vakiotermi
  sakottamatta.
- **Valitse $\lambda$ validoinnilla logaritmisella asteikolla**
  ($10^{-4}, 10^{-3}, \dots, 10^{2}$) ja tarkenna parhaan ympäriltä.
  `RidgeCV` ja `LassoCV` tekevät tämän ristiinvalidoinnilla.
- **Harjanne on yleisvalinta**, lasso sopii, kun piirteitä on paljon ja
  oletat vain osan vaikuttavan tai haluat mallin, jonka voi lukea.
- **Älä tulkitse lasson valintaa totuutena.** Korreloivista
  piirteistä valittu voi vaihtua otoksesta toiseen.
- **Muista muut regularisoinnin muodot**: pienempi malli, opetuksen
  lopettaminen ennen minimiä (early stopping) ja lisädata vaikuttavat
  samaan suuntaan.

## Itsearviointi

- Osaat kirjoittaa harjanneregression ja lasson häviöt ja
  harjanneregression suljetun ratkaisun.
- Osaat selittää, miksi itseisarvosakko tuottaa nollakertoimia ja
  neliösakko ei.
- Osaat määritellä harhan, varianssin ja kohinan ja kuvata, miten ne
  mitataan toistokokeella.
- Osaat päätellä opetus- ja validointivirheestä, kärsiikö malli
  harhasta vai varianssista, ja valita korjauksen.
- Osaat perustella, miksi piirteet vakioidaan ennen regularisointia.
