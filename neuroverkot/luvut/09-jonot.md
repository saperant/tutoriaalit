# Jonot ja takaisinkytketyt verkot

Teksti, puhe ja anturien aikasarjat ovat jonoja: alkioiden järjestys
kantaa merkityksen, ja pituus vaihtelee. Täysin kytketty verkko vaatii
kiinteän kokoisen syötteen eikä tiedä järjestyksestä mitään. Tässä
luvussa käsitellään kaksi asiaa, joita jokainen jonomalli tarvitsee:
symbolien esittäminen vektoreina ja tiedon kuljettaminen jonon kohdasta
toiseen. Jälkimmäiseen esitellään ensin vanhempi ratkaisu,
takaisinkytkentä, ja sen rajat. Seuraava luku esittelee
huomiomekanismin, joka on korvannut sen useimmissa tehtävissä.

## Upotukset

Merkit ja sanat ovat symboleja, ja verkko laskee luvuilla. Symbolin
numero sellaisenaan olisi huono syöte, koska se väittäisi, että
symboli 7 on lähempänä symbolia 8 kuin symbolia 2. Luokittelussa käytetty
yksi ykkönen ja muuten nollia -koodaus ei väitä mitään, mutta se on
yhtä pitkä kuin sanasto.

**Upotus** (engl. embedding) antaa jokaiselle symbolille oman
$d$-ulotteisen vektorin. Vektorit ovat taulukon $E$ rivejä, ja ne ovat
mallin parametreja: ne opitaan samalla gradienttimenetelmällä kuin
painot. Upotuksen haku on rivin poiminta, `E[jonot]`. Se on sama asia
kuin yksi ykkönen -vektorin kertominen matriisilla $E$, mutta ilman
turhia nollilla kertomisia. Taaksepäin kulussa derivaatta lisätään
niille riveille, jotka poimittiin (luvun 4 operaatio "poiminta").

Opetuksen aikana symbolit, jotka esiintyvät samanlaisissa yhteyksissä,
saavat samankaltaiset vektorit, koska samankaltainen vektori tuottaa
samankaltaisen ennusteen. Upotusavaruuden etäisyydet alkavat siis
vastata käyttötapojen samankaltaisuutta.

## Takaisinkytketty verkko

**Takaisinkytketty verkko** (engl. recurrent neural network, RNN) lukee
jonon alkio kerrallaan ja pitää yllä **tilaa** $\mathbf{h}_t$, johon se
tiivistää kaiken siihen asti näkemänsä:

$$\mathbf{h}_t = \tanh(\mathbf{x}_t W_x + \mathbf{h}_{t-1} W_h +
  \mathbf{b}) .$$

Samat painot $W_x$, $W_h$ ja $\mathbf{b}$ käytetään jokaisella
askeleella. Se on painojen jakamista ajassa, samaan tapaan kuin
konvoluutio jakaa painot paikassa: malli toimii minkä tahansa pituiselle
jonolle, ja parametrien määrä ei riipu pituudesta.

```{.dot otsikko="Takaisinkytketty verkko auki kerittynä kolmelle askeleelle (periaatekuva). Jokainen laatikko on sama kerros samoilla painoilla." leveys="82%"}
digraph {
  rankdir=LR; nodesep=0.3; ranksep=0.45;
  node [shape=box];
  h0 [label="h₀ = 0", shape=plaintext];
  s1 [label="tanh"]; s2 [label="tanh"]; s3 [label="tanh"];
  x1 [label="x₁", shape=plaintext]; x2 [label="x₂", shape=plaintext];
  x3 [label="x₃", shape=plaintext];
  y [label="lähtökerros", style="rounded"];
  h0 -> s1;
  s1 -> s2 [label="h₁"];
  s2 -> s3 [label="h₂"];
  s3 -> y [label="h₃"];
  x1 -> s1; x2 -> s2; x3 -> s3;
  {rank=same; x1; s1} {rank=same; x2; s2} {rank=same; x3; s3}
}
```

```{.python tiedosto="esimerkit/09-rnn.py" osa="rnn"}
```

Toteutus on silmukka. Automaattinen derivointi rakentaa graafin, jossa
sama painotensori esiintyy jokaisella askeleella, ja sen gradientti on
kaikkien askelten osuuksien summa.

Testitehtävä mittaa suoraan muistia: jono satunnaisia merkkejä, ja
vastaus on jonon **ensimmäinen** merkki. Verkon on säilytettävä yksi
tieto tilassaan koko jonon ajan, vaikka jokainen uusi merkki muokkaa
tilaa.

## Gradientti ajassa

Auki keritty verkko on syvä verkko, jossa on yksi kerros jokaista
aika-askelta kohti. Luvun 6 ongelma on siis mukana pahimmassa
muodossaan: 30 merkin jono on 30-kerroksinen verkko, ja jokainen kerros
kertoo gradientin **samalla** matriisilla. Tilan $\mathbf{h}_t$
vaikutus lopputulokseen on tulo

$$\frac{\partial \mathbf{h}_T}{\partial \mathbf{h}_t}
  = \prod_{s=t+1}^{T} \frac{\partial \mathbf{h}_s}{\partial
  \mathbf{h}_{s-1}} ,$$

ja jokainen tekijä sisältää matriisin $W_h$ ja tanh:n derivaatan, joka
on alle yksi. Mitataan:

```{.python tiedosto="esimerkit/09-rnn.py" osa="gradientti"}
```

```{.tuloste tiedosto="esimerkit/09-rnn.odotettu" rivit="1-4"}
```

![Häviön gradientin normi tilan suhteen jonon eri kohdissa ennen opetusta (logaritminen asteikko). Tavallisessa takaisinkytketyssä verkossa gradientti pienenee geometrisesti taaksepäin mentäessä.](kuvat/gradientti-ajassa.png){width=54%}

Tavallisessa verkossa ensimmäisen askeleen tilan gradientti on viisi
kertaluokkaa pienempi kuin viimeisen. Häviö ei käytännössä riipu siitä,
mitä verkko teki jonon alussa, joten gradienttimenetelmä ei voi oppia
käyttämään jonon alkua. Jos $W_h$ on suuri, sama tulo kasvaa
geometrisesti ja gradientti räjähtää. Räjähtämiseen auttaa gradientin
leikkaus (luku 5). Katoamiseen tarvitaan toinen rakenne.

## Portit

Portitettu verkko ratkaisee ongelman samalla ajatuksella kuin
jäännöskytkentä: tilalle annetaan reitti, jota pitkin se kulkee
askeleesta toiseen muuttumattomana, ellei verkko päätä toisin.
**GRU** (engl. gated recurrent unit) laskee jokaisella askeleella
kaksi **porttia**, jotka ovat sigmoidin läpi vietyjä lukuja väliltä
0–1:

$$\begin{aligned}
\mathbf{z}_t &= \sigma(\mathbf{x}_t W_{xz} + \mathbf{h}_{t-1} W_{hz}
  + \mathbf{b}_z) && \text{päivitysportti} \\
\mathbf{r}_t &= \sigma(\mathbf{x}_t W_{xr} + \mathbf{h}_{t-1} W_{hr}
  + \mathbf{b}_r) && \text{nollausportti} \\
\tilde{\mathbf{h}}_t &= \tanh(\mathbf{x}_t W_x + (\mathbf{r}_t \odot
  \mathbf{h}_{t-1}) W_h + \mathbf{b}) && \text{ehdokas} \\
\mathbf{h}_t &= (1 - \mathbf{z}_t) \odot \mathbf{h}_{t-1}
  + \mathbf{z}_t \odot \tilde{\mathbf{h}}_t
\end{aligned}$$

Viimeinen rivi on olennainen. Kun päivitysportti $z$ on lähellä nollaa,
$\mathbf{h}_t \approx \mathbf{h}_{t-1}$: tila kopioituu sellaisenaan ja
derivaatta $\partial \mathbf{h}_t / \partial \mathbf{h}_{t-1}$ on
lähellä identiteettiä. Portti on tilan jokaiselle alkiolle erikseen
opittu, syötteestä riippuva kytkin: osa tilasta voi säilyttää vanhaa
tietoa satoja askelia, kun toinen osa päivittyy joka merkillä.

```{.python tiedosto="esimerkit/09-rnn.py" osa="gru"}
```

Päivitysportin vakiotermi alustetaan negatiiviseksi, jolloin portti on
aluksi lähes kiinni ja tila oletuksena säilyy. Ilman tätä $z \approx
0{,}5$ ja tila puolittuisi joka askeleella, eli gradientti katoaisi
kuten ennenkin. Kuvan violetti käyrä on mitattu tällä alustuksella.

**LSTM** (engl. long short-term memory) on vanhempi ja yleisempi
rakenne samalla periaatteella. Siinä on erillinen muistisolu
$\mathbf{c}_t$ ja kolme porttia: unohdusportti päättää, mitä solusta
säilytetään, syöttöportti, mitä siihen kirjoitetaan, ja lähtöportti,
mitä siitä näytetään ulos. Solun päivitys on sama
summa kuin GRU:n viimeinen rivi.

## Koe: lyhyt ja pitkä jono

Molemmat mallit opetetaan Adamilla 600 askelta. Jokaisella askeleella
arvotaan 32 uutta jonoa, joten malli ei voi opetella jonoja ulkoa.

```{.tuloste tiedosto="esimerkit/09-rnn.odotettu" rivit="6-9"}
```

Viiden merkin jonolla molemmat oppivat tehtävän täydellisesti. 30
merkin jonolla tavallinen verkko jää arvauksen tasolle: gradientti ei
yllä jonon alkuun, joten verkko ei koskaan saa signaalia siitä, että
ensimmäinen merkki on tärkeä. Portitettu verkko oppii tehtävän samalla
opetuksella.

## Takaisinkytkennän rajat

Portit pidentävät muistia kymmenistä askelista satoihin, mutta kaksi
rakenteellista rajaa jää:

- **Kaikki kulkee tilan läpi.** Kiinteän kokoiseen vektoriin on
  mahduttava kaikki, mitä jonon alusta myöhemmin tarvitaan. Pitkässä
  tekstissä se on pullonkaula.
- **Laskenta on peräkkäistä.** Askelta $t$ ei voi laskea ennen
  askelta $t-1$, joten jonon käsittelyä ei voi rinnakkaistaa pituuden
  suunnassa. Se rajoittaa sitä, kuinka suurella aineistolla malli
  ehditään opettaa.

Huomiomekanismi poistaa molemmat: jokainen kohta voi katsoa suoraan
mihin tahansa aiempaan kohtaan, ja kaikki kohdat lasketaan yhtä aikaa.

## Käytännössä

- **Käytä porttirakennetta (GRU tai LSTM)**, jos käytät
  takaisinkytkentää. Tavallinen takaisinkytketty verkko on
  opetusesimerkki.
- **Leikkaa gradientin normi.** Räjähtävä gradientti on jonomalleissa
  tavallinen, ja leikkaus on vakiovaruste.

## Itsearviointi

- Osaat selittää, miksi symbolit esitetään upotusvektoreina ja miten
  upotustaulukko oppii.
- Osaat kirjoittaa takaisinkytketyn verkon päivityssäännön ja
  toteuttaa sen silmukkana.
- Osaat perustella auki kerityn verkon avulla, miksi gradientti katoaa
  tai räjähtää pitkissä jonoissa.
- Osaat kirjoittaa GRU:n tilan päivityksen ja selittää, miten
  päivitysportti säilyttää gradientin.
- Osaat nimetä takaisinkytkennän kaksi rakenteellista rajaa.
