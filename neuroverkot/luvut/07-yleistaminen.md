# Yleistäminen ja regularisointi

Verkossa on usein enemmän parametreja kuin opetusesimerkkejä, joten se
pystyy opettelemaan opetusjoukon ulkoa. Taidon *Koneoppiminen* käsitteet
pätevät sellaisinaan: opetusvirhe ei kerro mitään, validointijoukko
mittaa yleistämistä ja testijoukkoa käytetään kerran. Tässä luvussa
ylisovitus tehdään näkyväksi oppimiskäyrillä ja käydään läpi keinot,
joilla sitä hillitään verkoissa.

## Ylisovitus oppimiskäyrillä

Jotta ilmiö näkyy selvästi, tehdään tehtävästä tarkoituksella vaikea:
vain 300 opetuskuvaa, ja joka neljännen luokka on arvottu uudelleen.
Validointi- ja testijoukot ovat puhtaita (funktio `kohinaiset_numerot`
tiedostossa `aineistot.py`).

Verkossa 64–128–10 on 9610 parametria eli yli kolmekymmentä jokaista
opetuskuvaa kohti. Opetetaan sitä 200 epookkia ja kirjataan häviö
molemmissa joukoissa:

```{.python tiedosto="esimerkit/07-ylisovitus.py" osa="opetus"}
```

```{.tuloste tiedosto="esimerkit/07-ylisovitus.odotettu"}
```

![Oppimiskäyrät. Opetushäviö laskee nollaan, vaikka neljännes luokista on väärin: verkko opettelee virheet ulkoa. Validointihäviö kääntyy nousuun epookin 13 jälkeen ja osuvuus putoaa.](kuvat/ylisovitus.png){width=78%}

Käyrissä on kolme vaihetta. Aluksi molemmat häviöt laskevat: verkko
oppii numeroiden yleiset piirteet. Epookin 13 kohdalla validointihäviö
on pienimmillään. Sen jälkeen opetushäviö jatkaa kohti nollaa, mutta
validointihäviö kasvaa ja osuvuus putoaa 0,87:stä 0,71:een. Verkko
käyttää kapasiteettinsa väärien luokkien muistamiseen, ja se
vääristää päätösrajoja myös puhtaille kuville.

Opetushäviö nolla aineistossa, jossa neljännes vastauksista on väärin,
on varma ulkoa oppimisen merkki. Oikeassa työssä virheiden osuutta ei
tiedetä, ja ainoa näkyvä merkki on käyrien erkaneminen.

## Aikainen pysäytys

Yksinkertaisin vastalääke on lopettaa ajoissa. **Aikainen pysäytys**
(engl. early stopping) seuraa validointihäviötä ja palauttaa mallin
siitä kohdasta, jossa se oli pienin:

```{.python tiedosto="esimerkit/07-ylisovitus.py" osa="pysaytys"}
```

Kärsivällisyys tarvitaan, koska validointihäviö on kohinainen ja voi
nousta hetkeksi ennen uutta laskua. Käytännössä parhaan mallin painot
talletetaan aina, kun validointihäviö paranee.

Aikainen pysäytys on regularisointia: lyhyt opetus ei ehdi viedä
painoja kauas pienistä alkuarvoista. Sillä on myös hinta, joka koskee
kaikkea validointijoukolla tehtävää valintaa. Kun pysäytyskohta
valitaan validointijoukolla, sama joukko ei enää anna harhatonta
arviota mallin virheestä. Lopullinen arvio tarvitsee testijoukon.

## Painojen vaimennus

**Painojen vaimennus** (engl. weight decay) on taidon *Koneoppiminen*
L2-regularisointi. Häviöön lisätään termi $\tfrac{\lambda}{2}
\lVert \mathbf{w} \rVert^2$, jonka gradientti on $\lambda \mathbf{w}$.
Päivityksessä se näkyy painojen kutistumisena jokaisella askeleella:

$$\mathbf{w} \leftarrow (1 - \eta\lambda)\,\mathbf{w} - \eta \nabla L .$$

Paino pysyy suurena vain, jos data jatkuvasti perustelee sen.
Yksittäisen väärän esimerkin muistaminen vaatii suuria painoja, joten
vaimennus osuu juuri siihen. Vakiotermejä ja normalisoinnin
parametreja ei yleensä vaimenneta.

## Dropout

**Dropout** nollaa opetuksen aikana satunnaisen osan kerroksen
ulostuloista jokaisella eteenpäin kululla. Verkko ei voi luottaa
yksittäiseen neuroniin tai neuronien tarkkaan yhteispeliin, vaan saman
tiedon on kuljettava monta reittiä.

```{.python tiedosto="esimerkit/04-pienverkko/pienverkko.py" osa="pudotus"}
```

Jäljelle jäävät arvot jaetaan säilymistodennäköisyydellä, jotta
kerroksen ulostulon odotusarvo pysyy samana. Näin ennustettaessa ei
tarvita mitään korjausta: dropout vain kytketään pois. Ennuste vastaa
suunnilleen keskiarvoa kaikista niistä harvennetuista verkoista, joita
opetuksen aikana käytettiin.

## Datan lisäys

Paras regularisointi on lisää dataa. **Datan lisäys** (engl. data
augmentation) tuottaa sitä muuntamalla opetusesimerkkejä tavalla, joka
ei muuta oikeaa vastausta. Numero on sama numero, vaikka sitä siirtää
pikselin:

```{.python tiedosto="esimerkit/07-regularisointi.py" osa="lisays"}
```

Jokaisella epookilla verkko näkee kuvista hieman eri versiot, joten
yksittäisten pikselien ulkoa opettelu ei auta. Lisäys on tapa kertoa
mallille, mille muutoksille tuloksen pitää olla tunteeton. Muunnoksen
on oltava tehtävälle oikea: kuvien peilaus sopii eläinkuville mutta ei
kirjaimille, ja 180 asteen kierto muuttaa kuutosen yhdeksiköksi.

## Koe: keinot erikseen ja yhdessä

```{.python tiedosto="esimerkit/07-regularisointi.py" osa="koe"}
```

```{.tuloste tiedosto="esimerkit/07-regularisointi.odotettu"}
```

Ilman regularisointia verkko muistaa opetusjoukon täysin (1,00) ja
testiosuvuus on 0,72. Jokainen keino parantaa tulosta:

- **Painojen vaimennus** auttaa tässä eniten. Opetusosuvuus 0,76 on
  lähes sama kuin oikein merkittyjen kuvien osuus opetusjoukossa
  (0,75): verkko ei enää opettele virheitä.
- **Dropout** nostaa testiosuvuuden 0,80:een, vaikka opetusjoukko
  opitaan yhä lähes täysin.
- **Datan lisäys** estää ulkoa opettelun ja parantaa lisäksi
  siirtojen sietoa.
- **Kaikki kolme yhdessä on huonompi kuin paras yksinään.** Opetusosuvuus
  0,64 on jo alle oikeiden luokkien osuuden: malli on alisovitettu.
  Regularisoinnin voimakkuus on hyperparametri, ja liika on yhtä huono
  kuin liian vähän.

Kertoimet (vaimennus 1,0 ja dropout 0,5) on valittu kokeilemalla. Oikeassa
työssä ne valitaan validointijoukolla kuten taidossa *Koneoppiminen*.

## Suuret mallit ja kaksoislaskeuma

Klassinen kuva sanoo, että testivirhe on mallin koon funktiona
U-käyrä: liian pieni malli alisovittaa, liian suuri ylisovittaa.
Hyvin suurilla verkoilla on havaittu, että kun mallia kasvatetaan
yli sen pisteen, jossa se juuri pystyy muistamaan opetusdatan,
testivirhe voi kääntyä uudelleen laskuun. Ilmiötä kutsutaan
**kaksoislaskeumaksi** (engl. double descent). Käytännön johtopäätös
on vaatimaton: parametrien määrä yksin ei kerro, ylisovittaako malli.
Sen kertoo validointijoukko.

## Käytännössä

- **Piirrä opetus- ja validointihäviö samaan kuvaan** jokaisessa
  opetuksessa. Käyrien erkaneminen on ylisovituksen ainoa luotettava
  merkki.
- **Hanki ensin lisää dataa, sitten regularisoi.** Datan lisäys on
  kuvissa ja äänessä lähes aina kannattava.
- **Talleta paras malli validointihäviön mukaan.** Aikainen pysäytys on
  ilmainen ja toimii kaiken muun rinnalla.
- **Tavalliset lähtöarvot:** painojen vaimennus 0,01–0,1 AdamW:llä,
  dropout 0,1–0,5 täysin kytkettyjen kerrosten jälkeen.
- **Pidä testijoukko koskemattomana.** Jokainen sen perusteella tehty
  valinta tekee siitä validointijoukon.

## Itsearviointi

- Osaat tunnistaa oppimiskäyristä ylisovituksen ja kohdan, jossa
  opetus kannattaa pysäyttää.
- Osaat toteuttaa aikaisen pysäytyksen ja selittää, miksi sen jälkeen
  tarvitaan erillinen testijoukko.
- Osaat kirjoittaa painojen vaimennuksen päivityssääntönä ja kertoa,
  miksi se vaikeuttaa yksittäisten esimerkkien muistamista.
- Osaat toteuttaa dropoutin ja perustella skaalauksen
  säilymistodennäköisyydellä.
- Osaat valita tehtävälle sopivan datan lisäyksen ja antaa esimerkin
  muunnoksesta, joka rikkoisi luokan.
- Osaat tunnistaa tuloksista liian voimakkaan regularisoinnin.
