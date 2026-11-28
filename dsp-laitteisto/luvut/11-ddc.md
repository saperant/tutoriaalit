# Alasmuunninketju

Edelliset luvut rakensivat lohkoja yksi kerrallaan. Vastaanottimen
etupää on niistä koottu ketju: oskillaattori ja sekoitin siirtävät
halutun kanavan nollataajuudelle, CIC pudottaa näytetaajuuden ja
kanavasuodin rajaa kaistan. Ketjua kutsutaan digitaaliseksi
alasmuuntimeksi (*digital down-converter*, DDC). Taito
*Ohjelmistoradio* tekee saman ohjelmistona; tässä ketju toteutetaan
laitteistoksi, jolloin suunniteltavaa on lohkojen välissä: mitkä
taajuudet laskostuvat minkin desimoinnin jälkeen, kuinka leveä
jokainen välitulos on ja miten näytetaajuuden vaihtuminen näkyy
liitännöissä.

## Ketjun rakenne

Sisääntulo on reaalinen näytevirta, esimerkiksi AD-muuntimelta.
Sekoitin kertoo sen kompleksisella oskillaattorilla $e^{-j\omega_0
n}$, eli kosinilla ja negatiivisella sinillä. Tulos on kompleksinen
signaali, jossa taajuudella $\omega_0$ ollut kanava on
nollataajuudella. Kaksi haaraa, I ja Q, tarvitaan, koska reaalisen
signaalin spektri on symmetrinen: yhdellä haaralla nollataajuuden
ylä- ja alapuoli laskostuisivat päällekkäin.

```{.dot otsikko="Alasmuunninketju. Sekoittimen jälkeen I- ja Q-haara ovat samanlaiset; näytetaajuus putoaa kahdessa vaiheessa kuudestoistaosaan."}
digraph {
  rankdir=LR; nodesep=0.25; ranksep=0.3;
  node [height=0.38];
  x [label="x[n]\nQ1.11, fs", shape=plaintext, style=""];
  nco [label="NCO\ncos, sin"];
  mi [label="×", shape=circle, width=0.3];
  mq [label="×", shape=circle, width=0.3];
  ci [label="CIC\n↓8"]; cq [label="CIC\n↓8"];
  ki [label="kanavasuodin\n↓2"]; kq [label="kanavasuodin\n↓2"];
  yi [label="I\nQ1.15, fs/16", shape=plaintext, style=""];
  yq [label="Q\nQ1.15, fs/16", shape=plaintext, style=""];
  x -> mi; x -> mq;
  nco -> mi [label="cos"]; nco -> mq [label="−sin"];
  mi -> ci -> ki -> yi;
  mq -> cq -> kq -> yq;
  { rank=same; mi; mq; nco; }
}
```

Malli kootaan aiempien lukujen funktioista. Kosini on sama
oskillaattori, jonka vaihe alkaa neljänneskierroksesta:

```{.python tiedosto="esimerkit/malli/ddc.py" osa="sekoitin"}
```

```{.python tiedosto="esimerkit/malli/ddc.py" osa="ketju"}
```

Ketjun malli on siis vaiheiden yhdistelmä, ja jokainen vaihe on sama
funktio, johon lohkon oma RTL-testi vertaa. Välitulokset palautetaan
erikseen, koska suunnitelma tarkistetaan niistä.

## Taajuussuunnitelma

Jokainen desimointi laskostaa spektrin. Suunnitelma vastaa kahteen
kysymykseen: mitkä taajuudet päätyvät halutun kaistan päälle, ja mikä
suodin vaimentaa ne *ennen* kyseistä desimointia.

CIC desimoi kahdeksalla, joten halutun kaistan päälle laskostuvat
kaistat $f_s/8$:n monikertojen ympäriltä. CIC:n nollat ovat juuri
näillä taajuuksilla (luku 7), ja vaimennus on pienin kaistan reunassa.
Kaikki muu jää CIC:n ulostuloon ja on kanavasuotimen tehtävä.

Kanavasuodin toimii taajuudella $f_{s1} = f_s/8$ ja desimoi kahdella.
Sen päästökaista ulottuu taajuuteen $0{,}125 f_{s1}$ ja estokaista
alkaa taajuudesta $0{,}375 f_{s1}$, joka on se kaista, joka laskostuu
päästökaistalle. Väli $0{,}125$–$0{,}375$ laskostuu vain itsensä päälle,
joten sitä ei tarvitse vaimentaa. Leveä siirtymäkaista tekee
suotimesta lyhyen. Samaan suotimeen yhdistetään luvun 7 kompensaattori,
joka korjaa CIC:n päästökaistan taipuman:

```{.python tiedosto="esimerkit/analyysit/ddc.py" osa="kanava"}
```

```{.tuloste tiedosto="esimerkit/odotetut/ddc.odotettu" asti="estokaista"}
```

Analyysi tarkistaa, että lasketut kertoimet ovat samat kuin
versionhallinnassa olevat. Kertoimien summa on 2: suodin vahvistaa
6 dB, mihin palataan vahvistusbudjetissa.

Testisignaalissa on kolme lähetettä ja kohinaa. Haluttu asema on
amplitudimoduloitu kantoaalto. Sen vieressä on kaksi kertaa
voimakkaampi naapurikanava, ja kolmas lähete on sijoitettu juuri
sille kaistalle, jonka CIC laskostaa halutun päälle:

```{.python tiedosto="esimerkit/malli/ddc.py" osa="signaali"}
```

Suunnitelma lasketaan jokaiselle häiritsijälle erikseen: vaimennus
CIC:ssä, taajuus desimoinnin jälkeen ja vaimennus kanavasuotimessa.

```{.python tiedosto="esimerkit/analyysit/ddc.py" osa="suunnitelma"}
```

```{.tuloste tiedosto="esimerkit/odotetut/ddc.odotettu" alkaen="taajuussuunnitelma" asti="peilikuva"}
```

Rivit kertovat, kumpi suodin hoitaa minkin häiritsijän:

- **Naapurikanava** on CIC:n pääkeilassa, joten CIC vaimentaa sitä
  vain 9 dB. Se ei laskostu halutun päälle, ja kanavasuodin poistaa
  sen.
- **Laskostuva häiritsijä** päätyy CIC:n jälkeen päästökaistalle
  ($0{,}096 f_{s1}$), eikä kanavasuodin voi enää erottaa sitä
  halutusta. Koko vaimennus, 63 dB, on CIC:n nollan varassa. Jos se ei
  riitä, CIC:hen lisätään aste tai sen desimointisuhdetta pienennetään;
  myöhempi suodin ei auta.
- **Peilikuva** on reaalisen signaalin negatiivinen taajuuskomponentti,
  jonka sekoitin siirtää taajuudelle $-2 f_0$. Se on kaukana
  nollataajuudesta, ja CIC poistaa sen.

![Spektri ketjun jokaisen vaiheen jälkeen samasta datasta, jonka testi
ajaa RTL:n läpi. Taajuusakseli on kaikissa sisääntulon
näytetaajuuden osina, joten kuva tarkentuu vaihe vaiheelta
nollataajuuden ympärille. Ylhäällä vasemmalla harmaat kaistat ovat ne,
jotka CIC laskostaa halutun kanavan päälle. Harmaat käyrät ovat
seuraavan suotimen vaste. Alhaalla vasemmalla naapurikanava on vielä
paikallaan, ja CIC:n vaimentamat jäännökset (muun muassa laskostunut
häiritsijä ja naapurin peilikuva) erottuvat juuri ja juuri kohinasta.
Oikealla
jäljellä ovat kantoaalto ja sen kaksi
sivukaistaa.](kuvat/ddc-spektrit.png){width=100%}

## Leveydet ja vahvistus

Ketjun jokaisessa liitoksessa päätetään, montako bittiä jatkaa
eteenpäin. Vahvistusbudjetti kertoo, millä tasolla signaali on
kussakin kohdassa suhteessa täyteen asteikkoon:

```{.tuloste tiedosto="esimerkit/odotetut/ddc.odotettu" alkaen="leveydet ja vahvistus" asti="kertoimien summa"}
```

**Sekoitin** kertoo 12-bittisen näytteen 12-bittisellä
oskillaattorilla. Tulo on 24-bittinen Q2.22, ja se kavennetaan
takaisin Q1.11:een samalla pyöristyksellä kuin suotimissa. Taso putoaa
6 dB, koska reaalisen signaalin spektrin kahdesta puoliskosta vain
toinen päätyy nollataajuudelle. Toinen siirtyy taajuudelle $-2f_0$, ja
CIC poistaa sen.

**CIC** kasvattaa sanaa yhdeksän bittiä (luku 7). Ulostuloon otetaan
21 bitistä 16 ylintä, jolloin vahvistus täyteen asteikkoon nähden on
yksi. Ulostulo on neljä bittiä sisääntuloa leveämpi, ja bitit ovat
aitoja: kun näytetaajuus putoaa kuudestoistaosaan, kaistalle jäävä
kvantisointikohina pienenee 12 dB eli kaksi bittiä. Jos ulostulo
kavennettaisiin takaisin 12 bittiin, desimoinnin tuoma tarkkuus
hukattaisiin.

**Kanavasuodin** palauttaa sekoittimen 6 dB kertoimien summalla 2,
jolloin täyden asteikon kantoaalto sisääntulossa on täysi asteikko
ulostulossa. Vahvistus sijoitetaan ketjun loppuun, koska vasta siellä
häiritsijät on poistettu: aiemmin se veisi voimakkaan naapurikanavan
saturaatioon. Kertoimien itseisarvojen summa on 2,77, joten ulostulo
voi silti ylittää alueen, ja kavennus saturoi kuten muissakin
suotimissa.

Mallin välituloksista mitatut tasot vastaavat budjettia:

```{.tuloste tiedosto="esimerkit/odotetut/ddc.odotettu" alkaen="tasot vaiheittain" asti="kanavasuodin   "}
```

Kantoaalto kulkee ketjun läpi suunnitellusti: −6 dB sekoittimessa ja
+6 dB lopussa. Naapurikanava on sisääntulossa 6 dB haluttua
voimakkaampi ja ulostulossa 67 dB sitä heikompi. Häiritsijöiden
jäännökset poikkeavat suunnitelmasta muutaman desibelin (naapurille
suunnitelma antaa −86 dBFS), koska −86 dBFS on enää 1,6 ulostulon
LSB:tä: sillä tasolla lukemaan vaikuttavat kohina ja ketjun omat
pyöristykset.

## Näytetaajuuden vaihtuminen

Ketjussa on kolme näytetaajuutta mutta vain yksi kello. Hitaampaa
kelloa ei tehdä jakamalla: jokainen lohko toimii samalla kellolla, ja
`valid` kertoo, millä jaksolla näyte on olemassa. CIC nostaa
`validin` joka kahdeksannella sisääntulon näytteellä ja kanavasuodin
joka kuudennellatoista. Seuraavalle lohkolle edellisen `valid` on
kellon sallinta.

Sekoitin on kahden virran liitos. Se laskee tulon, kun sekä näyte että
oskillaattorin arvo ovat tarjolla ja seuraava vaihe ottaa vastaan.
Oskillaattorit etenevät vain silloin, joten ne pysyvät tahdissa
sisääntulon kanssa, vaikka näytteitä tulisi tauoin:

```{.systemverilog tiedosto="esimerkit/rtl/ddc.sv" osa="oskillaattorit"}
```

```{.systemverilog tiedosto="esimerkit/rtl/ddc.sv" osa="sekoitin"}
```

Haarat ovat samat lohkot samoilla kättelysignaaleilla. Ne etenevät
jakso jaksolta yhdessä, joten Q-haaran `ready` ja `valid` jätetään
kytkemättä, ja simulaatiossa väite tarkistaa, että haarat todella
pysyvät tahdissa:

```{.systemverilog tiedosto="esimerkit/rtl/ddc.sv" osa="haarat"}
```

Kanavasuotimessa on 15 kerrointa, ja ulostuloja tarvitaan yksi 16
kellojaksoa kohden. Yksi kertoja haaraa kohden riittää siis, kun se
käy kertoimet läpi peräkkäin kuten luvun 8 aikamultipleksoitu suodin.
Erona on, että näytteitä saapuu laskennan aikana. Ne kirjoitetaan
rengaspuskuriin, joka on muisti eikä siirtorekisteri:

```{.systemverilog tiedosto="esimerkit/rtl/fir_desimoiva.sv" osa="muisti"}
```

```{.systemverilog tiedosto="esimerkit/rtl/fir_desimoiva.sv" osa="laskenta"}
```

Lohko-RAMin sisältöä ei voi nollata yhdellä jaksolla. Siksi suodin
laskee, montako näytettä nollauksen jälkeen on kirjoitettu, ja lukee
kirjoittamattomat paikat nollina. Ilman tätä nollauksen jälkeiset
ensimmäiset ulostulot riippuisivat edellisestä ajosta, eikä tulos
vastaisi mallia.

Alla oleva kaavio on simuloitu ketjun RTL:stä, kun näyte tulee joka
kellojaksolla. `cic_valid` ja `m_valid` näyttävät kaksi hitaampaa
näytetaajuutta, ja `laskee` kertoo, milloin kanavasuotimen kertoja on
käytössä: 15 jaksoa kuudestatoista.

```{.ajoituskaavio tiedosto="esimerkit/kaaviot/ddc-tahti.json" otsikko="Alasmuunnin simulaatiosta täydellä nopeudella: kolme näytetaajuutta yhdessä kellossa"}
```

`s_ready` pysyy ylhäällä koko ajan. Se on ketjun tärkein
ajoitusvaatimus: AD-muunnin ei pysähdy odottamaan, joten ketjun on
otettava näyte vastaan joka jaksolla. Kanavasuotimen laskenta vie 15
jaksoa ja seuraavan käynnistys yhden, eli budjetti on käytetty
tarkalleen.
Yksi kerroin lisää tai yksi liukuhihnavaihe kertojan perään, ja ketju
pysäyttäisi sisääntulon joka kuudennellatoista jaksolla. Testi
tarkistaa tämän erikseen:

```{.python tiedosto="esimerkit/penkit/test_ddc.py" osa="nopeus"}
```

Vastapaine kulkee ketjussa taaksepäin samalla tavalla kuin yhdessä
lohkossa. Jos ulostulon vastaanottaja ei lue tulosta, kanavasuodin
pysähtyy, sitten CIC ja lopulta sekoitin. Kun sisääntulo ei voi
pysähtyä, vastaanottajan on oltava aina valmis tai ketjun perässä on
oltava FIFO.

## Tulos

Testi syöttää testisignaalin RTL:ään satunnaisin tauoin ja
vastapaineella ja vertaa jokaisen I- ja Q-näytteen malliin:

```{.python tiedosto="esimerkit/penkit/test_ddc.py" osa="asema"}
```

```{.tuloste tiedosto="esimerkit/odotetut/cocotb-ddc.odotettu"}
```

Tasot on laskettu RTL:n ulostulosta, ja ne ovat samat kuin analyysin
mallista mittaamat. Kantoaalto on nollataajuudella ja sivukaistat
12 dB sen alapuolella, kuten modulaatiosyvyys 0,5 edellyttää.

![Ketjun ulostulo aikatasossa. I ja Q ovat saman verhokäyrän kaksi
projektiota: niiden suhde on vakio, koska oskillaattori on tarkalleen
kantoaallon taajuudella ja lähetteen vaihe (0,7 rad) näkyy
kulmana. Itseisarvo seuraa lähetteen verhokäyrää, kun ketjun viive
(61,5 sisääntulon näytettä) otetaan huomioon. Naapurikanavasta, joka
oli sisääntulossa kaksi kertaa haluttua voimakkaampi, ei näy
jälkeä.](kuvat/ddc-kantataajuus.png){width=100%}

Itseisarvo ja kulma saadaan I:stä ja Q:sta luvun 5 CORDICilla
vektoritilassa. Jos oskillaattorin taajuus poikkeaa kantoaallosta, I ja
Q pyörivät erotaajuudella; sen korjaaminen takaisinkytkennällä
(kantoaallon synkronointi) kuuluu taitoon *Digitaalinen tiedonsiirto*.
Silmukan kannalta ketjun viive on olennainen luku: se on lähes neljä
ulostulon näytettä, ja siitä suurin osa on kanavasuotimen ryhmäviivettä.

## Resurssit

Ketju syntetisoidaan luvun 10 vuolla:

```{.tuloste tiedosto="esimerkit/raportit/ddc.odotettu"}
```

| Toteutus | SB_MAC16 | Lohko-RAM | Soluja | Fmax |
|----------|----------|-----------|--------|------|
| alasmuunnin (kääre), DSP-lohkoilla | 4 | 4 | 1362 | – |
| alasmuunnin (kääre), LUT | – | 4 | 3777 | 15 MHz |

Kertojia on neljä: kaksi sekoittimessa ja yksi kummassakin
kanavasuotimessa. Rinnakkaisina kanavasuotimet veisivät symmetriaa
hyödyntäenkin kahdeksan kertojaa kumpikin, eikä ketju mahtuisi piirin
kahdeksaan DSP-lohkoon. Lohko-RAMeista kaksi on oskillaattorien
taulukoita ja kaksi kanavasuotimien rengaspuskureita. Puskuri
rekistereinä olisi 512 kiikkua ja 32 sanan lukumultiplekseri suodinta
kohden.

LUT-toteutuksen kriittinen polku kulkee kanavasuotimen kertojan,
kertymän ja kavennuksen läpi. Koska näyte tulee joka kellojaksolla,
kellotaajuus on myös suurin näytetaajuus. Nopeampi ketju vaatisi
liukuhihnavaiheen kertojan ja kertymän väliin, mutta edellä nähtiin,
ettei laskennassa ole yhtään vapaata jaksoa. Jakso vapautuu
lyhentämällä suodinta, hyödyntämällä kertoimien symmetriaa
esisummaimella (kahdeksan tuloa viidentoista sijasta) tai ottamalla
toinen kertoja. Rakenteen valinta, kellojaksojen budjetti ja ajoitus
ratkaistaan siis yhdessä.

## Käytännössä

- Tee taajuussuunnitelma ennen suotimia: listaa jokaiselle
  desimoinnille kaistat, jotka laskostuvat halutun päälle, ja nimeä
  suodin, joka vaimentaa ne.
- Häiritsijää, joka on laskostunut päästökaistalle, ei voi enää
  poistaa. CIC:n nollien vaimennus kaistan reunassa mitoittaa ketjun
  ensimmäisen vaiheen.
- Kirjoita vahvistusbudjetti taulukoksi: taso ja sanaleveys jokaisen
  vaiheen jälkeen. Sijoita vahvistus sinne, missä häiritsijät on jo
  poistettu.
- Älä kavenna desimoinnin jälkeen sisääntulon leveyteen: desimointi
  tuo tarkkuutta puoli bittiä näytetaajuuden puolittumista kohden.
- Käytä yhtä kelloa ja `valid`-signaalia kellon sallintana. Laske
  jokaiselle lohkolle kellojaksot ulostuloa kohden ja testaa täydellä
  nopeudella, ettei sisääntulo pysähdy.
- Mittaa tasot mallin välituloksista ja vertaa suunnitelmaan. RTL:ää
  verrataan malliin vain bittitarkasti.
- Siirrä viivelinjat muistiin, kun näytteitä luetaan yksi
  kerrallaan, ja huolehdi siitä, mitä muistissa on nollauksen jälkeen.

## Itsearviointi

- Osaat piirtää alasmuunninketjun ja selittää, miksi sekoittimen
  jälkeen tarvitaan kaksi haaraa.
- Osaat laskea, mitkä taajuudet laskostuvat halutun kaistan päälle
  kussakin desimoinnissa, ja kertoa, mikä suodin vaimentaa ne.
- Osaat laatia vahvistus- ja leveysbudjetin ja perustella, missä
  kohdassa ketjua kavennetaan ja missä vahvistetaan.
- Osaat selittää, miten yksi kello ja `valid`-signaali toteuttavat
  kolme näytetaajuutta ja miten vastapaine kulkee ketjun läpi.
- Osaat tarkistaa, riittävätkö kellojaksot aikamultipleksoidulle
  suotimelle, kun sisääntulo ei saa pysähtyä.
