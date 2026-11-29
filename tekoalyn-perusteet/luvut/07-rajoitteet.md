# Rajoitteiden tyydyttäminen

Tilahaussa tila on algoritmille musta laatikko: siitä tiedetään vain
seuraajat ja se, onko se maali. Moni ongelma on kuitenkin rakenteeltaan
avoin: on joukko muuttujia, kullekin sallitut arvot ja ehtoja, jotka
sitovat muuttujia toisiinsa. Kun rakenne kerrotaan algoritmille, se voi
päätellä jo ennen kokeilemista, mitkä arvot ovat mahdottomia.
Aikataulut, vuorolistat, resurssien jako ja sudoku ovat tällaisia
rajoiteongelmia.

## Muuttujat, arvoalueet ja rajoitteet

**Rajoiteongelma** (*constraint satisfaction problem*, CSP) koostuu
kolmesta osasta:

- **muuttujat** $X_1, \dots, X_n$
- **arvoalueet** $D_1, \dots, D_n$: kunkin muuttujan sallitut arvot
- **rajoitteet**: ehdot, jotka kertovat, mitkä arvoyhdistelmät
  kelpaavat.

Ratkaisu on sijoitus, joka antaa jokaiselle muuttujalle arvon ja
toteuttaa kaikki rajoitteet. Kirjasto käsittelee **binäärisiä**
rajoitteita, jotka koskevat kahta muuttujaa kerrallaan:

```{.python tiedosto="esimerkit/kirjasto/csp.py" osa="ongelma"}
```

Klassinen esimerkki on kartan väritys: naapurimaat pitää värittää
eri värein. Muuttujia ovat maat, arvoja värit, ja jokainen maaraja on
rajoite. Esimerkkinä on Itämeren alueen valtioiden joukko ja niiden
keskinäiset maarajat:

```{.python tiedosto="esimerkit/kirjasto/csp.py" osa="kartta"}
```

Ongelman rakenne näkyy **rajoiteverkosta**, jossa solmut ovat
muuttujia ja kaaret rajoitteita. Verkko tulostetaan Graphviz-kielellä
suoraan ongelman kuvauksesta ja haun ratkaisusta:

```{.python tiedosto="esimerkit/07-verkko.py" osa="verkko"}
```

```{.dot tiedosto="esimerkit/07-verkko.odotettu" otsikko="Karttavärityksen rajoiteverkko ja haun löytämä neljän värin ratkaisu, piirrettynä ohjelman tulosteesta. Liettua, Puola, Valko-Venäjä ja Venäjä ovat kaikki toistensa naapureita." leveys="52%"}
```

## Peruuttava haku

Rajoiteongelman voi ratkaista syvyyshaulla, joka sijoittaa yhden
muuttujan kerrallaan ja peruuttaa heti, kun sijoitus rikkoo
rajoitteen. Periaate on tuttu taidosta *Algoritmit*. Kaksi havaintoa
tekee hausta tilahakua tehokkaamman. Sijoitusten järjestyksellä ei
ole väliä, joten jokaisella tasolla riittää haarautua yhden muuttujan
arvojen yli: lehtiä on enintään $d^n$ eikä $n!\,d^n$. Ja osittaisen
sijoituksen voi hylätä tutkimatta sen jatkoja.

```{.python tiedosto="esimerkit/kirjasto/csp.py" osa="peruutus"}
```

Apufunktio `_sopii` tarkistaa uuden arvon jo sijoitettuja naapureita
vasten. Parametrit `valitse`, `paattely` ja `vahiten_rajoittava`
kytkevät päälle luvun loppuosan parannukset. Aluksi ne ovat pois
päältä.

```{.python tiedosto="esimerkit/07-kartta.py" osa="kolme"}
```

```{.tuloste tiedosto="esimerkit/07-kartta.odotettu" rivit="1-1"}
```

Kolme väriä ei riitä, ja haku joutuu toteamaan sen käymällä läpi
2 568 sijoitusta. Syyn näkee rajoiteverkosta: Liettua, Puola,
Valko-Venäjä ja Venäjä rajoittuvat kaikki toisiinsa (Venäjä
Kaliningradin alueen kautta), joten ne tarvitsevat neljä eri väriä.
Neljällä värillä ratkaisu löytyy peruuttamatta:

```{.python tiedosto="esimerkit/07-kartta.py" osa="nelja"}
```

```{.tuloste tiedosto="esimerkit/07-kartta.odotettu" rivit="2-2"}
```

Peruuttava haku on täydellinen: jos ratkaisu on, se löytyy, ja jos
ei ole, haku todistaa sen käymällä avaruuden läpi. Tässä se eroaa
ratkaisevasti paikallisesta hausta.

## Päättely: eteenpäin tarkistus ja kaarikonsistenssi

Pelkkä peruutus huomaa ristiriidan vasta, kun molemmat osapuolet on
sijoitettu. **Eteenpäin tarkistus** (*forward checking*) toimii
aiemmin: aina kun muuttuja saa arvon, sen sijoittamattomien naapurien
arvoalueista poistetaan ristiriitaiset arvot. Jos jonkin naapurin
alue tyhjenee, haara hylätään heti, vaikka kyseiseen muuttujaan ei
ole vielä koskettu.

Eteenpäin tarkistus katsoo vain sijoitetun muuttujan naapureita.
**Kaarikonsistenssi** (*arc consistency*) vie päättelyn pidemmälle.
Kaari $(A, B)$ on konsistentti, jos jokaiselle $A$:n arvolle löytyy
$B$:n alueesta jokin arvo, joka sopii sen kanssa. Algoritmi **AC-3**
käy kaaria läpi työjonosta, poistaa tuettomat arvot ja palauttaa
jonoon ne kaaret, joihin poisto voi vaikuttaa:

```{.python tiedosto="esimerkit/kirjasto/csp.py" osa="ac3"}
```

Jos arvoalueessa on enintään $d$ arvoa ja rajoitteita on $c$,
jokainen kaari voi palata jonoon enintään $d$ kertaa ja yksi
tarkistus maksaa $O(d^2)$, joten AC-3:n aika on $O(c\,d^3)$:
polynominen, toisin kuin itse haku. Kun kaarikonsistenssi palautetaan
jokaisen sijoituksen jälkeen, menetelmää kutsutaan nimellä **MAC**
(*maintaining arc consistency*). Haku kutsuu päättelyä jokaisen
sijoituksen jälkeen:

```{.python tiedosto="esimerkit/kirjasto/csp.py" osa="paattely"}
```

## Muuttujan ja arvon valinta

Haun koko riippuu myös siitä, mikä muuttuja sijoitetaan seuraavaksi.
Yleiskäyttöiset heuristiikat eivät tarvitse ongelmakohtaista tietoa:

- **Pienin arvoalue ensin** (*minimum remaining values*, MRV):
  valitaan muuttuja, jolla on vähiten arvoja jäljellä. Jos jokin
  muuttuja on umpikujassa, se huomataan heti; jos arvoja on yksi,
  sijoitus on pakotettu.
- **Astesääntö** (*degree heuristic*): tasatilanteessa valitaan
  muuttuja, jolla on eniten sijoittamattomia naapureita.
- **Vähiten rajoittava arvo** (*least constraining value*, LCV):
  arvoista kokeillaan ensin se, joka poistaa naapureilta vähiten
  vaihtoehtoja.

Muuttuja valitaan ”vaikein ensin” ja arvo ”helpoin ensin”. Epäsymmetria
on tarkoituksellinen: jokainen muuttuja on joka tapauksessa
sijoitettava, joten epäonnistuminen kannattaa kohdata aikaisin, mutta
arvoista riittää yksi toimiva.

```{.python tiedosto="esimerkit/kirjasto/csp.py" osa="valinta"}
```

Vaikutus mitataan mahdottomalla kolmen värin tehtävällä, jossa koko
hakuavaruus on käytävä läpi:

```{.python tiedosto="esimerkit/07-kartta.py" osa="vertailu"}
```

```{.tuloste tiedosto="esimerkit/07-kartta.odotettu" rivit="14-18"}
```

MRV:n ja astesäännön kanssa haku aloittaa tiheimmin kytketystä
maasta ja osuu neljän maan ryppääseen heti: 15 sijoitusta riittää
todistamaan, ettei ratkaisua ole.

## Sudoku

Sudokussa on 81 muuttujaa, arvoalueena numerot 1–9 ja 810
erisuuruusrajoitetta: jokainen ruutu eroaa rivinsä, sarakkeensa ja
3 × 3 -lohkonsa muista ruuduista.

```{.python tiedosto="esimerkit/kirjasto/csp.py" osa="sudoku"}
```

```{.python tiedosto="esimerkit/07-sudoku.py" osa="tehtava"}
```

Helpon tehtävän ratkaisee pelkkä päättely. AC-3 karsii arvoja,
kunnes jokaisessa ruudussa on yksi jäljellä, eikä hakua tarvita:

```{.python tiedosto="esimerkit/07-sudoku.py" osa="ac3"}
```

```{.tuloste tiedosto="esimerkit/07-sudoku.odotettu" rivit="1-1"}
```

Sama vertailu kuin kartalla, nyt ratkeavalla tehtävällä (osa
`vertailu` tiedostossa `07-sudoku.py`):

```{.tuloste tiedosto="esimerkit/07-sudoku.odotettu" rivit="2-6"}
```

![Sijoitusten määrä logaritmisella asteikolla, kun päättelyä ja
valintaheuristiikkaa lisätään. Vasemmalla mahdoton kolmen värin
tehtävä, oikealla sudoku.](kuvat/rajoitteet.png){width=95%}

Pelkkä peruutus tekee 96 733 sijoitusta. Eteenpäin tarkistus pudottaa
määrän 879:ään ja MRV 81:een, eli jokainen ruutu saa oikean arvon
ensimmäisellä yrityksellä. Viimeinen sarake näyttää hinnan: MAC ei
enää vähennä sijoituksia, mutta tekee kolmetoista kertaa enemmän
rajoitetarkistuksia kuin eteenpäin tarkistus. Vahvempi päättely
kannattaa vain, jos se karsii hakua enemmän kuin maksaa.

Kun samasta ratkaisusta poistetaan seitsemän vihjettä, pelkkä AC-3
ei enää riitä ja haku joutuu arvaamaan:

```{.python tiedosto="esimerkit/07-sudoku.py" osa="vaikea"}
```

```{.tuloste tiedosto="esimerkit/07-sudoku.odotettu" rivit="16-19"}
```

Nyt MAC vähentää peruutukset 46:sta seitsemään, ja arvojen järjestys
auttaa vielä hieman. Pelkkä peruutus ilman päättelyä tarvitsi tähän
tehtävään kehitysvaiheen kokeessa kymmeniä miljoonia sijoituksia,
joten se on jätetty esimerkistä pois.

## Rakenne ratkaisee

Rajoiteverkon muoto kertoo ongelman vaikeudesta. Jos verkko hajoaa
erillisiin osiin, osat ratkaistaan erikseen ja työ on osien summa
eikä tulo. Jos verkko on puu, kaarikonsistenssi lehdistä juureen
riittää: ratkaisu löytyy peruuttamatta ajassa $O(n\,d^2)$. Lähes
puumaisen verkon voi muuttaa puuksi kiinnittämällä muutaman
muuttujan arvon ja ratkaisemalla loput jokaiselle kiinnitykselle.

Yleinen rajoiteongelma on NP-täydellinen, joten pahimmassa
tapauksessa mikään näistä keinoista ei poista eksponentiaalista
kasvua; vaativuusluokat käsitellään taidossa *Edistyneet algoritmit ja
tietorakenteet*. Käytännön tehtävissä rakennetta on kuitenkin paljon,
ja teolliset rajoiteratkaisijat nojaavat samoihin ideoihin: päättely
jokaisen päätöksen jälkeen, vaikein muuttuja ensin ja kullekin
rajoitetyypille oma tehokas karsinta-algoritminsa.

## Käytännössä

- **Mallinna ensin, ratkaise sitten.** Muuttujien valinta ratkaisee:
  kuningatarongelmassa ”sarakkeen kuningattaren rivi” antaa
  arvoalueeksi kahdeksan arvoa, ”ruudussa on kuningatar” 64
  totuusarvoa ja paljon enemmän rajoitteita.
- **Ota MRV ja eteenpäin tarkistus aina käyttöön.** Ne ovat halpoja
  ja auttavat lähes joka ongelmassa.
- **Mittaa päättelyn hinta.** Laske sijoitusten lisäksi tarkistukset
  tai aika. MAC voittaa vaikeissa tehtävissä ja häviää helpoissa.
- **Käytä valmista ratkaisijaa tuotannossa.** Rajoiteratkaisijat ja
  SAT-ratkaisijat sisältävät vuosikymmenten optimoinnit. Oma
  toteutus on väline ymmärtämiseen ja pieniin tehtäviin.
- **Erota kovat ja pehmeät rajoitteet.** Jos kaikkia toiveita ei voi
  täyttää, ongelma on optimointia: kovat ehdot rajoitteiksi ja
  pehmeät kustannusfunktioon.

## Itsearviointi

- Osaat mallintaa ongelman muuttujina, arvoalueina ja rajoitteina ja
  piirtää sen rajoiteverkon.
- Osaat selittää, mitä eteenpäin tarkistus ja AC-3 poistavat ja
  miksi ne eivät korvaa hakua.
- Osaat perustella MRV:n, astesäännön ja vähiten rajoittavan arvon
  ja mitata niiden vaikutuksen.
- Osaat arvioida rajoiteverkon rakenteesta, kuinka vaikea ongelma on.
