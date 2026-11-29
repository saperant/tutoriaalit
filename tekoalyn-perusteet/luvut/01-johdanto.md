# Johdanto {.runko-johdanto}

Reittiohjelma löytää tien kaupungin läpi, shakkiohjelma voittaa
ihmisen, lukujärjestysohjelma sovittaa kurssit saleihin ja
vianhakuohjelma päättelee oireista todennäköisimmän syyn. Mikään näistä
ei opi dataa katsomalla: ongelma on kirjoitettu ohjelmalle tiloina,
sääntöinä tai todennäköisyyksinä, ja ratkaisu löytyy hakemalla ja
päättelemällä. Tämä tutoriaali opettaa nämä klassiset tekoälymenetelmät
ja niiden teorian: mitä kukin menetelmä takaa, mitä se maksaa ja
milloin se lakkaa toimimasta.

Tekoäly (samaa tarkoittaa keinoäly) on yleisnimi menetelmille, joilla
ohjelma tekee älykkyyttä vaativina pidettyjä tehtäviä: suunnittelee,
päättelee, tekee päätöksiä ja oppii. Ala jakautuu karkeasti kahteen
perinteeseen. *Symbolinen* eli klassinen tekoäly esittää ongelman
eksplisiittisesti ja ratkaisee sen haulla ja päättelyllä; se on tämän
taidon aihe. *Tilastollinen* tekoäly eli koneoppiminen sovittaa mallin
esimerkkiaineistoon: taito *Koneoppiminen* käsittelee oppimisen
perusmenetelmät ja teorian, ja taito *Neuroverkot ja syväoppiminen*
monikerroksiset verkot ja niiden koulutuksen. Suuret kielimallit ovat
syväoppimisen sovellus, tekstin jatkoa ennustamaan opetettuja
neuroverkkoja, ja ne kuuluvat jälkimmäiseen taitoon. Perinteet eivät
sulje toisiaan pois: vahvimmat peliohjelmat yhdistävät puuhaun ja
opitun arvion, ja siihen palataan luvussa *Menetelmän valinta ja
takuut*.

## Agentti ja ympäristö

Tekoälyn yhteinen kehys on **agentti**, joka havainnoi **ympäristöään**
ja valitsee toimintoja tavoitteensa mukaan. Agentti voi olla robotti,
peliohjelma tai palvelinsalin vianhakuskripti; olennaista on silmukka,
jossa havainto johtaa toimintoon ja toiminto muuttaa ympäristöä.

```{.dot otsikko="Agentin ja ympäristön silmukka (periaatekuva). Tutoriaalin luvut eroavat siinä, mitä agentti tietää ympäristöstä ja miten se valitsee toiminnon."}
digraph {
  rankdir=LR; nodesep=0.5; ranksep=0.9;
  node [shape=box];
  agentti [label="agentti\n(malli, tavoite, päätössääntö)"];
  ymparisto [label="ympäristö\n(tila)"];
  agentti -> ymparisto [label="toiminto"];
  ymparisto -> agentti [label="havainto, palkkio"];
}
```

*Rationaalinen* agentti valitsee toiminnon, jonka odotettu tulos on
tavoitteen kannalta paras sen tiedon valossa, joka agentilla on.
Rationaalisuus ei tarkoita kaikkitietävyyttä: epävarmassa ympäristössä
paraskin päätös voi johtaa huonoon lopputulokseen. Menetelmän valinnan
ratkaisevat ympäristön ominaisuudet:

| Ominaisuus | Kysymys | Luvut |
|------------|---------|-------|
| havaittavuus | Näkeekö agentti koko tilan? | 2–7 kyllä, 9 ei |
| determinismi | Määrääkö toiminto seuraavan tilan? | 2–8 kyllä, 9–11 ei |
| agenttien määrä | Onko vastustajaa? | 5–6 |
| mallin tuntemus | Tunnetaanko toimintojen seuraukset? | 2–10 kyllä, 11 ei |
| tavoitteen muoto | Polku, lopputila vai kertyvä palkkio? | 2–3, 4 ja 7, 10–11 |

Yksinkertaisin tapaus on täysin havaittava, deterministinen yhden
agentin ongelma, jossa etsitään polku alkutilasta maaliin. Jokainen
myöhempi luku purkaa yhden näistä oletuksista.

## Esitiedot ja rajaus

Esitiedoiksi tarvitaan taidot *Algoritmit* ja *Todennäköisyys ja
tilastot*. Edellisestä oletetaan tunnetuiksi leveys- ja syvyyshaku,
Dijkstran algoritmi, keko, peruuttava haku ja vaativuusmerkintä
$O(\cdot)$; jälkimmäisestä ehdollinen todennäköisyys, Bayesin kaava,
riippumattomuus, odotusarvo ja otanta. Propositiologiikan merkinnät ja
DPLL-algoritmi ovat taidosta *Diskreetti matematiikka*, joka on
edellisten esitieto. Ohjelmointikieli on Python.

Rajauksen ulkopuolelle jäävät

- datasta oppiminen: regressio, luokittelu, yleistäminen ja mallin
  arviointi (taito *Koneoppiminen*)
- neuroverkot, syvä vahvistusoppiminen ja kielimallit (taito
  *Neuroverkot ja syväoppiminen*)
- pelien reitinhaku ruutukartassa ja tilakoneet käytännön toteutuksena
  (taito *Peliohjelmointi*)
- NP-täydellisyys, palautukset sekä haarautuminen ja rajaus (taito
  *Edistyneet algoritmit ja tietorakenteet*)
- predikaattilogiikan todistusmenetelmät, luonnollisen kielen käsittely
  ja robotiikan liikesuunnittelu; niihin ohjaavat luvun *Lopuksi*
  lähteet.

| Luku | Kysymys | Esimerkki |
|------|---------|-----------|
| Ongelma tila-avaruutena | Miten ongelma kirjoitetaan haulle? | kahdeksan palan peli |
| Informoitu haku | Miten haku suunnataan? | varastorobotin reitti |
| Paikallinen haku | Entä kun polulla ei ole väliä? | kahdeksan kuningatarta |
| Pelit | Miten toimitaan vastustajaa vastaan? | ristinolla, neljän suora |
| Monte Carlo -puuhaku | Entä kun arviointifunktiota ei ole? | neljän suora |
| Rajoitteet | Miten ehdot karsivat hakua? | kartan väritys, sudoku |
| Logiikka | Mitä tiedosta seuraa? | vianhaku, miinaharava |
| Epävarmuus | Mikä selittää havainnot? | hidas palvelin, laakerin kunto |
| Päätösprosessit | Mikä toimintatapa on paras? | liukas varasto |
| Vahvistusoppiminen | Entä kun mallia ei tunneta? | sama varasto |
| Menetelmän valinta | Mitä kukin menetelmä takaa? | sama ongelma kolmesti |

## Työkalut ja esimerkit

Esimerkit ovat Python-ohjelmia hakemistossa `esimerkit/`, ja ne
käyttävät vain standardikirjastoa. Algoritmit ovat kirjastossa
`esimerkit/kirjasto/`, yksi moduuli aihetta kohden: `haku`, `pelit`,
`csp`, `logiikka`, `bayes` ja `mdp`. Lukujen ohjelmat ovat lyhyitä
kokeita, jotka kutsuvat kirjastoa ja tulostavat mittaustuloksen.
Kirjasto on kirjoitettu luettavaksi, ei nopeaksi: jokainen algoritmi
mahtuu sivulle, ja tehokkuus mitataan laajennettuina solmuina,
sijoituksina tai näytteinä, ei sekunteina.

Kirjasto ja esimerkit tarkistetaan ruffilla ja mypyllä tiukassa
tilassa. Tyyppimuuttujat kirjoitetaan Python 3.12:n syntaksilla
(`class Ongelma[T]`). Satunnaisuutta käyttävät ohjelmat luovat oman
generaattorin kiinteällä siemenellä (`random.Random(4)`), joten
jokainen tuloste on toistettava ja sitä voidaan verrata talletettuun
tulosteeseen. Kirjaston pikatarkistus `esimerkit/kirjasto/main.py`
ajaa jokaisesta moduulista yhden pienen tehtävän. Hakumoduulin osuus
näyttää käytön: ongelma luodaan, ja hakufunktio saa sen ja
heuristiikan.

```{.python tiedosto="esimerkit/kirjasto/main.py" osa="haku"}
```

```{.tuloste tiedosto="esimerkit/kirjasto.odotettu"}
```

Kuvat piirretään Matplotlibilla skriptillä `kuvat/piirra.py`
(`make kuvat`) esimerkkien tulosteista ja samoilla siemenillä.
Kehityskontissa (`.devcontainer/tekoalyn-perusteet`) on Python, NumPy,
Matplotlib ja tarkistustyökalut. Esimerkki ajetaan komennolla
`python3 esimerkit/02-muotoilu.py`, ja kaikki tarkistetaan komennolla
`make testaa`.

## Merkinnät

Tila on $s$, toiminto $a$ ja seuraava tila $s'$. Polun hinta alusta
solmuun $n$ on $g(n)$, heuristinen arvio solmusta maaliin $h(n)$ ja
niiden summa $f(n)$. Haarautumiskerroin $b$ on toimintojen määrä
tilassa ja $d$ ratkaisun syvyys. Todennäköisyydet merkitään kuten
taidossa *Todennäköisyys ja tilastot*: $P(A \mid B)$ on ehdollinen
todennäköisyys. Tilan arvo on $V(s)$, toiminnon arvo $Q(s, a)$ ja
alennuskerroin $\gamma$. Englanninkielinen termi annetaan suluissa,
kun käsite esitellään. Koodin tulosteissa on desimaalipiste.
