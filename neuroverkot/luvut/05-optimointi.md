# Optimointi

Takaisinlevitys antaa gradientin. Tämä luku käsittelee sitä, mitä
gradientilla tehdään. Taidon *Koneoppiminen* stokastinen
gradienttimenetelmä on lähtökohta, ja sen päälle rakennetaan kolme
parannusta: momentti, parametrikohtainen askelpituus (Adam) ja
askelpituuden aikataulu.

Verkon häviö ei ole konveksi funktio. Siinä on satulapisteitä,
tasanteita ja kapeita laaksoja, eikä minimin löytymiselle ole takuuta.
Käytännössä riittää löytää parametrit, joilla häviö on pieni ja malli
yleistää, ja siihen nämä menetelmät on viritetty.

## Mini-erän gradientti on kohinainen arvio

Koko aineiston gradientti on yksittäisten havaintojen gradienttien
keskiarvo. Mini-erä arvioi tätä keskiarvoa otoksesta. Arvio on harhaton,
ja sen keskihajonta pienenee kuten otoskeskiarvon aina, kääntäen
verrannollisesti erän koon neliöjuureen (taito *Todennäköisyys ja
tilastot*). Mitataan tämä numeroaineistolla. Funktio `gradientti`
palauttaa häviön gradientin kaikkien parametrien suhteen yhtenä
vektorina:

```{.python tiedosto="esimerkit/05-erat.py" osa="mittaus"}
```

```{.tuloste tiedosto="esimerkit/05-erat.odotettu"}
```

Viimeinen sarake on lähes vakio, eli poikkeama on muotoa
$c/\sqrt{B}$. (Suurimmalla erällä se on hieman pienempi, koska 256
havaintoa on jo huomattava osa 1797 havainnon aineistosta.) Tästä
seuraa kaksi asiaa:

- **Pieni erä on tehokas.** Neljän havainnon erän gradientti poikkeaa
  oikeasta lähes kolme kertaa oikean gradientin pituuden verran, mutta
  silti se osoittaa keskimäärin oikeaan suuntaan. Erän
  nelinkertaistaminen maksaa neljä kertaa enemmän ja puolittaa kohinan.
  Samalla työllä neljä pientä askelta vie pidemmälle kuin yksi tarkka.
- **Kohina ei katoa.** Vakioaskeleella parametrit jäävät heilumaan
  minimin ympärille. Heilunnan suuruus kasvaa askelpituuden mukana ja
  pienenee erän koon mukana. Siksi askelta pienennetään opetuksen
  lopussa.

Kohinasta on myös hyötyä: se auttaa pois satulapisteistä ja toimii
lievänä regularisointina (luku 7).

## Momentti

Kapeassa laaksossa gradientti osoittaa lähes poikittain laakson
suuntaan nähden. Gradienttimenetelmä sahaa seinältä toiselle ja etenee
laakson pohjaa pitkin hitaasti. Taidossa *Koneoppiminen* tämä
selitettiin ehtoluvulla. **Momentti** korjaa asian pitämällä kirjaa
nopeudesta $\mathbf{v}$, joka on aiempien gradienttien vaimeneva summa:

$$\mathbf{v} \leftarrow \beta \mathbf{v} - \eta \nabla L, \qquad
  \theta \leftarrow \theta + \mathbf{v} .$$

Poikittaissuunnassa peräkkäiset gradientit ovat vastakkaismerkkisiä ja
kumoavat toisensa. Laakson suunnassa ne ovat samanmerkkisiä ja
kertyvät: jos gradientti pysyy vakiona, nopeus lähestyy arvoa
$-\eta \nabla L / (1 - \beta)$. Kun $\beta = 0{,}9$, tehollinen askel
laakson suunnassa on kymmenkertainen. Toteutus on luokan `SGD` kolme
riviä (luku 4).

Koe: funktio $f(\mathbf{w}) = \tfrac12 (w_1^2 + 100\, w_2^2)$, jonka
ehtoluku on 100.

```{.python tiedosto="esimerkit/05-optimoijat.py" osa="laakso"}
```

```{.tuloste tiedosto="esimerkit/05-optimoijat.odotettu" rivit="1-4"}
```

![Kolmen optimoijan 60 ensimmäistä askelta kapeassa laaksossa. Gradienttimenetelmä vaimentaa poikittaisen heilunnan mutta etenee hitaasti. Momentti ja Adam etenevät laakson suunnassa moninkertaisella nopeudella.](kuvat/laakso.png){width=85%}

Gradienttimenetelmän askelpituutta rajoittaa jyrkin suunta
($\eta < 2/100$), ja loivassa suunnassa jokainen askel pienentää
virhettä vain kertoimella $1 - \eta$. Momentti pääsee perille noin
kolmanneksella askelista.

## Adam

Momentti käyttää samaa askelpituutta kaikille parametreille.
Verkossa gradienttien suuruus vaihtelee kuitenkin kerroksesta ja
parametrista toiseen monta kertaluokkaa (luku 6). **Adam** antaa
jokaiselle parametrille oman askelpituuden. Johdetaan se kolmessa
vaiheessa.

**1. Gradientin liukuva keskiarvo.** Kuten momentissa, kohinaa
tasoitetaan eksponentiaalisella keskiarvolla:

$$m_t = \beta_1 m_{t-1} + (1 - \beta_1)\, g_t .$$

**2. Gradientin suuruuden arvio.** Sama keskiarvo lasketaan gradientin
neliölle. Sen neliöjuuri kertoo, kuinka suuria tämän parametrin
gradientit tyypillisesti ovat:

$$v_t = \beta_2 v_{t-1} + (1 - \beta_2)\, g_t^2 .$$

**3. Harhan korjaus.** Molemmat keskiarvot alkavat nollasta, joten
alussa ne ovat liian pieniä. Jos gradientin odotusarvo on vakio
$\mathrm{E}[g]$, rekursion auki kirjoittaminen antaa

$$\mathrm{E}[m_t] = (1 - \beta_1) \sum_{i=1}^{t} \beta_1^{\,t-i}\,
  \mathrm{E}[g] = (1 - \beta_1^{\,t})\, \mathrm{E}[g] ,$$

joten jakamalla tekijällä $1 - \beta_1^{\,t}$ saadaan harhaton arvio.
Sama pätee $v_t$:lle. Päivitys on korjattujen arvioiden suhde:

$$\hat m_t = \frac{m_t}{1 - \beta_1^{\,t}}, \qquad
  \hat v_t = \frac{v_t}{1 - \beta_2^{\,t}}, \qquad
  \theta \leftarrow \theta - \eta \, \frac{\hat m_t}{\sqrt{\hat v_t} +
  \varepsilon} .$$

Kaikki laskut tehdään alkioittain. Osamäärä $\hat m/\sqrt{\hat v}$ on
gradientin keskiarvon suhde sen tyypilliseen suuruuteen, ja se on
itseisarvoltaan korkeintaan noin yksi. Tästä seuraavat Adamin
ominaisuudet:

- **Askeleen pituus on noin $\eta$ jokaiselle parametrille**
  riippumatta siitä, onko sen gradientti luokkaa $10^{-6}$ vai $10^{2}$.
  Häviön kertominen vakiolla ei muuta päivitystä.
- **Epävarmassa suunnassa askel lyhenee.** Jos gradientin merkki
  vaihtelee, $\hat m$ on pieni mutta $\hat v$ ei, ja osamäärä pienenee.
- **$\varepsilon$** estää nollalla jakamisen ja rajoittaa askelta, kun
  gradientti on hyvin pieni.

```{.python tiedosto="esimerkit/04-pienverkko/pienverkko.py" osa="adam"}
```

Oletusarvot $\beta_1 = 0{,}9$ ja $\beta_2 = 0{,}999$ toimivat lähes
aina. Toteutuksessa painojen vaimennus (luku 7) vähennetään painoista
suoraan eikä lisätä gradienttiin. Jos se lisättäisiin gradienttiin,
jako tekijällä $\sqrt{\hat v}$ muuttaisi sen suuruuden parametrikohtaisesti.
Tätä muunnelmaa kutsutaan nimellä AdamW.

Laaksokokeessa Adam tarvitsee suunnilleen saman määrän askelia kuin
momentti. Verrataan vielä numeroita luokittelevalla verkolla 64–32–10,
samasta alkutilasta ja samoilla erillä (askelpituudet: SGD ja momentti
0,05, Adam 0,01):

```{.tuloste tiedosto="esimerkit/05-optimoijat.odotettu" rivit="6-10"}
```

![Opetushäviö epookeittain kolmella optimoijalla (logaritminen asteikko). Momentti ja Adam ovat tässä tehtävässä tasoissa, ja molemmat ovat pelkkää SGD:tä selvästi nopeampia.](kuvat/optimoijat.png){width=58%}

Tulos on tyypillinen: hyvin viritetty momentti ja Adam ovat pienessä
verkossa yhtä hyviä. Adamin etu on, että se toimii kohtuullisesti
ilman viritystä hyvin erilaisissa rakenteissa. Transformer-malleissa
(luku 11) se tai AdamW on käytännössä ainoa vaihtoehto. Kuvien
konvoluutioverkoissa SGD momentilla on edelleen yleinen.

## Askelpituus ja aikataulu

Askelpituus on verkon opetuksen tärkein hyperparametri. Kokeillaan
neljää vakioarvoa ja yhtä aikataulua SGD:llä ja momentilla:

```{.python tiedosto="esimerkit/05-aikataulu.py" osa="aikataulu"}
```

Opetussilmukassa optimoijan askelpituus asetetaan ennen jokaista
askelta funktion arvoon. Verkko ja erät ovat samat kuin edellä, ja
epookkeja on 15.

```{.tuloste tiedosto="esimerkit/05-aikataulu.odotettu"}
```

![Vasemmalla aikataulu: lyhyt lineaarinen lämmittely ja kosinin muotoinen lasku. Oikealla erien häviön liukuva keskiarvo samalla huippuarvolla ilman aikataulua ja sen kanssa.](kuvat/aikataulu.png){width=85%}

Tulokset kattavat kaikki tavalliset tapaukset. Askel 0,002 on liian
pieni: 15 epookkia ei riitä. Askel 0,05 on hyvä. Askel 0,3 etenee
alussa nopeasti, mutta jää heilumaan, ja lopputulos on huonompi. Askel
1,0 hajaantuu: häviö päätyy suuremmaksi kuin arvaamalla ($\ln 10
\approx 2{,}30$) ja osuvuus arvauksen tasolle. Aikataulu,
jonka huippu on 0,3, antaa parhaan tuloksen, koska se kulkee
alkumatkan suurella askeleella ja pienentää askelta, kun ollaan lähellä.

**Lämmittely** suojaa alkua. Opetuksen ensimmäisillä askelilla
gradientit ovat suuria ja momentin ja Adamin keskiarvot vasta
muodostumassa, joten täysi askel voi heittää painot alueelle, josta
ei palata. Muutaman prosentin lämmittely on halpa vakuutus, ja
transformer-malleissa se on käytännössä pakollinen.

## Käytännössä

- **Aloita Adamilla tai AdamW:llä ja askeleella $10^{-3}$.** Jos häviö
  hajaantuu, pienennä askelta kertoimella 3–10. Jos se laskee hitaasti
  ja tasaisesti, kasvata.
- **Hae askelpituus logaritmisella asteikolla** (0,0001, 0,0003, 0,001,
  …). Oikea suuruusluokka ratkaisee enemmän kuin mikään muu valinta.
- **Käytä aikataulua, kun tulos on tärkeä:** lyhyt lämmittely ja lasku
  kohti nollaa. Vakioaskel riittää kokeiluun.
- **Erän koon määrää yleensä muisti.** Jos erää kasvatetaan, myös
  askelpituutta voi kasvattaa, koska gradientti on tarkempi.
- **Rajoita gradientin normia, jos häviö piikittää.** Gradientin
  leikkaus (engl. gradient clipping) skaalaa koko gradientin, kun sen
  normi ylittää rajan. Se on vakiovaruste takaisinkytketyissä verkoissa
  ja transformereissa.
- **Piirrä häviö.** Hajaantuminen, liian pieni askel ja kohinaan
  juuttuminen näkyvät käyrästä heti.

## Itsearviointi

- Osaat selittää, miksi mini-erän gradientti on harhaton arvio ja miten
  sen kohina riippuu erän koosta.
- Osaat kirjoittaa momentin päivityssäännön ja perustella, miksi se
  nopeuttaa etenemistä kapeassa laaksossa.
- Osaat johtaa Adamin päivityksen ja harhankorjauksen ja kertoa, mitä
  parametrikohtainen normalisointi saa aikaan.
- Osaat tunnistaa häviökäyrästä liian suuren ja liian pienen
  askelpituuden.
- Osaat perustella lämmittelyn ja askelpituuden pienentämisen
  opetuksen lopussa.
