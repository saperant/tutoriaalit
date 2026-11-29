# Alustus, normalisointi ja syvät verkot

Kaksikerroksinen verkko oppii lähes millä tahansa järkevillä
alkuarvoilla. Kolmenkymmenen kerroksen verkko ei opi, ellei signaali
kulje sen läpi molempiin suuntiin vaimenematta ja kasvamatta. Tämä luku
mittaa ongelman ja esittelee kolme ratkaisua, joita käytetään yhdessä:
harkittu alustus, normalisointi ja jäännöskytkennät.

## Painoja ei voi alustaa samaan arvoon

Yksinkertaisin alustus olisi nolla. Kokeillaan sitä ja vakioarvoa 0,5
verkolla 1–8–1, joka sovittaa sinikäyrää:

```{.python tiedosto="esimerkit/06-alustus.py" osa="symmetria"}
```

```{.tuloste tiedosto="esimerkit/06-alustus.odotettu" rivit="10-13"}
```

Nollilla verkko ei opi mitään: piilokerroksen ulostulo on nolla, joten
lähtöpainojen gradientti on nolla, ja koska lähtöpainot ovat nollia,
myös piilokerroksen gradientti on nolla. Vakioarvolla 0,5 gradientti ei
ole nolla, mutta se on **sama jokaiselle piiloneuronille**. Neuronit
alkavat samasta arvosta ja saavat saman päivityksen, joten ne pysyvät
samoina ikuisesti. Kahdeksan neuronin kerros käyttäytyy kuin yksi
neuroni. Satunnainen alustus rikkoo tämän symmetrian, ja siksi se on
välttämätön. Vakiotermit voi alustaa nolliksi, koska painot rikkovat
symmetrian jo.

## Varianssin säilyminen

Satunnaisuuden lisäksi tarvitaan oikea mittakaava. Tarkastellaan yhtä
neuronia, jolla on $n$ syötettä: $z = \sum_{i=1}^{n} w_i a_i$. Jos
painot ovat riippumattomia, nollakeskiarvoisia ja niiden varianssi on
$\sigma^2$, niin

$$\mathrm{Var}(z) = n \, \sigma^2 \, \mathrm{E}[a^2] .$$

Summan varianssi on siis edellisen kerroksen aktivaatioiden
neliökeskiarvo kerrottuna luvulla $n\sigma^2$. Jos kerroin on alle
yhden, signaali pienenee jokaisessa kerroksessa samalla kertoimella, ja
$K$ kerroksen jälkeen se on pienentynyt kertoimen $K$:nnen potenssin
verran. Jos kerroin on yli yhden, signaali kasvaa samoin. Vain kerroin
yksi säilyttää mittakaavan.

- **Tanh** on nollan lähellä lähes identiteetti, joten
  $\mathrm{E}[a^2] \approx \mathrm{Var}(z_{\text{ed}})$ ja ehto on
  $\sigma^2 = 1/n$. Tämä on **Xavier-alustus** (myös Glorot-alustus).
- **ReLU** nollaa puolet arvoista. Symmetriselle $z$:lle
  $\mathrm{E}[a^2] = \tfrac12 \mathrm{Var}(z_{\text{ed}})$, joten
  tarvitaan kaksinkertainen varianssi: $\sigma^2 = 2/n$. Tämä on
  **He-alustus**.

Taaksepäin kulussa pätee sama päättely, mutta $n$ on kerroksen
ulostulojen määrä. Kun kerrokset ovat samanlevyisiä, ehdot ovat samat.
Kirjaston funktio `alusta` (luku 4) toteuttaa molemmat.

## Mittaus: 30 kerrosta

Rakennetaan 30-kerroksinen verkko, jonka leveys on 128, ja mitataan
aktivaatioiden hajonta jokaisessa kerroksessa sekä takaisin kulkevan
gradientin normi:

```{.python tiedosto="esimerkit/06-alustus.py" osa="mittaus"}
```

```{.tuloste tiedosto="esimerkit/06-alustus.odotettu" rivit="1-8"}
```

![Aktivaatioiden hajonta ja gradientin normi kerroksittain 30-kerroksisessa verkossa (logaritminen asteikko). Suorat viivat tarkoittavat geometrista kasvua tai vaimenemista: sama kerroin jokaisessa kerroksessa.](kuvat/alustus.png){width=88%}

Teoria pitää. Oikealla varianssilla (ReLU ja $2/n$, tanh ja $1/n$)
hajonta ja gradientti pysyvät samassa suuruusluokassa läpi verkon.
Puolet liian pienellä varianssilla aktivaatiot pienenevät 30 kerroksessa
lähes viisi kertaluokkaa, ja ensimmäisen kerroksen gradientti on alle
kymmenestuhannesosa viimeisen kerroksen gradientista. Tämä on **katoava
gradientti**: ensimmäiset kerrokset eivät käytännössä opi. Kaksi kertaa
liian suurella varianssilla ReLU-verkon aktivaatiot ja gradientti
kasvavat neljä kertaluokkaa. Tämä on **räjähtävä gradientti**: yksi
askel heittää painot käyttökelvottomiksi.

Rivi "tanh, 4/n" näyttää kolmannen tapauksen. Aktivaatiot eivät kasva,
koska tanh rajaa ne välille $-1 \ldots 1$, mutta neuronit ovat
kyllästyneitä ja gradientti muuttuu silti kerroksesta toiseen.
Aktivaatioiden mittakaavan tarkistus ei siis yksin riitä.

Syy on molemmissa suunnissa sama: signaali kerrotaan jokaisessa
kerroksessa matriisilla, ja kolmenkymmenen kertoimen tulo on joko
hyvin pieni tai hyvin suuri, ellei jokainen kerroin ole lähellä yhtä.

## Normalisointi

Alustus asettaa mittakaavan vain opetuksen alussa. Kun painot
muuttuvat, mittakaava voi ajautua. **Normalisointikerros** pakottaa sen
kohdalleen jokaisella eteenpäin kululla.

**Kerrosnormalisointi** (engl. layer normalization) vakioi jokaisen
havainnon piirrevektorin erikseen: vähennetään vektorin keskiarvo
$\mu$ ja jaetaan keskihajonnalla $\sigma$. Sen jälkeen tulos skaalataan
ja siirretään opittavilla parametreilla $\gamma$ ja $\beta$, jotta
verkko voi tarvittaessa valita muun mittakaavan:

$$\mathrm{LN}(\mathbf{x}) = \gamma \odot
  \frac{\mathbf{x} - \mu}{\sqrt{\sigma^2 + \varepsilon}} + \beta .$$

```{.python tiedosto="esimerkit/04-pienverkko/pienverkko.py" osa="normalisointi"}
```

Funktio on koottu tensorin operaatioista, joten derivaattaa ei tarvitse
johtaa. Luvun 4 testi tarkisti sen.

**Eränormalisointi** (engl. batch normalization) tekee saman toisin
päin: jokainen piirre vakioidaan erän havaintojen yli. Siitä seuraa
kaksi käytännön eroa. Havainnon tulos riippuu muista saman erän
havainnoista, ja ennustettaessa erän tilastojen tilalla käytetään
opetuksen aikana kerättyjä liukuvia keskiarvoja, joten kerros toimii
opetuksessa ja käytössä eri tavoin. Eränormalisointi on yleinen
konvoluutioverkoissa. Kerrosnormalisointi ei riipu erästä, ja sitä
käytetään jonomalleissa ja transformereissa.

## Jäännöskytkennät

Kolmas keino muuttaa itse rakennetta. Tavallinen kerros laskee
$\mathbf{h}_{l+1} = f(\mathbf{h}_l)$. **Jäännöskytkentä** (engl.
residual connection, skip connection) lisää syötteen tulokseen:

$$\mathbf{h}_{l+1} = \mathbf{h}_l + f(\mathbf{h}_l) .$$

Kerros oppii nyt muutoksen edelliseen esitykseen, ei koko kuvausta.
Gradientin kannalta vaikutus näkyy derivaatasta:

$$\frac{\partial \mathbf{h}_{l+1}}{\partial \mathbf{h}_l}
  = I + \frac{\partial f}{\partial \mathbf{h}_l} .$$

Identiteettimatriisi $I$ antaa gradientille suoran reitin: se kulkee
summan läpi muuttumattomana jokaisessa kerroksessa, vaikka $f$:n
derivaatta olisi pieni. Ensimmäinen kerros saa gradientin
viimeisestä kerroksesta ilman kolmenkymmenen kertoimen tuloa.

```{.dot otsikko="Jäännöslohko (periaatekuva): normalisointi ja kerros laskevat muutoksen, joka lisätään ohi kulkevaan signaaliin." leveys="72%"}
digraph {
  rankdir=LR; nodesep=0.35; ranksep=0.4;
  node [shape=box];
  sisaan [label="h", shape=plaintext];
  normi [label="normalisointi"];
  kerros [label="kerros f"];
  plus [label="+", shape=circle, width=0.3, fixedsize=true];
  ulos [label="h + f(h)", shape=plaintext];
  sisaan -> normi -> kerros -> plus -> ulos;
  sisaan -> plus [constraint=false];
}
```

## Koe: kolme ja kolmekymmentä kerrosta

Opetetaan numeroiden luokitin neljällä rakenteella. Kaikissa on sama
määrä samanlevyisiä tanh-kerroksia ja Xavier-alustus:

```{.python tiedosto="esimerkit/06-syva.py" osa="verkko"}
```

Jokainen verkko opetetaan viisi epookkia SGD:llä ja momentilla,
askelpituus 0,005. Ennen opetusta mitataan kaksi asiaa: ensimmäisen
kerroksen gradientin normi ja **häiriön kasvu**. Jälkimmäisessä
syötettä muutetaan hyvin vähän ja katsotaan, kuinka paljon esitysten
suhteellinen ero on kasvanut viimeiseen piilokerrokseen mennessä:

```{.python tiedosto="esimerkit/06-syva.py" osa="hairio"}
```

```{.tuloste tiedosto="esimerkit/06-syva.odotettu" rivit="1-9"}
```

![Vasemmalla häiriön kasvu kerroksittain 30 piilokerroksen verkossa ennen opetusta, oikealla opetushäviö epookeittain (logaritmiset asteikot). Pelkän normalisoinnin verkossa häiriö kasvaa geometrisesti.](kuvat/syva.png){width=88%}

Kolmella kerroksella kaikki rakenteet oppivat, ja normalisointi ja
jäännöskytkentä nopeuttavat opetusta. Kolmellakymmenellä erot ovat
suuria:

- **Sellaisenaan** verkko oppii hitaasti. Xavier-alustus pitää
  gradientin hengissä, mutta ensimmäisen kerroksen gradientti on
  kuudesosa matalan verkon gradientista.
- **Jäännöskytkennällä** gradientti on ensimmäisessä kerroksessa kaksi
  kertaluokkaa suurempi, ja verkko oppii.
- **Jäännöskytkentä ja normalisointi yhdessä** antavat parhaan tuloksen,
  paremman kuin matala verkko.
- **Normalisointi yksin** ei opi tällä askelpituudella lainkaan: häviö
  jää arvauksen tasolle ($\ln 10 \approx 2{,}30$).

## Miksi normalisointi yksin ei riitä

Häiriön kasvu selittää viimeisen rivin. Pelkän normalisoinnin verkossa
pieni ero syötteessä on 30 kerroksen jälkeen yli 20-kertainen, eli se
kasvaa noin 11 prosenttia jokaisessa kerroksessa. Muissa rakenteissa
kasvu jää alle neljän.

Syy on tanh:n ja normalisoinnin yhdistelmä. Tanh puristaa arvoja:
yksikköhajontaisesta syötteestä tulee ulostulo, jonka hajonta on noin
0,6. Tavallisessa verkossa signaali ja sen mukana erot pienenevät
kerros kerrokselta. Normalisointi palauttaa hajonnan ykköseen
kertomalla arvot noin luvulla 1,7, ja sama kerroin suurentaa erot.
Nettovaikutus on jokaisessa kerroksessa hieman yli yhden, ja
kolmenkymmenen kerroksen tulo on suuri. Sama tulo vaikuttaa taaksepäin:
ensimmäisen kerroksen gradientti on 40-kertainen tavalliseen verkkoon
verrattuna.

Signaalin mittakaava on siis kunnossa, mutta verkko on herkkä: pieni
muutos alkupään painoissa muuttaa ulostuloa paljon. Askel, joka sopii
muille rakenteille, on tälle verkolle liian suuri, ja opetus hyppii
oppimatta. Kokeillaan 25 kertaa pienempää askelta ja kolminkertaista
epookkimäärää:

```{.tuloste tiedosto="esimerkit/06-syva.odotettu" rivit="11-13"}
```

Nyt verkko oppii, mutta hitaasti ja kauas jäännösverkon tuloksesta.
(Tuloste on kynnysvertailu, koska tämän ajon tarkat luvut vaihtelevat
suorittimesta toiseen: myös laskennan pyöristyserot kasvavat verkossa
samalla kertoimella.)

Jäännöslohkossa normalisointi on haaran sisällä. Ohi kulkeva signaali
ei kulje normalisoinnin läpi, joten sitä ei venytetä, ja häiriön kasvu
jää 1,4:ään. Tämä rakenne, jäännöskytkentä ja sen sisällä normalisointi
ennen kerrosta, on nykyisten syvien verkkojen perusosa. Luvun 11
transformer-lohko on täsmälleen tällainen.

## Käytännössä

- **Käytä aktivointifunktiota vastaavaa alustusta:** He ReLU:lle,
  Xavier tanh:lle ja sigmoidille. Kehysten oletukset tekevät tämän
  yleensä oikein.
- **Mittaa, älä oleta.** Tulosta aktivaatioiden hajonta ja gradientin
  normi kerroksittain ensimmäisellä erällä. Jos ne muuttuvat
  kertaluokkia kerroksesta toiseen, opetus ei onnistu. Oikea mittakaava
  ei vielä riitä: mittaa myös, kasvaako pieni häiriö verkon läpi.
- **Yli kymmenen kerroksen verkkoon kuuluvat jäännöskytkennät ja
  normalisointi.** Käytä vakiintunutta lohkorakennetta äläkä keksi omaa.
- **Eränormalisoinnissa opetus- ja käyttötila on vaihdettava oikein.**
  Unohtunut tilanvaihto on tavallinen syy siihen, että malli toimii
  opetuksessa mutta ei käytössä.
- **Räjähtävä gradientti näkyy häviön hyppynä** tai arvona `nan`.
  Pienennä askelta, lisää lämmittely tai leikkaa gradientin normia.

## Itsearviointi

- Osaat selittää, miksi painojen alustus samaan arvoon estää verkkoa
  oppimasta.
- Osaat johtaa varianssin säilymisen ehdon ja perustella, miksi ReLU
  tarvitsee kaksinkertaisen varianssin tanh:iin verrattuna.
- Osaat mitata aktivaatioiden ja gradientin suuruuden kerroksittain ja
  tunnistaa katoavan ja räjähtävän gradientin.
- Osaat kirjoittaa kerrosnormalisoinnin kaavan ja kertoa, miten
  eränormalisointi eroaa siitä.
- Osaat perustella jäännöskytkennän vaikutuksen gradienttiin derivaatan
  $I + \partial f/\partial \mathbf{h}$ avulla.
- Osaat selittää, miksi normalisointi yksin tekee syvästä tanh-verkosta
  herkän ja miksi se sijoitetaan jäännöshaaran sisään.
