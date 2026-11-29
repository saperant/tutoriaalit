# Transformer ja kielimalli

Transformer on arkkitehtuuri, joka julkaistiin vuonna 2017
konekäännökseen ja jolle lähes kaikki nykyiset suuret mallit
perustuvat. (Suomeksi näkee myös nimeä muuntaja-arkkitehtuuri. Tässä
käytetään vakiintunutta lainasanaa.) Siinä ei ole yhtään osaa, jota
edelliset luvut eivät olisi jo käsitelleet: itsehuomio, täysin kytketty
verkko, kerrosnormalisointi ja jäännöskytkentä. Tässä luvussa osat
kootaan lohkoksi ja lohkosta rakennetaan pieni kielimalli, joka
opetetaan omalla tekstillä.

## Lohko

Transformer on pino samanlaisia lohkoja. Yhdessä lohkossa on kaksi
vaihetta, ja kumpikin on luvun 6 jäännöslohko: normalisointi, laskenta
ja tuloksen lisääminen ohi kulkevaan signaaliin.

```{.dot otsikko="Transformer-lohko (periaatekuva). Vaakasuora viiva on jäännösvirta, johon kumpikin vaihe lisää oman osuutensa." leveys="92%"}
digraph {
  rankdir=LR; nodesep=0.4; ranksep=0.3;
  node [shape=box];
  x [label="x", shape=plaintext];
  n1 [label="normalisointi"];
  h [label="itsehuomio"];
  p1 [label="+", shape=circle, width=0.3, fixedsize=true];
  n2 [label="normalisointi"];
  m [label="täysin kytketty\nverkko"];
  p2 [label="+", shape=circle, width=0.3, fixedsize=true];
  y [label="x'", shape=plaintext];
  x -> n1 -> h -> p1 -> n2 -> m -> p2 -> y;
  x -> p1 [constraint=false];
  p1 -> p2 [constraint=false];
}
```

```{.python tiedosto="esimerkit/04-pienverkko/pienverkko.py" osa="lohko"}
```

Vaiheilla on eri tehtävät:

- **Itsehuomio siirtää tietoa paikkojen välillä.** Se on lohkon ainoa
  osa, jossa jonon kohdat näkevät toisensa.
- **Täysin kytketty verkko käsittelee jokaisen paikan erikseen.** Se
  laajentaa vektorin nelinkertaiseksi, soveltaa epälineaarisuuden ja
  supistaa takaisin. Suurin osa lohkon parametreista on tässä.
- **Jäännösvirta** kulkee lohkojen läpi muuttumattomana, ja jokainen
  vaihe lukee siitä ja kirjoittaa siihen. Sen ansiosta kymmeniä tai
  satoja lohkoja voi pinota (luku 6).

Alkuperäisessä Transformerissa oli kaksi pinoa. **Kooderi** luki
lähdekielisen lauseen kokonaan, ja **dekooderi** tuotti käännöksen sana
kerrallaan katsoen sekä kooderin tulosta että jo tuottamaansa tekstiä.
Pelkkä kooderi sopii tekstin luokitteluun ja hakuun, pelkkä dekooderi
tekstin tuottamiseen. Kielimallit ovat jälkimmäisiä.

## Kielimalli ennustaa seuraavan tokenin

**Kielimalli** on todennäköisyysmalli jonoille. Se antaa jokaiselle
mahdolliselle jatkolle todennäköisyyden, kun jonon alku tunnetaan:
$P(x_{t+1} \mid x_1, \dots, x_t)$. Jonon alkioita kutsutaan
**tokeneiksi**. Tässä luvussa token on yksi merkki.

Koko jonon todennäköisyys on ehdollisten todennäköisyyksien tulo
(taito *Todennäköisyys ja tilastot*), joten malli, joka osaa ennustaa
seuraavan tokenin, on täydellinen malli koko tekstille:

$$P(x_1, \dots, x_T) = \prod_{t=1}^{T} P(x_t \mid x_1, \dots,
  x_{t-1}) .$$

Opetus on luokittelua. Syöte on tekstin alku, oikea luokka on
seuraava token, luokkia on sanaston verran ja häviö on ristientropia.
Oikeita vastauksia ei tarvitse merkitä kenenkään: ne ovat itse
tekstissä.

## Kausaalimaski

Jotta ennustaminen olisi rehellistä, paikka $t$ ei saa nähdä itseään
myöhempiä paikkoja. Tämä toteutetaan **kausaalimaskilla**: huomion
pisteisiin lisätään suuri negatiivinen luku kaikissa kohdissa, joissa
avain on kyselyä myöhempi, jolloin softmax antaa niille painon nolla.
Maski on funktio `kausaalimaski` yllä olevassa listauksessa.

Maskin ansiosta yksi eteenpäin kulku tuottaa opetusesimerkin
jokaisesta paikasta. 32 merkin palasta saadaan 32 ennustetta: ensimmäinen
näkee yhden merkin, toinen kaksi ja niin edelleen.

## Aineisto ja malli

Opetusaineisto on tätä tutoriaalia varten kirjoitettu 2024 merkin
teksti luonnosta ja vuodenajoista (`esimerkit/11-kielimalli/teksti.txt`).
Se alkaa näin:

> aamulla aurinko nousee järven takaa. sumu lepää veden päällä ja
> metsä on hiljaa. lintu laulaa koivun oksalla. …

Merkistössä on 24 merkkiä, ja jokainen merkki korvataan numerollaan.
Malli on merkkien ja paikkojen upotus, lohkot, loppunormalisointi ja
lähtökerros, joka antaa jokaisessa paikassa logitin jokaiselle
merkistön merkille:

```{.python tiedosto="esimerkit/11-kielimalli/kielimalli.py" osa="malli"}
```

Ulottuvuus on 32, lohkoja yksi, **konteksti** eli pisin kerralla
nähty jono 32 merkkiä ja parametreja noin 15 000.

## Opetus

```{.python tiedosto="esimerkit/11-kielimalli/kielimalli.py" osa="opetus"}
```

Tekstin viimeinen kymmenesosa jätetään validointiin. Vertailukohdaksi
tehdään yksinkertaisin mahdollinen kielimalli, joka ennustaa seuraavan
merkin pelkästä edellisestä laskemalla merkkiparien esiintymiskerrat
(**bigrammimalli**):

```{.tuloste tiedosto="esimerkit/11-kielimalli.odotettu" rivit="1-6"}
```

![Vasemmalla kielimallin häviö opetuksen aikana. Pystyviiva on 300 askeleen kohdalla ja katkoviiva bigrammimallin validointihäviö. Oikealla lohkon huomiopainot yhdelle lauseelle 300 askeleen jälkeen: kausaalimaskin takia vain alakolmio on käytössä.](kuvat/kielimalli.png){width=75%}

Häviön voi lukea suoraan:

- **Ennen opetusta** häviö on $\ln 24 \approx 3{,}18$. Malli pitää
  kaikkia merkkejä yhtä todennäköisinä.
- **Bigrammimallin** häviö 2,18 vastaa valintaa noin $e^{2{,}18} \approx
  9$ yhtä todennäköisen merkin välillä. Edellinen merkki kertoo jo
  paljon.
- **Transformerin** validointihäviö 300 askeleen jälkeen on 1,5 eli
  noin $e^{1{,}5} \approx 4{,}5$ vaihtoehtoa. Malli käyttää useampaa
  edeltävää merkkiä.

Luku $e^{L}$ on nimeltään **perpleksiteetti**. Se on kielimallien
tavallisin mittari: kuinka monen yhtä todennäköisen vaihtoehdon
välillä malli keskimäärin epäröi.

Malli on oppinut tekstistä sanoja. Tekstin "aurinko nou" jälkeen se
pitää todennäköisimpänä merkkiä "s" (nousee). Huomiopainoista näkee,
että jokainen merkki katsoo lähinnä muutamaa edeltävää merkkiä.

Kuvan vasen puoli näyttää myös luvun 7 ilmiön: 300 askeleen jälkeen
validointihäviö nousee ja ylittää lopulta bigrammimallin. Mitä malli
tällöin oppii, nähdään seuraavassa luvussa.

## Miksi tämä rakenne skaalautuu

Sama lohko, jota tässä on yksi, toimii myös satana kerroksena ja
tuhansien ulottuvuuksien levyisenä. Syitä on kolme:

- **Rinnakkaisuus.** Kaikki paikat ja kaikki erän jonot lasketaan
  matriisituloina. Laskenta sopii grafiikkasuorittimille (taito
  *GPU-laskenta*), ja opetusdataa voi käyttää valtavia määriä.
- **Syvyys ei riko gradienttia.** Jäännösvirta ja normalisointi
  pitävät signaalin kunnossa lohkojen määrästä riippumatta.
- **Rakenne ei oleta tehtävää.** Lohkossa ei ole mitään kielelle
  ominaista. Sama arkkitehtuuri käsittelee kuvan paloja, äänen
  kehyksiä ja proteiinien aminohappoja, kunhan syöte esitetään
  tokenijonona.

Hintana transformerin on opittava kaikki rakenne datasta, kun
konvoluutioverkko tietää valmiiksi, että naapuripikselit kuuluvat
yhteen. Siksi se tarvitsee dataa paljon.

## Käytännössä

- **Tarkista häviön alkuarvo.** Sen pitää olla lähellä sanaston koon
  logaritmia. Jos ei ole, alustuksessa tai häviön laskennassa on vika.
- **Vertaa aina yksinkertaiseen malliin.** Bigrammilaskuri kertoo,
  onko verkko oppinut mitään, mitä laskemalla ei saisi.
- **Testaa kausaalimaski:** muuta jonon loppua ja varmista, ettei
  alkupään ennuste muutu. Vuotava maski antaa loistavan opetushäviön ja
  käyttökelvottoman mallin.

## Itsearviointi

- Osaat piirtää transformer-lohkon ja kertoa jokaisen osan tehtävän.
- Osaat määritellä kielimallin ja selittää, miksi seuraavan tokenin
  ennustaminen riittää koko tekstin todennäköisyyden mallintamiseen.
- Osaat perustella kausaalimaskin tarpeen.
- Osaat tulkita kielimallin häviön perpleksiteettinä ja verrata sitä
  tasaiseen arvaukseen ja bigrammimalliin.
- Osaat nimetä kolme syytä, miksi transformer skaalautuu suuriin
  malleihin.
