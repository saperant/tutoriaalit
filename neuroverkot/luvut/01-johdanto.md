# Johdanto {.runko-johdanto}

Neuroverkko on funktio, joka on koottu yksinkertaisista osista:
painotettu summa, epälineaarinen funktio ja taas painotettu summa,
monta kertaa peräkkäin. Osien painot ovat parametreja, ja ne sovitetaan
esimerkkeihin gradienttimenetelmällä täsmälleen kuten logistisessa
regressiossa. Uutta on vain se, että malli ei ole enää lineaarinen
piirteidensä suhteen: verkko oppii piirteensä itse.

Tästä yhdestä erosta seuraa koko ala. Kun kerroksia on monta, tarvitaan
menetelmä gradientin laskemiseen (takaisinlevitys), häviöfunktiolla on
monta minimiä ja tasannetta, alkuarvoilla on merkitystä, ja mallissa
voi olla enemmän parametreja kuin opetusesimerkkejä. Tutoriaali vastaa
kolmeen kysymykseen:

1. **Mitä verkko laskee?** Kerrokset, aktivointifunktiot ja rakenteet,
   jotka sopivat kuviin (konvoluutio) ja jonoihin (takaisinkytkentä ja
   huomio).
2. **Miten gradientti saadaan?** Ketjusääntö laskentagraafissa, käsin
   johdettuna ja omana automaattisena derivointina.
3. **Miksi opetus onnistuu tai epäonnistuu?** Optimoijat, alustus,
   normalisointi, regularisointi ja se, miten nämä näkyvät mittauksissa.

Kaikki toteutetaan itse NumPylla: takaisinlevitys, automaattinen
derivointi, optimoijat, konvoluutio, huomiomekanismi ja pieni
kielimalli. Verkot ovat pieniä ja ne opetetaan sekunneissa, mutta
jokainen osa on sama kuin suurissa malleissa. Valmiit kehykset
käsitellään vasta viimeisessä luvussa, ja silloin niiden käsitteet ovat
jo tuttuja.

## Esitiedot ja rajaus

Tutoriaali jatkaa suoraan taidosta *Koneoppiminen* ja olettaa sen
sisällön: häviö ja riski, logistinen regressio, softmax ja
ristientropia, gradienttimenetelmä ja stokastinen gradienttimenetelmä
(SGD) epookkeineen, L2-regularisointi, harha ja varianssi, validointi
sekä luokittelun mittarit. Merkinnät ja termit ovat samat. Matematiikasta
tarvitaan *Lineaarialgebra* (matriisitulo, transpoosi, normi) ja
*Differentiaali- ja integraalilaskenta* (osittaisderivaatta, gradientti
ja ketjusääntö).

Rajaus:

- **Suuret kielimallit käsitellään yleisellä tasolla.** Luvut 11 ja 12
  selittävät, mistä kielimalli koostuu, miten se opetetaan ja mitä se
  ei voi tietää. Kehotteiden kirjoittaminen, yksittäiset tuotteet,
  ohjelmointirajapinnat ja agenttikehykset eivät kuulu tähän.
- **Kehyksiä ei käytetä.** Suuri malli opetetaan aina kehyksellä ja
  grafiikkasuorittimella. Miksi näin on, kerrotaan luvussa 12 ja taidossa
  *GPU-laskenta*.
- **Kuvien käsittely** laajemmin (suodatus, piirteet, kameramallit)
  kuuluu taitoon *Konenäkö (OpenCV)*.
- **Haku, päättely, suunnittelu ja vahvistusoppiminen** kuuluvat
  taitoon *Tekoälyn perusteet: haku, päättely ja päätöksenteko*.
  Neuroverkko on tekoälyn yksi menetelmäperhe, ei koko ala.

## Työkalut

Esimerkit on testattu Python 3.13:lla, NumPy 2.5:llä ja scikit-learn
1.9.1:llä. Scikit-learnia käytetään vain yhden aineiston lataamiseen ja
Matplotlibia vain kuvien piirtämiseen.

```text
python3 -m pip install numpy scikit-learn==1.9.1 matplotlib
```

Tutoriaalissa on kaksi aineistoa. Ensimmäinen on kaksi lomittaista
kaarta tasossa. Se on tarpeeksi pieni piirrettäväksi ja tarpeeksi
vaikea, ettei suora riitä:

```{.python tiedosto="esimerkit/04-pienverkko/aineistot.py" osa="kaaret"}
```

Toinen on scikit-learnin mukana tuleva käsin kirjoitettujen numeroiden
aineisto: 1797 harmaasävykuvaa, joissa on 8 × 8 pikseliä. Se ei vaadi
verkkoyhteyttä, ja sillä opettaa verkon sekunnissa. Pikselit skaalataan
välille 0–1, ja kuvista erotetaan satunnainen neljännes testijoukoksi.

![Numeroaineiston kuvia, kaksi jokaisesta luokasta. Jokainen kuva on 64 lukua väliltä 0–1.](kuvat/numerokuvat.png){width=85%}

Satunnaislukugeneraattorien siemenet ovat kiinteitä, joten jokainen
ajo antaa saman tuloksen. Liukulukulaskennan viimeiset numerot voivat
silti vaihdella koneesta toiseen, koska matriisitulon laskujärjestys
riippuu suorittimesta. Siksi tulosteissa on pyöristettyjä lukuja ja
kynnysvertailuja.

## Ensimmäinen esimerkki: suora ei riitä

Luokitellaan kaarien pisteet kahdella mallilla. Ensimmäinen on
logistinen regressio taidosta *Koneoppiminen*:

```{.python tiedosto="esimerkit/01-ensimmainen.py" osa="lineaarinen"}
```

Toinen malli lisää väliin yhden kerroksen. Syöte kerrotaan ensin
matriisilla $W_1$ ja viedään funktion tanh läpi. Tulos on kahdeksan
lukua, **piilokerros** $\mathbf{h}$. Logistinen regressio tehdään näille
kahdeksalle luvulle, ei alkuperäisille koordinaateille:

```{.python tiedosto="esimerkit/01-ensimmainen.py" osa="verkko"}
```

Opetus on samaa gradienttimenetelmää. Uusi rivi on `piilovirhe`: se
kertoo, miten häviö muuttuu, kun piilokerroksen arvot muuttuvat. Luku 3
johtaa tämän rivin ketjusäännöstä. Molemmat mallit opetetaan 300
pisteellä ja arvioidaan sadalla:

```{.tuloste tiedosto="esimerkit/01-ensimmainen.odotettu"}
```

![Sama aineisto, kaksi mallia. Logistisen regression päätösraja on suora, joten kaarien päät jäävät väärälle puolelle. Verkon raja taipuu kaarien väliin.](kuvat/ensimmainen.png){width=82%}

Logistinen regressio erottaa luokat suoralla, ja joka kymmenes
testipiste jää väärälle puolelle. Verkko erottaa lähes kaikki. Verkon
viimeinen kerros on sekin lineaarinen luokitin, mutta se toimii
piilokerroksen muodostamassa kahdeksanulotteisessa avaruudessa, jossa
luokat erottuvat tasolla. Piilokerros on siis opittu piirremuunnos.
Taidossa *Koneoppiminen* piirteet (esimerkiksi polynomin termit)
valittiin käsin. Nyt ne ovat mallin parametreja.

## Merkinnät

| Merkintä | Merkitys |
|---|---|
| $n$, $d$ | havaintojen ja piirteiden määrä |
| $X$ | syötematriisi, $n \times d$, rivit havaintoja |
| $W_l$, $\mathbf{b}_l$ | kerroksen $l$ painomatriisi ja vakiotermit |
| $Z_l = A_{l-1} W_l + \mathbf{b}_l$ | kerroksen $l$ painotetut summat |
| $A_l = g(Z_l)$ | kerroksen $l$ ulostulot eli aktivaatiot, $A_0 = X$ |
| $g$ | aktivointifunktio |
| $L$ | häviö (erän keskiarvo) |
| $\eta$, $\lambda$ | askelpituus ja regularisointikerroin |
| $\theta$ | kaikki mallin parametrit yhtenä vektorina |

Havainnot ovat matriisien rivejä, kuten NumPyssa ja taidossa
*Koneoppiminen*. Siksi kerros kirjoitetaan muodossa $XW$ eikä $W\mathbf{x}$,
ja painomatriisin $W_l$ sarake $j$ sisältää kerroksen neuronin $j$
painot. Desimaalierotin on tekstissä pilkku ja koodissa ja tulosteissa
piste.

## Tutoriaalin rakenne

Luvut 2–4 rakentavat perustan: verkko, takaisinlevitys ja
automaattinen derivointi. Luvut 5–7 käsittelevät opetusta: optimointi,
syvien verkkojen signaalinkulku ja yleistäminen. Luvut 8–11 esittelevät
rakenteet kuville ja jonoille: konvoluutio, takaisinkytkentä, huomio ja
transformer. Luvut 12–14 käsittelevät suuria kielimalleja, muita
suuntauksia ja mallien rajoja. Luku 15 kokoaa nyrkkisäännöt ja vertaa
omaa toteutusta kehyksiin.
