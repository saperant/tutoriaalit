# Markovin päätösprosessit

Suunnitelma on toimintojono, ja se toimii vain, jos jokainen toiminto
onnistuu. Kun robotin pyörät luistavat tai asiakas ei vastaa
odotetusti, jono katkeaa ensimmäiseen yllätykseen. Epävarmassa
ympäristössä ratkaisun täytyy kertoa, mitä tehdä jokaisessa
tilanteessa, johon voidaan joutua. Markovin päätösprosessi on malli
tällaiselle peräkkäiselle päätöksenteolle, ja tässä luvussa se
ratkaistaan tarkasti kahdella algoritmilla.

## Malli

**Markovin päätösprosessi** (*Markov decision process*, MDP)
koostuu neljästä osasta:

- **tilat** $s$ ja **toiminnot** $a$
- **siirtymämalli** $P(s' \mid s, a)$: todennäköisyys päätyä tilaan
  $s'$, kun tilassa $s$ tehdään $a$
- **palkkio** $R$: luku, jonka agentti saa siirtymästä
- **alennuskerroin** $\gamma \in [0, 1]$.

Markov-ominaisuus tarkoittaa, että seuraava tila riippuu vain
nykyisestä tilasta ja toiminnosta, ei siitä, miten tilaan päädyttiin.
Tavoitetta ei anneta maalitilana vaan palkkioina, ja agentti pyrkii
maksimoimaan niiden summan odotusarvon.

Esimerkkinä on varastorobotti liukkaalla lattialla. Robotti liikkuu
aiottuun suuntaan todennäköisyydellä 0,8 ja luisuu muuten
jompaankumpaan sivusuuntaan. Latausasema antaa palkkion +1 ja
lastauskuilu −1, ja molemmat päättävät jakson. Jokainen muu askel
maksaa 0,04.

```{.python tiedosto="esimerkit/kirjasto/mdp.py" osa="maailma"}
```

```{.python tiedosto="esimerkit/10-arvoiteraatio.py" osa="kartta"}
```

Robotti lähtee vasemmasta alakulmasta. Latausasema on oikeassa
yläkulmassa ja kuilu heti sen alla, joten lyhin reitti kulkee kuilun
vierestä.

## Tuotto, politiikka ja arvo

Jakson **tuotto** on palkkioiden alennettu summa
$$G = r_1 + \gamma r_2 + \gamma^2 r_3 + \dots$$
Alennuskerroin $\gamma < 1$ painottaa lähitulevaisuutta ja pitää
summan äärellisenä, vaikka jakso ei päättyisi koskaan. Kun jokainen
jakso päättyy varmasti, voidaan käyttää arvoa $\gamma = 1$, kuten
tässä esimerkissä.

**Politiikka** (*policy*) $\pi$ on funktio tiloista toimintoihin:
se kertoo, mitä tehdään kussakin tilassa. Politiikka korvaa
suunnitelman. Tilan **arvo** $V^\pi(s)$ on tuoton odotusarvo, kun
tilasta $s$ lähtien noudatetaan politiikkaa $\pi$. **Optimaalinen
politiikka** $\pi^*$ maksimoi arvon jokaisessa tilassa yhtä aikaa, ja
sen arvofunktiota merkitään $V^*$.

## Bellmanin yhtälö

Optimaalinen arvo toteuttaa rekursiivisen ehdon. Tilan arvo on
parhaan toiminnon odotettu välitön palkkio lisättynä seuraavan tilan
alennetulla arvolla:
$$V^*(s) = \max_a \sum_{s'} P(s' \mid s, a)\,\bigl[R(s') + \gamma
V^*(s')\bigr].$$
Tämä on **Bellmanin optimaalisuusyhtälö**. Maksimoitavaa lauseketta
kutsutaan toiminnon arvoksi $Q^*(s, a)$, ja optimaalinen politiikka
valitsee jokaisessa tilassa toiminnon, jonka $Q$-arvo on suurin.
Esimerkissä palkkio riippuu vain tilasta, johon saavutaan.

```{.python tiedosto="esimerkit/kirjasto/mdp.py" osa="q-arvo"}
```

Yhtälöitä on yksi jokaista tilaa kohden. Ne eivät ole lineaarisia,
koska mukana on maksimi, joten niitä ei voi ratkaista yhtälöryhmänä
suoraan.

## Arvoiteraatio

**Arvoiteraatio** (*value iteration*) käyttää Bellmanin yhtälöä
päivityssääntönä. Aloitetaan nollista ja lasketaan jokaiselle tilalle
uusi arvo edellisen kierroksen arvoista:
$$V_{k+1}(s) = \max_a \sum_{s'} P(s' \mid s, a)\,\bigl[R(s') + \gamma
V_k(s')\bigr].$$
Arvon $V_k$ voi tulkita parhaaksi odotetuksi tuotoksi, kun askelia on
jäljellä $k$. Tieto palkkioista leviää päätetiloista kierros
kerrallaan kauemmas, samaan tapaan kuin dynaamisessa ohjelmoinnissa.

```{.python tiedosto="esimerkit/kirjasto/mdp.py" osa="arvoiteraatio"}
```

```{.python tiedosto="esimerkit/10-arvoiteraatio.py" osa="ratkaisu"}
```

```{.tuloste tiedosto="esimerkit/10-arvoiteraatio.odotettu" rivit="1-10"}
```

Päätetilojen arvo on nolla, koska niiden palkkio saadaan
saavuttaessa eikä niistä jatketa.

Arvot kasvavat latausasemaa kohti, ja politiikka seuraa nousua.
Kiinnostavin ruutu on kuilun vieressä vasemmalla, rivillä 1 ja
sarakkeessa 5 (numerointi alkaa nollasta). Toimintojen arvot siinä:

```{.python tiedosto="esimerkit/10-arvoiteraatio.py" osa="toiminnot"}
```

```{.tuloste tiedosto="esimerkit/10-arvoiteraatio.odotettu" rivit="12-16"}
```

Itään ajaminen veisi suoraan kuiluun. Pohjoinen on paras, vaikka
siinä on kymmenen prosentin riski luisua itään. Länteen, päin
seinää, ajaminen on lähes yhtä hyvä: robotti ei koskaan luisu kuiluun,
mutta etenee vain luisumalla ja maksaa odottelusta askelpalkkioita.
Politiikka punnitsee riskin ja ajan täsmälleen mallin lukujen mukaan.

![Arvofunktio ja optimaalinen politiikka kahdella askelpalkkiolla.
Väri ja luku kertovat tilan arvon, nuoli parhaan toiminnon.
Yläkuvassa alarivin oikeasta päästä kierretään vasemmalle, kauas
kuilusta; alakuvassa kalliimpi askel ajaa robotin lyhintä reittiä
kuilun viertä.](kuvat/arvot.png){width=46%}

## Suppeneminen

Miksi toisto päätyy oikeaan vastaukseen? Merkitään päivitystä
operaattorilla $B$, jolloin $V_{k+1} = BV_k$. Kun $\gamma < 1$, $B$
on **kutistava kuvaus**: se tuo mitkä tahansa kaksi arvofunktiota
lähemmäs toisiaan kertoimella $\gamma$ suurimman eron mielessä,
$$\max_s \bigl|BV(s) - BV'(s)\bigr| \le \gamma \max_s
\bigl|V(s) - V'(s)\bigr|.$$
Perustelu on lyhyt. Kahden maksimin ero on enintään suurin ero
maksimoitavien välillä, ja toiminnon $a$ kohdalla ero on
$\gamma \sum_{s'} P(s' \mid s, a)\,[V(s') - V'(s')]$, painotettu
keskiarvo eroista kerrottuna luvulla $\gamma$. Keskiarvo ei voi
ylittää suurinta eroa.

Kutistavalla kuvauksella on täsmälleen yksi kiintopiste, ja
Bellmanin yhtälön mukaan se on $V^*$. Koska $BV^* = V^*$, virhe
pienenee jokaisella kierroksella vähintään kertoimella $\gamma$:
$$\max_s |V_k(s) - V^*(s)| \le \gamma^k \max_s |V_0(s) - V^*(s)|.$$
Suppeneminen ei riipu alkuarvauksesta.

```{.python tiedosto="esimerkit/10-arvoiteraatio.py" osa="suppeneminen"}
```

```{.tuloste tiedosto="esimerkit/10-arvoiteraatio.odotettu" rivit="18-23"}
```

![Suurin arvon muutos kierroksittain kolmella alennuskertoimella.
Pisteviiva on kutistuvuuden takaama yläraja kertoimelle 0,9;
mitattu suppeneminen on sitä nopeampaa, koska päätetilat katkaisevat
jaksot.](kuvat/suppeneminen.png){width=60%}

Peräkkäisten muutosten suhde ei kertaakaan ylitä arvoa 0,9, kuten
teoria lupaa. Kun $\gamma = 1$, kutistuvuus ei päde, mutta iteraatio
suppenee tässä silti, koska optimaalisella politiikalla jokainen jakso
päättyy. Politiikka vakiintuu yleensä paljon aiemmin kuin arvot:
toimintojen järjestys ei muutu, vaikka arvojen viimeiset desimaalit
vielä elävät.

## Politiikkaiteraatio

**Politiikkaiteraatio** (*policy iteration*) hakee suoraan
politiikkaa. Se vuorottelee kahta vaihetta. **Arviointi** laskee
nykyisen politiikan arvot; koska toiminto on kiinnitetty, maksimia ei
ole ja yhtälöt ovat lineaarisia. **Parantaminen** vaihtaa jokaiseen
tilaan toiminnon, joka on näiden arvojen valossa paras. Jos mikään ei
muutu, politiikka on optimaalinen.

```{.python tiedosto="esimerkit/kirjasto/mdp.py" osa="politiikkaiteraatio"}
```

```{.python tiedosto="esimerkit/10-politiikka.py" osa="vertailu"}
```

```{.tuloste tiedosto="esimerkit/10-politiikka.odotettu" rivit="1-3"}
```

Menetelmät päätyvät samaan politiikkaan ja samoihin arvoihin.
Politiikkaiteraatio tarvitsee vain viisi parannuskierrosta, koska
politiikkoja on äärellinen määrä ja jokainen kierros aidosti parantaa.
Yksi kierros on kuitenkin kalliimpi, sillä arviointi on itse
iteraatio. Ilman alennusta arviointi edellyttää lisäksi, että
politiikka päätyy varmasti päätetilaan: täysin liukkaattomalla
lattialla seinää päin ajava politiikka ei pääty koskaan ja sen arvo
on $-\infty$.

## Malli määrää käyttäytymisen

Politiikka on mallin seuraus, ja pieni muutos palkkioissa voi muuttaa
käyttäytymistä laadullisesti:

```{.python tiedosto="esimerkit/10-politiikka.py" osa="palkkio"}
```

```{.tuloste tiedosto="esimerkit/10-politiikka.odotettu" rivit="5-9"}
```

```{.tuloste tiedosto="esimerkit/10-politiikka.odotettu" rivit="23-27"}
```

Kun askel on lähes ilmainen (−0,01), robotti on varovainen: kuilun
vieressä se ajaa päin seinää ja odottaa, että luisuminen vie sen
turvalliseen suuntaan. Kun askel maksaa kaksi yksikköä, mikä tahansa
loppu on parempi kuin jatkaminen, ja kuilun vierestä robotti ajaa
suoraan kuiluun. Kumpikin on optimaalinen omalle palkkiofunktiolleen.
Edellä olevan arvokuvan alaosa näyttää välimuodon, askelpalkkion −0,3.

```{.python tiedosto="esimerkit/10-politiikka.py" osa="liukkaus"}
```

```{.tuloste tiedosto="esimerkit/10-politiikka.odotettu" rivit="29-31"}
```

Liukkaus heikentää saavutettavaa tuottoa, ja kun puolet siirroista
luistaa, kuilun vieressä ei enää kannata yrittää pohjoiseen.

Tästä seuraa käytännön opetus: **palkkiofunktio on määrittely**.
Agentti optimoi täsmälleen sen, mitä palkitaan, ei sitä, mitä
tarkoitettiin.

## Mitä malli ei kata

MDP olettaa, että agentti näkee tilansa. Jos tila näkyy vain
kohinaisten havaintojen läpi, ongelma on **osittain havaittava MDP**
(POMDP): agentti ylläpitää edellisen luvun suodattimella uskomusta
tilasta ja valitsee toiminnon uskomuksen perusteella. Tarkka ratkaisu
on laskennallisesti raskas jo pienissä malleissa.

Toinen raja on koko. Arvoiteraation kierros käy läpi jokaisen tilan,
toiminnon ja seuraajan. Varastoruudukossa tiloja on 23; shakissa
laillisia asemia on arviolta yli $10^{40}$. Suurissa ongelmissa
arvofunktio esitetään taulukon sijasta parametrisena funktiona, ja se
johtaa seuraavan luvun loppuun.

## Käytännössä

- **Tarkista Markov-ominaisuus.** Jos seuraava tila riippuu
  historiasta, lisää puuttuva tieto tilaan (esimerkiksi nopeus
  sijainnin lisäksi).
- **Suunnittele palkkio lopputuloksesta.** Palkitse tavoitteen
  saavuttamista, älä arvaustasi siitä, miten se saavutetaan, ja
  kokeile, miten politiikka muuttuu, kun palkkioita muutetaan.
- **Valitse alennuskerroin tarkoituksella.** Se määrää, kuinka
  pitkälle agentti katsoo: tehollinen horisontti on noin
  $1/(1-\gamma)$ askelta.
- **Testaa pienellä mallilla, jonka vastaus on ilmeinen.** Se
  paljastaa etumerkki- ja indeksivirheet.

## Itsearviointi

- Osaat määritellä Markovin päätösprosessin osat ja selittää, miksi
  ratkaisu on politiikka eikä toimintojono.
- Osaat kirjoittaa Bellmanin optimaalisuusyhtälön ja toteuttaa
  arvoiteraation.
- Osaat perustella arvoiteraation suppenemisen kutistavan kuvauksen
  avulla.
- Osaat toteuttaa politiikkaiteraation ja verrata sitä
  arvoiteraatioon.
- Osaat ennustaa, miten askelpalkkion ja epävarmuuden muutos
  vaikuttaa politiikkaan.
