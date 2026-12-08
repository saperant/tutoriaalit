# Vahvistusoppiminen

Arvoiteraatio tarvitsee mallin: siirtymätodennäköisyydet ja palkkiot
jokaiselle tilalle ja toiminnolle. Usein mallia ei ole. Kukaan ei
ole mitannut, kuinka liukas lattia on, tai ympäristö on liian
monimutkainen kirjoitettavaksi tauluksi. Vahvistusoppimisessa
(*reinforcement learning*) agentti oppii toimimalla: se kokeilee,
näkee, mihin päätyi ja minkä palkkion sai, ja parantaa arviotaan
kokemuksen perusteella.

## Ympäristö ilman mallia

Oppijalle ympäristö on musta laatikko, jolla on yksi operaatio:
tee toiminto, saat seuraavan tilan ja palkkion. Edellisen luvun
varasto kääritään tällaiseksi rajapinnaksi. Siirtymämalli on yhä
olemassa, mutta vain ympäristön sisällä.

```{.python tiedosto="esimerkit/kirjasto/mdp.py" osa="ymparisto"}
```

**Mallipohjainen** oppija arvioi siirtymät ja palkkiot kokemuksesta
ja ratkaisee opitun mallin edellisen luvun menetelmillä. **Malliton**
oppija oppii suoraan toimintojen arvot; tässä luvussa käsitellään
sen tunnetuin algoritmi.

## Q-oppiminen

Toiminnon arvo $Q(s, a)$ on odotettu tuotto, kun tilassa $s$ tehdään
$a$ ja sen jälkeen toimitaan optimaalisesti. Jos $Q$ tunnetaan,
mallia ei tarvita: paras toiminto on se, jonka $Q$-arvo on suurin.
Bellmanin yhtälö $Q$-arvoille on
$$Q^*(s, a) = \sum_{s'} P(s' \mid s, a)\,\bigl[r + \gamma \max_{a'}
Q^*(s', a')\bigr].$$
Summa on odotusarvo seuraavan tilan yli, ja odotusarvon voi arvioida
näytteistä tuntematta jakaumaa. **Q-oppiminen** tekee juuri niin.
Jokaisen askelen $(s, a, r, s')$ jälkeen arviota siirretään kohti
yhden näytteen antamaa tavoitetta:
$$Q(s, a) \leftarrow Q(s, a) + \alpha\,\bigl[\,r + \gamma \max_{a'}
Q(s', a') - Q(s, a)\,\bigr].$$
Hakasulkeissa on **aikaerovirhe** (*temporal difference error*): ero
sen välillä, mitä yhden askelen jälkeen näyttää saatavan, ja mitä
aiemmin arvioitiin. **Oppimisnopeus** $\alpha$ määrää, kuinka suuri
osa virheestä korjataan kerralla. Pieni $\alpha$ keskiarvoistaa
satunnaisuuden pois mutta oppii hitaasti. Päivitys on arvoiteraation
näyteversio: odotusarvon tilalla on yksi havaittu siirtymä.

```{.python tiedosto="esimerkit/kirjasto/mdp.py" osa="q-oppiminen"}
```

## Tutkiminen ja hyödyntäminen

Päivityssääntö ei kerro, mikä toiminto valitaan. Jos agentti tekee
aina sen, mikä näyttää parhaalta, se ei koskaan saa tietää, olisiko
jokin kokeilematon toiminto parempi. Jos se kokeilee jatkuvasti,
se ei hyödy oppimastaan. Sama ristiriita ratkaistiin luvussa *Monte
Carlo -puuhaku* UCB1-säännöllä. Yksinkertaisin ratkaisu on
**ε-ahne** politiikka: todennäköisyydellä $\varepsilon$ valitaan
satunnainen toiminto, muuten paras tunnettu.

Q-oppiminen on **politiikasta riippumaton** (*off-policy*):
päivityksen maksimi olettaa, että jatkossa toimitaan parhaalla
tavalla, vaikka agentti todellisuudessa tutkii. Siksi se oppii
optimaalisen politiikan arvot samalla, kun se noudattaa toista.

Koe opettaa agenttia 3 000 jaksoa neljällä tutkimistavalla:

```{.python tiedosto="esimerkit/11-q-oppiminen.py" osa="opi"}
```

```{.python tiedosto="esimerkit/11-q-oppiminen.py" osa="vertailu"}
```

```{.tuloste tiedosto="esimerkit/11-q-oppiminen.odotettu" rivit="1-7"}
```

Sarake *oppiessa* on kaikkien opetusjaksojen keskituotto ja
*lopussa* viimeisten 500 jakson. *Opittu* on tuotto, kun opittua
Q-taulua noudatetaan ilman tutkimista, ja *samoja* kertoo, monessako
tilassa opittu toiminto on sama kuin arvoiteraation antama.

![Jaksotuotto sadan jakson liukuvana keskiarvona. Katkoviiva on
optimaalisen politiikan arvo 0,55. Suuri vakio-ε pitää tuoton
alhaalla; pienenevä ε päätyy
optimiin.](kuvat/oppiminen.png){width=54%}

Tulokset näyttävät ristiriidan molemmat puolet.

- **ε = 0,5** oppii lähes optimaalisen politiikan (0,546), mutta
  tuotto oppimisen aikana on negatiivinen: puolet toiminnoista on
  satunnaisia, ja kuilun lähellä se on kallista.
- **ε = 0,1** ansaitsee oppiessaan paremmin, mutta tutkii
  syrjäisiä tiloja niin harvoin, että kuudessa tilassa toiminto
  poikkeaa optimaalisesta.
- **ε = 0** näyttää toimivan yllättävän hyvin. Syy on alkuarvoissa:
  Q-taulu alkaa nollista ja jokainen askel maksaa, joten kokeiltu
  toiminto näyttää aluksi kokeilematonta huonommalta ja agentti
  tutkii tahtomattaan. Kun jokin reitti on löytynyt, tutkiminen
  loppuu, ja politiikka jää arvoon 0,515.
- **Pienenevä ε** yhdistää edut: aluksi tutkitaan laajasti, lopuksi
  hyödynnetään. Sen opittu politiikka yltää optimaaliseen tuottoon
  0,554.

Opittu politiikka ja alkuruudun Q-arvot tarkkoihin verrattuna:

```{.python tiedosto="esimerkit/11-q-oppiminen.py" osa="taulu"}
```

```{.tuloste tiedosto="esimerkit/11-q-oppiminen.odotettu" rivit="9-19"}
```

Kahdessa tilassa opittu toiminto poikkeaa arvoiteraation
politiikasta. Alarivin ruudussa kahden toiminnon tarkat arvot ovat
lähes samat (0,584 ja 0,589). Toinen on kuilun alapuolinen ruutu,
johon alkuruudusta lähtevä hyvä politiikka ei koskaan päädy, joten
virhe ei näy tuotossa. Usein käydyssä alkuruudussa Q-arvot eroavat
tarkoista enintään 0,02. Harvoin käydyissä tiloissa arviot ovat
karkeampia: oppija tuntee hyvin sen osan maailmaa, jossa se liikkuu.

## Milloin oppiminen suppenee

Q-oppiminen suppenee optimaalisiin arvoihin, kun kaksi ehtoa täyttyy.
Jokaista tilan ja toiminnon paria kokeillaan rajatta, eli tutkiminen
ei saa loppua kokonaan. Ja oppimisnopeus pienenee sopivasti, niin
että askelten summa on ääretön mutta niiden neliöiden summa
äärellinen, esimerkiksi $\alpha_n = 1/n$ parin $n$:nnellä
käyntikerralla. Vakio-$\alpha$ ei suppene tarkasti vaan jää
heilumaan oikean arvon ympärille, mutta seuraa muuttuvaa ympäristöä,
ja siksi sitä käytetään käytännössä.

## Taulukosta funktioon

Taulukko, jossa on rivi jokaiselle tilan ja toiminnon parille, toimii
vain pienissä ongelmissa. Se ei myöskään **yleistä**: kokemus yhdestä
ruudusta ei kerro mitään viereisestä. Suurissa ongelmissa $Q$
esitetään parametrisena funktiona $Q_\theta(s, a)$, ja päivitys
muuttaa parametreja aikaerovirheen suuntaan. Kun funktio on
neuroverkko, puhutaan syvästä vahvistusoppimisesta. Silloin edellä
kuvatut suppenemistakuut eivät enää päde sellaisinaan, ja
vakaa oppiminen vaatii lisätekniikoita. Funktion sovittaminen dataan
on taidon *Koneoppiminen* ja neuroverkot taidon *Neuroverkot ja
syväoppiminen* aihe.

Vahvistusoppimisen suurin kustannus on kokemus: pienikin ruudukko
vaati tuhansia jaksoja. Siksi oppiminen tehdään yleensä
simulaattorissa, ja jos malli tunnetaan, suunnittelu on lähes aina
tehokkaampaa.

## Käytännössä

- **Kysy ensin, onko malli saatavilla.** Jos siirtymät tunnetaan,
  arvoiteraatio tai puuhaku ratkaisee ongelman murto-osalla
  kokemuksesta.
- **Vähennä tutkimista ajan myötä**, mutta älä päästä sitä nollaan,
  jos ympäristö voi muuttua.
- **Erota oppimisen ja opitun tuotto.** Mittaa opittu politiikka
  erikseen ilman tutkimista ja usealla siemenellä.
- **Vertaa tunnettuun ratkaisuun.** Pienessä ongelmassa
  arvoiteraatio antaa vastauksen, jota vasten oppijan voi testata.

## Itsearviointi

- Osaat selittää, miten vahvistusoppiminen eroaa tunnetun MDP:n
  ratkaisemisesta.
- Osaat kirjoittaa Q-oppimisen päivityssäännön ja selittää
  aikaerovirheen ja oppimisnopeuden merkityksen.
- Osaat toteuttaa ε-ahneen tutkimisen ja perustella sen
  pienentämisen.
- Osaat nimetä Q-oppimisen suppenemisehdot ja syyn siihen, miksi
  taulukko ei riitä suuriin ongelmiin.
