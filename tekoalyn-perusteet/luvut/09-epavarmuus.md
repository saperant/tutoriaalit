# Päättely epävarmuudessa

Logiikan johtopäätös on varma tai sitä ei ole. Todellinen tieto on
harvoin sellaista: hälytys voi olla väärä, anturi kohisee ja sama oire
sopii moneen vikaan. Epävarma agentti ylläpitää todennäköisyysjakaumaa
siitä, missä tilassa maailma on, ja päivittää sitä havaintojen
mukaan. Tässä luvussa jakauma esitetään Bayes-verkkona, siitä
lasketaan vastauksia tarkasti ja otannalla, ja lopuksi seurataan
ajassa muuttuvaa piilotilaa.

## Miksi verkko

Ehdollinen todennäköisyys, Bayesin kaava ja riippumattomuus ovat
taidosta *Todennäköisyys ja tilastot*. Periaatteessa ne riittävät:
jos tunnetaan kaikkien muuttujien **yhteisjakauma**, mikä tahansa
kysymys ratkeaa summaamalla. Käytännössä yhteisjakaumaa ei voi
kirjoittaa. Kolmellakymmenellä totuusarvoisella muuttujalla taulussa
on $2^{30}$ eli yli miljardi riviä, eikä kukaan osaa arvioida niiden
todennäköisyyksiä.

**Bayes-verkko** käyttää hyväksi sitä, että useimmat muuttujat
vaikuttavat suoraan vain muutamaan muuhun. Verkko on suunnattu
syklitön graafi, jossa solmut ovat satunnaismuuttujia ja kaari
osoittaa suoran vaikutuksen. Jokaisella solmulla on taulu, joka antaa
sen jakauman vanhempien arvojen ehdolla. Yhteisjakauma on taulujen
tulo:
$$P(x_1, \dots, x_n) = \prod_{i=1}^{n} P(x_i \mid
\text{vanhemmat}(x_i)).$$

Esimerkkinä on hidas palvelin. Hitaudella on kaksi mahdollista syytä,
kuormapiikki ja levyvika. Hitaus laukaisee valvonnan hälytyksen, ja
levyvika jättää usein virherivejä lokiin.

```{.dot otsikko="Palvelinvian Bayes-verkko. Kaaret kulkevat syistä seurauksiin, ja jokaisen solmun taulu riippuu vain sen vanhemmista."}
digraph {
  nodesep=0.4; ranksep=0.3;
  node [shape=ellipse];
  kuorma [label="kuormapiikki\nP = 0,10"];
  levy [label="levyvika\nP = 0,02"];
  hidas [label="hidas"];
  halytys [label="hälytys"];
  loki [label="lokivirhe"];
  kuorma -> hidas; levy -> hidas;
  hidas -> halytys; levy -> loki;
}
```

```{.python tiedosto="esimerkit/kirjasto/bayes.py" osa="palvelin"}
```

```{.python tiedosto="esimerkit/kirjasto/bayes.py" osa="verkko"}
```

Verkko on tiivis. Viiden muuttujan yhteisjakaumassa on 31 vapaata
lukua, verkossa kymmenen, ja jokainen niistä on kysymys, johon
asiantuntija tai lokiaineisto osaa vastata: kuinka usein levyvika
näkyy lokissa? Ero kasvaa nopeasti: jos solmulla on enintään $k$
vanhempaa, verkko tarvitsee korkeintaan $n \cdot 2^k$ lukua, kun
täysi taulu vaatii $2^n - 1$.

## Tarkka päättely luettelemalla

Päättelytehtävä on laskea kysytyn muuttujan jakauma, kun osa
muuttujista on havaittu: $P(X \mid e)$. Loput muuttujat ovat
piilossa, ja niiden yli summataan:
$$P(X \mid e) = \frac{P(X, e)}{P(e)} = \alpha \sum_{y} P(X, e, y),$$
missä $y$ käy läpi piilomuuttujien arvoyhdistelmät ja $\alpha$ on
normitusvakio. Jokainen summattava on taulujen tulo.

```{.python tiedosto="esimerkit/kirjasto/bayes.py" osa="luettelo"}
```

```{.python tiedosto="esimerkit/09-verkko.py" osa="kyselyt"}
```

```{.tuloste tiedosto="esimerkit/09-verkko.odotettu" rivit="3-8"}
```

Taulukosta voi lukea koko vianhaun. Hälytys nostaa kuormapiikin
todennäköisyyden 10 prosentista 63:een ja levyvian kahdesta 14,5:een:
kuorma on yleisempi syy, joten se on todennäköisempi selitys.
Lokivirhe kääntää tilanteen, ja levyvian todennäköisyys nousee
83 prosenttiin. Samalla kuormapiikin todennäköisyys *laskee* 63:sta
22 prosenttiin, vaikka lokivirhe ei liity kuormaan mitenkään.
Ilmiön nimi on **poisselittäminen** (*explaining away*): kun yksi syy
selittää havainnon, muita syitä ei enää tarvita. Viimeinen rivi
näyttää saman toisin päin. Kun kuormapiikki tiedetään, levyvian
todennäköisyys putoaa 14,5 prosentista 2,7:ään, lähes lähtötasolleen.

## Riippumattomuus verkon rakenteesta

Verkon rakenne kertoo, mitkä muuttujat ovat ehdollisesti
riippumattomia, ennen kuin yhtään lukua lasketaan. Kolmen solmun
verkkoja on kolmea perustyyppiä:

```{.dot otsikko="Kolme perusrakennetta (periaatekuva). Ketjussa ja haarassa keskisolmun havaitseminen katkaisee yhteyden päiden välillä; törmäyksessä se avaa sen."}
digraph {
  nodesep=0.35; ranksep=0.4;
  node [shape=ellipse];
  subgraph cluster_k { label="ketju"; color="#B8C4C8";
    k1 [label="levyvika"]; k2 [label="hidas"]; k3 [label="hälytys"];
    k1 -> k2 -> k3; }
  subgraph cluster_h { label="haara (yhteinen syy)"; color="#B8C4C8";
    h0 [label="levyvika"]; h1 [label="hidas"]; h2 [label="lokivirhe"];
    h0 -> h1; h0 -> h2; }
  subgraph cluster_t { label="törmäys (yhteinen seuraus)"; color="#B8C4C8";
    t1 [label="kuorma"]; t2 [label="levyvika"]; t0 [label="hidas"];
    t1 -> t0; t2 -> t0; }
}
```

- **Ketju** $A \rightarrow B \rightarrow C$: $A$ vaikuttaa $C$:hen
  vain $B$:n kautta. Kun $B$ tunnetaan, $A$ ei kerro $C$:stä mitään
  uutta.
- **Haara** $A \leftarrow B \rightarrow C$: yhteinen syy tekee
  seurauksista riippuvia. Kun syy tunnetaan, seuraukset ovat
  riippumattomia.
- **Törmäys** $A \rightarrow B \leftarrow C$: syyt ovat
  riippumattomia, kunnes yhteinen seuraus (tai jokin sen
  jälkeläisistä) havaitaan. Havainto tekee niistä riippuvia.

Yleinen sääntö on **d-erotus** (*d-separation*): kaksi muuttujaa
ovat ehdollisesti riippumattomia, jos jokainen niiden välinen polku
on jossain kohdassa tukossa. Polun tukkii havaittu ketjun tai haaran
keskisolmu tai havaitsematon törmäys, jonka jälkeläisiäkään ei ole
havaittu. Luvuilla laskettuna:

```{.python tiedosto="esimerkit/09-verkko.py" osa="riippumattomuus"}
```

```{.tuloste tiedosto="esimerkit/09-verkko.odotettu" rivit="10-14"}
```

Ensimmäinen rivi on sama kuin levyvian lähtötaso 0,020: ilman
havaintoa hitaudesta syyt ovat riippumattomia. Seuraavat kaksi
näyttävät törmäyksen avautumisen, ja viimeiset kaksi ketjun
katkeamisen: kun hitaus tiedetään, levyvika ei muuta hälytyksen
todennäköisyyttä.

## Päättelyn hinta

Luetteleminen käy läpi kaikki piilomuuttujien yhdistelmät, joten sen
aika on eksponentiaalinen piilomuuttujien määrään nähden.
**Muuttujien eliminointi** laskee saman summan järjestämällä termit
uudelleen ja tallettamalla välitulokset, kuten dynaaminen ohjelmointi
taidossa *Algoritmit*. Puumaisessa verkossa se on lineaarinen. Tarkka
päättely yleisessä Bayes-verkossa on kuitenkin NP-vaikeaa, joten
isoissa ja tiheissä verkoissa tyydytään likiarvoon.

## Likimääräinen päättely otannalla

Monte Carlo -menetelmä korvaa summan näytteillä. Verkosta on helppo
arpoa täysi tilanne: muuttujat käydään läpi vanhemmista lapsiin, ja
jokainen arvotaan taulunsa mukaan.

```{.python tiedosto="esimerkit/kirjasto/bayes.py" osa="otanta"}
```

**Hylkäysotanta** arpoo näytteitä, hylkää ne, jotka eivät sovi
havaintoihin, ja laskee osuuden jäljelle jääneistä. Menetelmä on
oikea mutta tuhlaileva: jos havainto on harvinainen, lähes kaikki
näytteet menevät hukkaan.

**Uskottavuuspainotus** (*likelihood weighting*) ei arvo havaittuja
muuttujia lainkaan. Ne kiinnitetään havaittuihin arvoihin, ja
näytteelle annetaan paino, joka on havaintojen todennäköisyys
kyseisessä näytteessä. Jokainen näyte on käytössä, mutta eri
painolla.

```{.python tiedosto="esimerkit/09-otanta.py" osa="vertailu"}
```

```{.tuloste tiedosto="esimerkit/09-otanta.odotettu" rivit="1-6"}
```

Hälytys ja lokivirhe yhdessä ovat harvinainen havainto: sadasta
näytteestä kelpasi kaksi ja sadastatuhannesta 1 455. Hylkäysotannan
arvio lepää siis noin 1,5 prosentin varassa näytteistä. Yksi ajo ei
kerro menetelmän tarkkuutta, joten esimerkin funktio `keskivirhe`
toistaa arvion 40 kertaa ja laskee keskimääräisen virheen:

![Otanta-arvion keskimääräinen virhe 40 toistossa näytemäärän
funktiona, molemmat akselit logaritmisia. Virhe pienenee suhteessa
lukuun $1/\sqrt{n}$.](kuvat/otanta.png){width=52%}

Virhe puolittuu vasta, kun näytteitä on nelinkertainen määrä, kuten
Monte Carlo -arvioissa aina. Tuhannella näytteellä
uskottavuuspainotuksen virhe on 0,034 ja hylkäysotannan 0,075: alle
puolet, mikä vastaa yli nelinkertaista näytemäärää. Sekään ei ole ihmelääke: jos havainnot ovat verkon
lehdissä ja epätodennäköisiä, useimpien näytteiden paino on lähes
nolla ja arvio lepää muutaman näytteen varassa. Silloin käytetään
Markovin ketju -menetelmiä, jotka muuttavat yhtä muuttujaa kerrallaan
havaintojen pysyessä kiinni.

## Piilotila ajassa: suodatus

Moni epävarma suure muuttuu ajan myötä, ja siitä saadaan havainto
kerrallaan: laitteen kunto, robotin sijainti, puhuttu sana.
**Piilo-Markov-malli** (*hidden Markov model*, HMM) on Bayes-verkko,
jossa sama rakenne toistuu joka aika-askeleella. Piilotila $X_t$
riippuu vain edellisestä tilasta (Markov-oletus), ja havainto $E_t$
vain senhetkisestä tilasta.

```{.dot otsikko="Piilo-Markov-malli aukikirjoitettuna (periaatekuva). Tilat X eivät näy; havainnot E näkyvät."}
digraph {
  rankdir=LR; nodesep=0.2; ranksep=0.35;
  node [shape=ellipse];
  x1 [label=<X<SUB>1</SUB>>]; x2 [label=<X<SUB>2</SUB>>];
  x3 [label=<X<SUB>3</SUB>>]; x4 [label="…", shape=plaintext, style=""];
  e1 [label=<E<SUB>1</SUB>>, shape=box]; e2 [label=<E<SUB>2</SUB>>, shape=box];
  e3 [label=<E<SUB>3</SUB>>, shape=box];
  x1 -> x2 -> x3 -> x4;
  x1 -> e1; x2 -> e2; x3 -> e3;
  { rank=same; x1; e1; } { rank=same; x2; e2; } { rank=same; x3; e3; }
}
```

**Suodatus** (*filtering*) laskee jakauman nykyisestä tilasta kaikkien
tähänastisten havaintojen ehdolla. Sen ei tarvitse muistaa
havaintohistoriaa: edellinen jakauma riittää. Päivityksessä on kaksi
vaihetta. **Ennuste** vie jakauman askeleen eteenpäin siirtymämallilla,
ja **korjaus** painottaa sen uuden havainnon uskottavuudella ja
normittaa:
$$P(X_{t+1} \mid e_{1:t+1}) = \alpha\, P(e_{t+1} \mid X_{t+1})
\sum_{x_t} P(X_{t+1} \mid x_t)\, P(x_t \mid e_{1:t}).$$

```{.python tiedosto="esimerkit/kirjasto/bayes.py" osa="suodatus"}
```

Esimerkissä seurataan laakerin kuntoa päivittäisestä
tärinämittauksesta. Kuluminen etenee yhteen suuntaan, ja mittaus on
epäluotettava: ehjäkin laakeri tärisee joskus, ja viallinen voi
näyttää hetken hyvältä.

```{.python tiedosto="esimerkit/09-suodatus.py" osa="malli"}
```

```{.tuloste tiedosto="esimerkit/09-suodatus.odotettu"}
```

![Suodatuksen tulos: havainnot ja uskomus laakerin tilasta päivän
jälkeen.](kuvat/suodatus.png){width=50%}

Yksittäinen kohonnut lukema heilauttaa uskomusta vain vähän: päivänä
3 kulumisen todennäköisyys nousee 18 prosenttiin ja palaa seuraavana
päivänä yhdeksään. Päivän 9 korkea lukema ei yksin riitä toteamaan
vikaa (36 %), mutta kun päivät 11 ja 12 toistavat sen, vian
todennäköisyys on 89 prosenttia. Koska kuluminen ei mallissa parane,
päivän 10 parempi lukema ei palauta laakeria ehjäksi. Jatkuvalle
tilalle sama ennuste–korjaus-rakenne on Kalman-suodin.

## Käytännössä

- **Rakenna verkko syistä seurauksiin.** Tauluista tulee pieniä ja
  luvut voi kysyä asiantuntijalta. Kaari ei silti todista syysuhdetta.
- **Tarkista rakenne riippumattomuuksilla.** Jokainen puuttuva kaari
  on väite ehdollisesta riippumattomuudesta. Onko se uskottava?
- **Aloita tarkalla päättelyllä.** Muutaman kymmenen muuttujan
  harva verkko ratkeaa tarkasti, ja tarkka tulos on otannan testi.
- **Raportoi otannan epävarmuus.** Aja arvio usealla siemenellä.
- **Varo nollia tauluissa.** Nollaa ei mikään havainto voi muuttaa.

## Itsearviointi

- Osaat rakentaa Bayes-verkon ja kirjoittaa sen yhteisjakauman
  taulujen tulona.
- Osaat laskea posteriorin luettelemalla ja selittää
  poisselittämisen.
- Osaat päätellä verkon rakenteesta ehdollisen riippumattomuuden.
- Osaat toteuttaa hylkäysotannan ja uskottavuuspainotuksen ja
  arvioida niiden virheen.
- Osaat suodattaa piilo-Markov-mallin tilan ennuste- ja
  korjausvaiheella.
