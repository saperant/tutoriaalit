# Informoitu haku ja heuristiikat

Sokea haku laajenee alkutilasta tasaisesti joka suuntaan. Heuristiikka
on arvio siitä, kuinka kaukana maali on, ja sen avulla haku voi
suunnata työnsä. Tässä luvussa näytetään, millä ehdoilla suunnattu
haku löytää silti parhaan ratkaisun, todistetaan ehto ja opetellaan
suunnittelemaan heuristiikkoja järjestelmällisesti.

## Paras ensin -haku

**Heuristiikka** $h(n)$ arvioi halvimman polun hinnan solmusta $n$
maaliin. Paras ensin -haku pitää reunajoukkoa keossa ja laajentaa
aina solmun, jonka arviofunktio $f$ on pienin. Kolme tuttua hakua
ovat saman algoritmin erikoistapauksia:

- $f(n) = g(n)$: tasahintainen haku, joka ei käytä heuristiikkaa
- $f(n) = h(n)$: **ahne haku**, joka katsoo vain arviota maaliin
- $f(n) = g(n) + h(n)$: **A\*-haku**, joka arvioi koko polun hinnan
  alusta solmun kautta maaliin.

A\* on esitelty ruutukartan reitinhakuna taidossa *Peliohjelmointi*.
Tässä se on yleinen algoritmi mille tahansa hakuongelmalle:

```{.python tiedosto="esimerkit/kirjasto/haku.py" osa="paras-ensin"}
```

```{.python tiedosto="esimerkit/kirjasto/haku.py" osa="a-tahti"}
```

Toteutuksessa on kaksi yksityiskohtaa, joihin optimaalisuus nojaa.
Maalitesti tehdään vasta, kun solmu otetaan keosta, ei silloin kun se
tuotetaan: ensimmäisenä löydetty polku maaliin ei välttämättä ole
halvin. Ja jos jo laajennettuun tilaan löytyy halvempi polku, tila
avataan uudelleen.

Varastorobotin pitää päästä ruudusta A ruutuun B. Tiellä on
C:n muotoinen hylly, ja sen alapuolella viisi ruutua, joiden
ylittäminen maksaa viisi kertaa tavallisen askelen verran.
Heuristiikkana on Manhattan-etäisyys kohteeseen.

```{.python tiedosto="esimerkit/03-ruudukko.py" osa="vertailu"}
```

```{.tuloste tiedosto="esimerkit/03-ruudukko.odotettu" rivit="11-11"}
```

Ohjelma tulostaa jokaisesta hausta otsikkorivin ja kartan
merkkigrafiikkana. Kuva näyttää saman tiedon:

![Kolmen haun laajentamat ruudut samassa kartassa. Väri tummenee
laajennusjärjestyksessä, harmaat ruudut jäivät tutkimatta ja musta
viiva on löydetty reitti. Numero 5 on ruudun ylityksen
hinta.](kuvat/ruudukko.png){width=80%}

Tasahintainen haku laajentaa 147 ruutua ennen kuin kohde tulee
vastaan. Ahne haku selviää 39 ruudulla, mutta ryntää suoraan hyllyn
pussiin, kiertää sen alakautta ja ajaa kalliiden ruutujen yli:
reitin hinta on 40, kun paras on 22. A\* löytää parhaan reitin ja
laajentaa silti kolmanneksen vähemmän kuin tasahintainen haku.
Kalliit ruudut jäävät siltä kokonaan laajentamatta, koska niiden
$g$-arvo nousee liian suureksi.

## Hyväksyttävyys ja johdonmukaisuus

A\*:n takuu riippuu heuristiikan kahdesta ominaisuudesta. Merkitään
$h^*(n)$:llä halvimman polun todellista hintaa solmusta $n$ maaliin.

Heuristiikka on **hyväksyttävä** (*admissible*), jos se ei koskaan
yliarvioi:
$$h(n) \le h^*(n) \quad \text{kaikilla } n.$$

Heuristiikka on **johdonmukainen** (*consistent*), jos se toteuttaa
kolmioepäyhtälön jokaisella askeleella solmusta $n$ seuraajaan $n'$:
$$h(n) \le c(n, n') + h(n'), \qquad h(\text{maali}) = 0.$$

Johdonmukaisuus on vahvempi ehto. Olkoon $n, n_1, \dots, n_k$ halvin
polku maaliin. Soveltamalla ehtoa askel kerrallaan saadaan
$h(n) \le c(n, n_1) + h(n_1) \le \dots \le c(n, n_1) + \dots +
c(n_{k-1}, n_k) + 0 = h^*(n)$, eli johdonmukainen heuristiikka on
aina hyväksyttävä.

**Väite.** Jos $h$ on hyväksyttävä, A\* palauttaa halvimman
ratkaisun.

**Todistus.** Olkoon halvimman ratkaisun hinta $C^*$. Oletetaan
vastoin väitettä, että A\* ottaa keosta maalisolmun $m$, jonka hinta
on $g(m) > C^*$. Sillä hetkellä jokin halvimman polun solmu $n$ on
reunajoukossa: polun alku on laajennettu, ja polun ensimmäinen
laajentamaton solmu on tuotettu halvinta polkuaan pitkin. Tälle
solmulle
$$f(n) = g(n) + h(n) \le g(n) + h^*(n) = C^* < g(m) = f(m),$$
missä ensimmäinen epäyhtälö on hyväksyttävyys ja viimeinen yhtälö
seuraa siitä, että maalissa $h = 0$. Keko antaa aina pienimmän
$f$-arvon, joten $n$ olisi otettu ennen solmua $m$. Ristiriita. $\square$

Todistus näyttää samalla, miksi yliarviointi rikkoo takuun: jos
$h(n) > h^*(n)$, solmu $n$ voi näyttää kalliimmalta kuin huonompi
maalipolku ja jäädä laajentamatta.

Johdonmukaisuudesta seuraa lisäksi, että $f$ ei pienene polkua
pitkin: $f(n') = g(n) + c(n, n') + h(n') \ge g(n) + h(n) = f(n)$.
Silloin A\* laajentaa solmut kasvavan $f$-arvon järjestyksessä, ja
kun tila laajennetaan ensimmäisen kerran, halvin polku siihen on jo
löytynyt. Tiloja ei tarvitse avata uudelleen. A\* laajentaa
jokaisen solmun, jolle $f(n) < C^*$, eikä yhtään, jolle $f(n) > C^*$:
mitä lähempänä $h$ on todellista hintaa, sitä vähemmän solmuja jää
rajan alle.

Pienessä avaruudessa ehdot voi tarkistaa tyhjentävästi. Yksi
leveyshaku maalista, sama kuin edellisen luvun funktiossa
`koko_avaruus`, antaa todellisen etäisyyden jokaiseen tilaan
sanakirjaan `TODELLINEN`. Johdonmukaisuus tarkistetaan jokaiselta
siirtymältä:

```{.python tiedosto="esimerkit/03-heuristiikat.py" osa="ehdot"}
```

```{.tuloste tiedosto="esimerkit/03-heuristiikat.odotettu" rivit="6-9"}
```

Seuraavassa kohdassa esiteltävät heuristiikat $h_1$ ja $h_2$ eivät
yliarvioi yhdessäkään tilassa, joten tässä pelissä tarkistus on
todistus. Kahdella kerrottu Manhattan-etäisyys yliarvioi 87
prosentissa tiloista. Isossa avaruudessa sama tarkistus tehdään
otokselle: se ei todista hyväksyttävyyttä, mutta paljastaa virheen.

## Heuristiikan laatu

Kahdeksan palan pelille on kaksi klassista heuristiikkaa: $h_1$ on
väärässä ruudussa olevien palojen määrä ja $h_2$ palojen
Manhattan-etäisyyksien summa maalipaikoistaan.

```{.python tiedosto="esimerkit/kirjasto/haku.py" osa="heuristiikat"}
```

```{.python tiedosto="esimerkit/03-heuristiikat.py" osa="vertailu"}
```

```{.tuloste tiedosto="esimerkit/03-heuristiikat.odotettu" rivit="1-5"}
```

![Laajennettujen solmujen määrä ratkaisun pituuden mukaan.
Pystyakseli on logaritminen: jokainen heuristiikka hidastaa
eksponentiaalista kasvua, mutta ei poista
sitä.](kuvat/heuristiikat.png){width=62%}

Kaikki kolme löytävät yhtä lyhyen ratkaisun, mutta 24 siirron
tehtävässä $h_2$ laajentaa 907 solmua, kun ilman heuristiikkaa
tarvitaan 139 316. Ero selittyy **dominoinnilla**: koska
$h_2(n) \ge h_1(n)$ kaikissa tiloissa ja molemmat ovat hyväksyttäviä,
$h_2$ on aina lähempänä todellista hintaa, eikä A\* sillä laajenna
solmua, jota se ei laajentaisi myös $h_1$:llä (tasatilanteita lukuun
ottamatta).

## Heuristiikan suunnittelu

Hyväksyttävä heuristiikka ei synny arvaamalla. Järjestelmällinen tapa
on **relaksointi**: poistetaan ongelmasta rajoitteita, ratkaistaan
helpotettu ongelma tarkasti ja käytetään sen ratkaisun hintaa
arviona. Helpotetussa ongelmassa jokainen alkuperäinen ratkaisu on
edelleen sallittu, joten sen halvin ratkaisu ei voi olla
alkuperäistä kalliimpi. Arvio on siis automaattisesti hyväksyttävä.

Kahdeksan palan pelin sääntö on: palan saa siirtää ruudusta toiseen,
jos ruudut ovat vierekkäin ja kohde on tyhjä.

| Poistettu ehto | Helpotettu ongelma | Heuristiikka |
|----------------|--------------------|--------------|
| vierekkäisyys ja tyhjyys | palan saa nostaa mihin tahansa | $h_1$: väärät palat |
| tyhjyys | palat saavat liukua toistensa yli | $h_2$: Manhattan |
| ei mitään | alkuperäinen peli | $h^*$: tarkka, mutta yhtä kallis kuin itse ongelma |

Reitinhaussa linnuntie on sama ajatus: esteet poistetaan. Mitä
vähemmän helpotetaan, sitä tarkempi arvio ja sitä kalliimpi laskea.
Hyvä heuristiikka on kompromissi, jossa arvion laskeminen maksaa
selvästi vähemmän kuin sen säästämät laajennukset.

Kaksi yleistä tekniikkaa parantaa arviota. Jos käytössä on useita
hyväksyttäviä heuristiikkoja, niiden maksimi
$h(n) = \max(h_a(n), h_b(n))$ on hyväksyttävä ja dominoi kumpaakin.
**Kuviotietokanta** (*pattern database*) ratkaisee etukäteen
osaongelman, esimerkiksi palojen 1–4 siirtämisen paikoilleen muista
paloista välittämättä, ja tallettaa tarkat hinnat tauluun.
Kuviotietokannoilla on ratkaistu optimaalisesti viidentoista palan
pelin ja Rubikin kuution asemia, joihin Manhattan-etäisyys ei riitä.

## Nopeus optimaalisuuden hinnalla

Aina ei tarvita parasta ratkaisua. **Painotettu A\*** käyttää
arviofunktiota $f(n) = g(n) + w\,h(n)$, missä $w > 1$. Se luottaa
heuristiikkaan enemmän kuin kuljettuun matkaan ja muistuttaa ahnetta
hakua sitä enemmän, mitä suurempi paino on. Jos $h$ on hyväksyttävä,
löydetyn ratkaisun hinta on enintään $w \cdot C^*$:

```{.python tiedosto="esimerkit/03-heuristiikat.py" osa="painotettu"}
```

```{.tuloste tiedosto="esimerkit/03-heuristiikat.odotettu" rivit="10-14"}
```

Painolla 2 haku laajentaa 96 solmua 907:n sijasta ja ratkaisu on kaksi
siirtoa optimia pidempi, selvästi takuurajan $2 \cdot 24 = 48$ alla.
Pelien reitinhaussa ja robotiikassa tämä vaihtokauppa on tavallinen.

## Muisti: IDA\*

A\* tallettaa jokaisen tuottamansa tilan, ja muisti loppuu ennen
aikaa. **IDA\*** (*iterative deepening A\**) on iteratiivinen syvennys,
jossa rajana on syvyyden sijasta $f$-arvo. Syvyyshaku katkaisee
haaran, kun $f$ ylittää rajan, ja seuraavalla kierroksella rajaksi
otetaan pienin ylitys.

```{.python tiedosto="esimerkit/kirjasto/haku.py" osa="ida"}
```

```{.python tiedosto="esimerkit/03-heuristiikat.py" osa="muisti"}
```

```{.tuloste tiedosto="esimerkit/03-heuristiikat.odotettu" rivit="15-17"}
```

IDA\* laajentaa lähes puolet enemmän solmuja, koska se toistaa ylemmät
tasot ja kulkee saman tilan läpi eri polkuja pitkin, mutta muistissa
on 25 tilaa, kun A\* tallettaa 1 404. Optimaalisuustodistus pätee
sellaisenaan: raja nousee pienimmän ylityksen kautta, joten
ensimmäinen löydetty maali on halvin.

## Käytännössä

- **Johda heuristiikka relaksoimalla.** Kirjoita ongelman säännöt
  auki ja poista niistä yksi kerrallaan. Näin hyväksyttävyys tulee
  rakenteesta eikä toiveesta.
- **Tarkista ehdot kokeella.** Vertaa heuristiikkaa leveyshaun
  antamaan todelliseen hintaan pienissä tapauksissa. Yksikin
  yliarvio riittää rikkomaan optimaalisuuden.
- **Varmista, että $h$ on nolla maalissa** ja että se käyttää samoja
  yksiköitä kuin askelten hinnat. Manhattan-etäisyys on hyväksyttävä
  vain, kun halvin askel maksaa vähintään yhden.
- **Ratkaise tasapelit toistettavasti.** Kun usealla solmulla on sama
  $f$, järjestys vaikuttaa laajennusten määrään. Keon alkioon
  kannattaa lisätä juokseva numero.
- **Valitse takuu tarpeen mukaan.** Kun riittävän hyvä reitti
  kelpaa, painotettu A\* säästää kertaluokan työtä ja antaa silti
  ylärajan virheelle.

## Itsearviointi

- Osaat toteuttaa paras ensin -haun ja selittää, miten tasahintainen
  haku, ahne haku ja A\* eroavat.
- Osaat määritellä hyväksyttävän ja johdonmukaisen heuristiikan ja
  todistaa, että A\* on hyväksyttävällä heuristiikalla optimaalinen.
- Osaat johtaa heuristiikan relaksoimalla ongelmaa ja verrata kahta
  heuristiikkaa dominoinnin avulla.
- Osaat valita A\*:n, painotetun A\*:n ja IDA\*:n välillä ajan,
  muistin ja ratkaisun laadun perusteella.
