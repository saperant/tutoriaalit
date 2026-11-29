# Logiikka ja päättely

Hakualgoritmit käsittelevät tiloja, mutta agentin tieto maailmasta on
usein väitteitä: ”jos kaapeli on irti, linkkiä ei ole”, ”tämän numeron
vieressä on tasan yksi miina”. Looginen agentti tallettaa väitteet
tietämyskantaan ja johtaa niistä uusia. Tässä luvussa määritellään,
mitä johtaminen tarkoittaa, toteutetaan kaksi päättelymenetelmää ja
katsotaan, miten logiikalla kuvataan toimintojen vaikutuksia.

## Tietämyskanta ja looginen seuraus

**Tietämyskanta** (*knowledge base*) on joukko lauseita, joiden
tiedetään olevan tosia. Propositiologiikan merkinnät ja konjunktiivinen
normaalimuoto ovat taidosta *Diskreetti matematiikka*; tässä riittää,
että kanta on joukko **lausekkeita**, literaalien disjunktioita.

Keskeinen käsite on **looginen seuraus** (*entailment*): lause
$\alpha$ seuraa kannasta, merkitään $KB \models \alpha$, jos $\alpha$
on tosi jokaisessa mallissa, jossa kanta on tosi. Malli on
totuusarvojen sijoitus atomilauseille. Määritelmä ei puhu
todennäköisyydestä eikä uskottavuudesta: seuraus pätee kaikissa
mahdollisissa maailmoissa, jotka sopivat tietoon, tai se ei päde.

Seurauksen voi tarkistaa **vastaoletuksella**: $KB \models \alpha$
täsmälleen silloin, kun $KB \land \lnot\alpha$ on ristiriitainen eli
sillä ei ole mallia. Toteutuvuuden ratkaisee DPLL-algoritmi, jonka
toiminta on esitelty taidossa *Diskreetti matematiikka*; kirjastossa
on siitä tiivis versio (osa `dpll` tiedostossa `logiikka.py`).
Päättely on yksi rivi sen päällä:

```{.python tiedosto="esimerkit/kirjasto/logiikka.py" osa="seuraa"}
```

Miinaharavassa kolmen avaamattoman ruudun $a$, $b$ ja $c$ alla
näkyvät numerot 1, 2 ja 1. Vasen numero koskee ruutuja $a$ ja $b$,
keskimmäinen kaikkia kolmea ja oikea ruutuja $b$ ja $c$. Väite
”täsmälleen $k$ näistä on miinoja” kirjoitetaan lausekkeiksi:

```{.python tiedosto="esimerkit/kirjasto/logiikka.py" osa="tasan"}
```

```{.python tiedosto="esimerkit/08-paattely.py" osa="miinat"}
```

```{.tuloste tiedosto="esimerkit/08-paattely.odotettu" rivit="9-12"}
```

Päättely on varma: ruudun $b$ voi avata, ja $a$ ja $c$ voi merkitä.
Jokaisesta ruudusta kysytään kaksi asiaa, seuraako miina ja seuraako
turvallisuus. Kolmas mahdollisuus on, ettei kumpikaan seuraa: tieto
ei riitä.

```{.python tiedosto="esimerkit/08-paattely.py" osa="avoin"}
```

```{.tuloste tiedosto="esimerkit/08-paattely.odotettu" rivit="13-14"}
```

Toinen rivi on varoitus. Ristiriitaisesta kannasta seuraa mikä
tahansa, koska sillä ei ole yhtään mallia ja ehto ”tosi kaikissa
malleissa” toteutuu tyhjästi. Yksi virheellinen tosiasia voi siis
tehdä koko kannasta arvottoman, ja kannan ristiriidattomuus kannattaa
tarkistaa ennen kyselyitä.

Päättelymenetelmältä vaaditaan kahta ominaisuutta. Se on **eheä**
(*sound*), jos se johtaa vain lauseita, jotka todella seuraavat
kannasta, ja **täydellinen** (*complete*), jos se johtaa jokaisen
seuraavan lauseen. Vastaoletus DPLL:llä on molempia. Hinta on
pahimmillaan eksponentiaalinen aika: propositiologiikan seurausongelma on
yhtä vaikea kuin toteutuvuusongelma.

## Hornin lausekkeet ja eteenpäin ketjutus

Usein tietämys on sääntöjä muotoa ”jos $p_1$ ja $p_2$ ja … niin
$q$”. Tällainen **Hornin lauseke** on lauseke, jossa on enintään yksi
positiivinen literaali: $\lnot p_1 \lor \lnot p_2 \lor q$. Rajoitus
kannattaa, koska Hornin lausekkeilla päättely on helppoa. **Eteenpäin
ketjutus** (*forward chaining*) lähtee tunnetuista tosiasioista ja
laukaisee jokaisen säännön, jonka ehdot ovat täyttyneet, kunnes uutta
ei synny:

```{.python tiedosto="esimerkit/kirjasto/logiikka.py" osa="horn"}
```

Jokaiselle säännölle pidetään laskuria täyttymättömistä ehdoista.
Kun atomi johdetaan, sitä käyttävien sääntöjen laskurit pienenevät,
ja nollaan päässyt sääntö laukeaa. Jokainen ehto käsitellään kerran,
joten aika on lineaarinen kannan kokoon nähden. Kotiverkon vianhaku
sääntöinä:

```{.python tiedosto="esimerkit/08-paattely.py" osa="vianhaku"}
```

```{.tuloste tiedosto="esimerkit/08-paattely.odotettu" rivit="1-8"}
```

Tuloste on samalla **selitys**: jokaiselle johtopäätökselle näkyy
sääntö, jolla se saatiin. Ketju pysähtyy nimipalveluun, koska
havaintoa `dns_vastaa` ei ole, ja vika paikantuu siihen. Kyky
perustella johtopäätös askel askeleelta on symbolisen päättelyn
vahvuus, jota tilastollisilla malleilla on vaikea saavuttaa.

Eteenpäin ketjutus on Hornin lausekkeille eheä ja täydellinen. Se on
**dataohjattu**: se johtaa kaiken, kysyttiinpä sitä tai ei.
**Taaksepäin ketjutus** (*backward chaining*) on tavoiteohjattu:
se lähtee kysymyksestä ja etsii sääntöjä, joiden seuraus kysymys on.
Sääntöpohjaiset asiantuntijajärjestelmät ja tietokantojen
Datalog-kyselyt ovat näiden sovelluksia.

Päättelyssä on oletus, joka kannattaa sanoa ääneen. Se, ettei
`verkko_toimii` seuraa kannasta, ei tarkoita, että verkko olisi
rikki: logiikka ei johda negaatiota tiedon puutteesta. Moni käytännön
järjestelmä tekee silti **suljetun maailman oletuksen**: mitä ei
voida johtaa, pidetään epätotena. Oletus on kätevä ja vaarallinen,
kun kanta on vajaa.

## Predikaattilogiikka ja yhdistäminen

Propositiologiikassa jokainen väite on jakamaton atomi. Sääntö ”numeron
vieressä on yhtä monta miinaa kuin numero kertoo” pitää kirjoittaa
erikseen jokaiselle ruudulle. **Predikaattilogiikka** (*first-order
logic*) puhuu olioista ja niiden suhteista: vakiot nimeävät olioita,
predikaatit kuvaavat ominaisuuksia ja suhteita, ja kvanttorit
$\forall$ ja $\exists$ sitovat muuttujia. Yksi lause
$$\forall x\, \forall y\; \mathit{vanhempi}(x, y) \rightarrow
\mathit{esivanhempi}(x, y)$$
kattaa kaikki ihmisparit.

Kun säännöissä on muuttujia, sääntö ja tosiasia pitää sovittaa
yhteen. **Yhdistäminen** (*unification*) etsii sijoituksen, joka
tekee kahdesta termistä samat, tai toteaa, ettei sellaista ole.

```{.python tiedosto="esimerkit/kirjasto/logiikka.py" osa="yhdista"}
```

Muuttujat alkavat kysymysmerkillä, vakiot ovat merkkijonoja ja
rakenteet monikoita. Algoritmi vertaa termejä osa kerrallaan ja
kerää sidontoja:

```{.python tiedosto="esimerkit/08-yhdistys.py" osa="kokeet"}
```

```{.tuloste tiedosto="esimerkit/08-yhdistys.odotettu"}
```

Tulos on **yleisin yhdistäjä**: se sitoo vain sen, mikä on pakko.
Toisessa parissa sama muuttuja $y$ esiintyy molemmissa termeissä, ja
ketju $x = y$, $y = \mathit{anna}$ ratkeaa oikein. Viimeinen pari
epäonnistuu **esiintymistarkistuksessa**: $x$ ei voi olla termi, joka
sisältää $x$:n itsensä, sillä se olisi ääretön.

Yhdistäminen on predikaattilogiikan päättelyn perusoperaatio.
Prolog-kieli on taaksepäin ketjutusta yhdistämisellä, ja sama
algoritmi päättelee tyypit ohjelmointikielissä, joissa tyyppejä ei
tarvitse kirjoittaa näkyviin. Ilmaisuvoimalla on hinta:
predikaattilogiikan seuraus on vain puoliratkeava. Jos lause seuraa
kannasta, todistus löytyy lopulta, mutta jos ei seuraa, haku voi
jatkua loputtomiin. Todistusmenetelmät jäävät tämän tutoriaalin
ulkopuolelle.

## Suunnittelu

**Suunnittelu** (*planning*) yhdistää logiikan ja haun. Tila kuvataan
joukkona tosiasioita, ja toiminto kertoo, mitä sen suorittaminen
vaatii ja mitä se muuttaa. **STRIPS-esityksessä** toiminnolla on
esiehdot, lisäyslista ja poistolista:

```{.python tiedosto="esimerkit/kirjasto/logiikka.py" osa="suunnittelu"}
```

Esitys ratkaisee **kehysongelman** sopimuksella: kaikki, mitä
toiminto ei mainitse, pysyy ennallaan. Luokka toteuttaa luvun
*Ongelma tila-avaruutena* hakurajapinnan, joten suunnittelija on mikä
tahansa hakualgoritmi. Varastorobotin pitää vaihtaa kahden laatikon
paikat kolmen huoneen käytävällä. Robotti kantaa yhtä laatikkoa
kerrallaan:

```{.python tiedosto="esimerkit/08-suunnittelu.py" osa="toiminnot"}
```

```{.python tiedosto="esimerkit/08-suunnittelu.py" osa="haku"}
```

```{.tuloste tiedosto="esimerkit/08-suunnittelu.odotettu"}
```

Kumpikin haku löytää yhdeksän toiminnon suunnitelman. Heuristiikka
”toteutumattomien tavoitteiden määrä” säästää tässä vain kolme
laajennusta, koska se on heikko: se ei näe, kuinka monta siirtoa
yksi tavoite vaatii. Eroa syntyy vasta isommissa tehtävissä.

Suunnittelun vahvuus on yleisyys: toimintokaaviot kirjoitetaan
kerran, ja sama suunnittelija ratkaisee minkä tahansa alku- ja
tavoitetilan. Hyvät heuristiikat johdetaan toimintojen kuvauksesta
automaattisesti samalla periaatteella kuin luvussa *Informoitu haku ja
heuristiikat*: relaksoimalla. Yleisin relaksaatio jättää poistolistat
huomiotta, jolloin mikään saavutettu tosiasia ei enää katoa ja
helpotettu ongelma ratkeaa nopeasti.

## Käytännössä

- **Valitse suppein logiikka, joka riittää.** Hornin lausekkeet
  ratkeavat lineaarisessa ajassa, yleinen propositiologiikka vaatii
  SAT-ratkaisijan ja predikaattilogiikka voi jäädä hakemaan
  loputtomiin.
- **Kysy molempiin suuntiin.** Tarkista erikseen, seuraako väite ja
  seuraako sen negaatio. ”Ei seuraa” ei ole sama kuin ”epätosi”.
- **Vahdi ristiriitoja.** Tarkista kannan toteutuvuus aina, kun
  siihen lisätään tietoa; ristiriitainen kanta vastaa kaikkeen
  myöntävästi.
- **Tallenna perustelut.** Johtopäätöksen arvo kasvaa, kun sen
  mukana kulkee sääntöketju, jonka ihminen voi tarkistaa.
- **Käytä valmiita ratkaisijoita.** SAT- ja SMT-ratkaisijat sekä
  suunnittelijat ovat kypsiä työkaluja. Oma työ on mallinnus:
  ongelman kääntäminen lauseiksi tai toimintokaavioiksi.

## Itsearviointi

- Osaat määritellä loogisen seurauksen ja tarkistaa sen
  vastaoletuksella.
- Osaat kirjoittaa tietämyksen Hornin lausekkeiksi ja ajaa eteenpäin
  ketjutuksen käsin ja ohjelmalla.
- Osaat yhdistää kaksi termiä ja selittää esiintymistarkistuksen.
- Osaat kuvata toiminnon esiehdoilla sekä lisäys- ja poistolistalla
  ja ratkaista suunnitteluongelman hakuna.
