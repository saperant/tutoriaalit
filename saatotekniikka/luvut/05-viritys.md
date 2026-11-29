# PID-säätimen viritys

Viritys tarkoittaa säätimen parametrien valintaa. Kolmea lukua voi
hakea kokeilemalla, mutta hitaassa prosessissa jokainen kokeilu kestää
tunnin, ja kokeilun tulos ei kerro, kuinka lähellä epästabiilisuutta
ollaan. Viritysmenetelmä antaa parametrit mallista tai yhdestä kokeesta.
Tässä luvussa verrataan säätötekniikan tunnetuinta menetelmää ja sitä,
jota nykyään kannattaa käyttää.

## Ziegler ja Nichols

John Ziegler ja Nathaniel Nichols julkaisivat vuonna 1942 kaksi
viritystaulukkoa, joista tuli alan lähtökohta. Kummassakin prosessista
mitataan kaksi lukua.

**Askelkoemenetelmä** käyttää luvun 3 mallia: vahvistus $K$, aikavakio
$T$ ja viive $L$.

| Säädin | $K_p$ | $T_i$ | $T_d$ |
|:---|:---|:---|:---|
| PI | $0{,}9\,T/(KL)$ | $L/0{,}3$ | ei käytössä |
| PID | $1{,}2\,T/(KL)$ | $2L$ | $0{,}5L$ |

```{.python tiedosto="esimerkit/05-viritys.py" osa="askelkoe"}
```

**Rajakoemenetelmässä** prosessia säädetään pelkällä P-säätimellä ja
vahvistusta nostetaan, kunnes lähtö jää värähtelemään tasaisella
amplitudilla. Tämä **kriittinen vahvistus** $K_u$ ja värähtelyn jakso
$T_u$ antavat virityksen:

| Säädin | $K_p$ | $T_i$ | $T_d$ |
|:---|:---|:---|:---|
| PI | $0{,}45\,K_u$ | $T_u/1{,}2$ | ei käytössä |
| PID | $0{,}6\,K_u$ | $T_u/2$ | $T_u/8$ |

Simuloidussa prosessissa koetta ei tarvitse ajaa: $K_u$ on se
vahvistus, jolla silmukkavahvistus on tasan yksi taajuudella, jolla
vaihe on −180 astetta. Luku 7 perustelee tämän, ja funktio `varat`
esitellään siellä.

```{.python tiedosto="esimerkit/05-viritys.py" osa="rajakoe"}
```

## Lambda-viritys

Zieglerin ja Nicholsin tavoite oli, että värähtelyn amplitudi putoaa
neljäsosaan jokaisella jaksolla. Se kompensoi häiriöt nopeasti mutta
jättää vähän varaa mallivirheelle. Nykyiset menetelmät lähtevät
toisesta päästä: valitaan, kuinka nopea suljetun silmukan halutaan
olevan, ja lasketaan säädin, joka tuottaa sen. Valittava nopeus on
suljetun silmukan aikavakio $\lambda$, ja menetelmää kutsutaan
**lambda-viritykseksi** tai IMC-viritykseksi (internal model control).
Tässä käytetään Sigurd Skogestadin muotoilemia SIMC-sääntöjä
PI-säätimelle:

$$K_p = \frac{T}{K(\lambda + L)}, \qquad
T_i = \min\bigl(T,\; 4(\lambda + L)\bigr).$$

```{.python tiedosto="esimerkit/05-viritys.py" osa="simc"}
```

Säännössä on yksi vapaa parametri, jolla on selvä merkitys. Pieni
$\lambda$ on nopea ja herkkä, suuri hidas ja varma. Suositeltu
lähtöarvo on $\lambda = L$. Integrointiajan raja $4(\lambda + L)$
nopeuttaa häiriöiden kompensointia prosesseissa, joiden aikavakio on
viiveeseen nähden pitkä. Integroivalle prosessille, jonka
askelvasteen kulmakerroin on $k'$, sama sääntö antaa
$K_p = 1/(k'(\lambda + L))$ ja $T_i = 4(\lambda + L)$.

## Vertailu

Kaikki viritykset lasketaan tunnistetusta mallista tai rajakokeesta ja
testataan todellisella uunilla. Taulukon sarake "häiriö" on erosuureen
integraali oven avaamisen jälkeen, "vara" on vaihevara ja $M_s$
herkkyyshuippu; kaksi viimeistä mittaavat etäisyyttä
epästabiilisuuteen (luku 7), ja niistä $M_s$:n pitäisi olla alle
kahden.

```{.tuloste tiedosto="esimerkit/05-viritys.odotettu" asti="lambda = 5 L"}
```

Zieglerin ja Nicholsin viritykset ovat nopeita mutta heiluvia: ylitys
on 40–90 %. Rajakokeen PI-viritys on käyttökelvoton, sillä vaihevaraa on
kahdeksan astetta. PID-versiot kompensoivat häiriön hyvin, mutta
asetusarvon muutos saa lähdön heilahtamaan pahasti.

Lambda-viritys tuottaa rauhallisen vasteen. Arvolla $\lambda = L$
ylitys on 9 % ja varat hyvät. Häiriön kompensointi on hitaampaa kuin
Zieglerin ja Nicholsin PID-säätimillä, koska säädin on PI ja varovainen.
Taulukon neljä alinta riviä näyttävät, mitä $\lambda$ tekee: jokainen
kaksinkertaistus hidastaa häiriön kompensointia samassa suhteessa ja
kasvattaa varoja.

## Kun malli on väärä

Viritys laskettiin mallille, jonka viive on 20 sekuntia. Entä jos
todellinen prosessi onkin hitaampi kuin kokeessa – anturi on siirretty
kauemmas tai suodatusta on lisätty? Seuraavassa uunin todellinen viive
on kasvatettu viidestä viiteentoista sekuntiin, mutta viritykset ovat
ennallaan:

```{.python tiedosto="esimerkit/05-viritys.py" osa="viive"}
```

```{.tuloste tiedosto="esimerkit/05-viritys.odotettu" alkaen="todellinen viive"}
```

![Kolme viritystä mallin mukaisella uunilla ja uunilla, jonka viive on
kymmenen sekuntia oletettua pidempi. Asetusarvo nousee alussa, ja ovi
avataan 800 sekunnin kohdalla.](kuvat/viritys.png){width=100%}

Rajakokeen PID-viritys muuttuu epästabiiliksi, ja askelkokeen
virityksellä ylitys on 96 % ja vaihevaraa jäljellä 15 astetta.
Lambda-viritys hidastuu hieman ja ylitys
kasvaa 24 %:iin, mutta säätö toimii. Varovaisuus ei ole hukkaan
heitettyä suorituskykyä, vaan vakuutus sitä vastaan, että prosessi
muuttuu.

## Käytännössä

- **Käytä lambda-viritystä ja aloita arvosta $\lambda = L$.** Nopeuta
  vasta, kun näet, että varaa on. Jos prosessi vaihtelee paljon, valitse
  suurempi $\lambda$.
- **Älä aja rajakoetta tuotantolaitteella.** Prosessin vieminen
  stabiilisuuden rajalle on riski. Relekoe (luku 13) antaa samat luvut
  hallitusti.
- **Viritä hitaimman ja vaikeimman toimintapisteen mukaan.** Viritys,
  joka toimii pahimmassa tapauksessa, toimii muissakin, vain hitaammin.
- **Kokeile viritystä häiriöllä, ei vain asetusarvon askeleella.**
  Useimmat piirit ovat häiriön kompensointia varten, ja asetusarvon
  vasteen voi korjata erikseen (luku 6).
- **Kirjaa ylös, mistä viritys on peräisin:** malli, menetelmä ja
  $\lambda$. Puolen vuoden päästä joku haluaa tietää, miksi luvut ovat
  mitä ovat.

## Itsearviointi

- Osaat laskea PI- ja PID-virityksen Zieglerin ja Nicholsin taulukoista
  ja selittää, miksi tulos on usein liian aggressiivinen.
- Osaat virittää PI-säätimen lambda-säännöllä prosessimallista ja
  valita $\lambda$:n tilanteen mukaan.
- Osaat vertailla virityksiä ylityksen, asettumisajan, häiriön
  kompensoinnin ja varojen perusteella.
- Osaat perustella, miksi varovainen viritys kestää mallivirhettä
  paremmin.
