# FFT laitteistona

Alasmuunnin erotti yhden kanavan. Kun halutaan nähdä koko kaista
kerralla (spektrianalysaattori, kanavointi, OFDM-vastaanotin),
tarvitaan nopea Fourier-muunnos. Diskreetti Fourier-muunnos ja
FFT-algoritmin idea oletetaan tunnetuiksi taidoista *Kompleksiluvut ja
Fourier-analyysi* ja *Digitaalinen signaalinkäsittely*. Tämä luku
käsittelee toteutusta: miten radix-2-perhonen lasketaan kiinteällä
pilkulla, miten ylivuoto estetään, miten data kiertää muistissa ja
millä perusteella rakenne valitaan.

## Perhonen

$N$ pisteen radix-2-FFT:ssä on $\log_2 N$ vaihetta, ja jokaisessa
vaiheessa on $N/2$ perhosta. Perhonen ottaa kaksi kompleksilukua ja
tuottaa kaksi:

$$a' = a + w b, \qquad b' = a - w b, \qquad w = e^{-2\pi j k / N}$$

Laitteistona perhonen on yksi kompleksinen kertolasku eli neljä
reaalista kertojaa ja kuusi summainta. Kiertokertoimet $w$ luetaan
taulukosta, jossa on $N/2$ arvoa Q1.15-muodossa. Tulo $w b$ on
Q2.30-muodossa, joten $a$ siirretään samaan muotoon ennen summaa, ja
tulos kavennetaan kerran:

```{.python tiedosto="esimerkit/malli/fft.py" osa="perhonen"}
```

Kavennus on sama `ulostulo` kuin suotimissa: pyöristys lähimpään ja
saturaatio. Parametri `siirto` ratkaisee skaalauksen, johon palataan
seuraavassa osiossa.

Kerroin $w = 1$ ei mahdu Q1.15:een, joten taulukossa on sen paikalla
$32767/32768$. Virhe on pieni mutta kertautuu: kuuden vaiheen jälkeen
tasavirtalokero on noin 0,01 % liian pieni. Mallin testi tarkistaa
tämän luvun, jottei poikkeamaa tulkita myöhemmin viaksi.

Laskenta tehdään paikallaan: perhosen tulokset kirjoitetaan samoihin
muistipaikkoihin, joista syötteet luettiin, joten muistia tarvitaan
vain $N$ sanaa. Jotta vaiheiden parit osuvat kohdalleen, näytteet
kirjoitetaan muistiin *bittikäänteiseen* järjestykseen: näyte $i$
menee osoitteeseen, joka saadaan kääntämällä $i$:n bitit.
Ohjelmistossa se on silmukka, laitteistossa pelkkää johdotusta.

```{.python tiedosto="esimerkit/malli/fft.py" osa="kaanto"}
```

```{.python tiedosto="esimerkit/malli/fft.py" osa="fft"}
```

## Skaalaus ja ylivuoto

Perhosen ulostulo voi olla kaksi kertaa syötteitään suurempi, joten
$\log_2 N$ vaiheen jälkeen tulos voi olla $N$ kertaa sisääntulon
kokoinen. Kiinteällä sanaleveydellä on kolme tapaa suhtautua tähän, ja
malli toteuttaa ne kaikki:

```{.tuloste tiedosto="esimerkit/odotetut/fft_tarkkuus.odotettu" asti="bitti lisää"}
```

**Ilman skaalausta** summa kiertää alueen yli jo ensimmäisissä
vaiheissa, ja tulos on käyttökelvoton: puolet lokeroista on väärin.

**Puolitus joka vaiheessa** pitää sanan leveyden vakiona. Tulos on
DFT jaettuna $N$:llä, ja kosinin huippu 0,9 näkyy kahdessa lokerossa
arvona 0,45. Puolitus ei maksa laitteistossa mitään, koska se
yhdistyy kertoimen murtobittien pudotukseen: kavennuksen siirto on 16
eikä 15.

**Kasvava leveys** lisää bitin joka vaiheessa. Mitään ei pudoteta,
mutta muisti ja summaimet on mitoitettava viimeisen vaiheen mukaan:
22 bittiä 16:n sijasta, ja kertojan toinen tekijä ei enää mahdu 16
bitin DSP-lohkoon.

Puolitus ei yksin estä ylivuotoa. Kompleksiluvun komponentti voi
kasvaa perhosessa enemmän kuin kaksinkertaiseksi: jos $a$ ja $b$ ovat
alueen nurkassa, summan reaaliosa voi olla $1 + \sqrt{2}$ kertaa
syötteen komponentti. Puolitettunakin se on 1,21 eli alueen
ulkopuolella. Ylivuotoa ei tule, jos sisääntulon *itseisarvo* on
enintään yksi. Muuten kavennuksen saturaatio rajaa tuloksen, ja RTL:n
testi näyttää tämän kompleksisella kanttiaallolla.

Tarkkuus mitataan vertaamalla mallia liukuluku-FFT:hen:

```{.python tiedosto="esimerkit/analyysit/fft_tarkkuus.py" osa="sqnr"}
```

```{.tuloste tiedosto="esimerkit/odotetut/fft_tarkkuus.odotettu" alkaen="SQNR (dB)" asti="87.3   87.4"}
```

![SQNR sanaleveyden funktiona samasta mittauksesta. Puolittava FFT
seuraa 6 dB:n suoraa, ja pidempi muunnos on tasaisesti huonompi.
Kasvava leveys ei menetä tarkkuutta vaiheissa, joten se on kapeilla
sanoilla 30–40 dB parempi, kunnes kiertokertoimien 16 bittiä
rajoittavat tuloksen noin 87 dB:iin.](kuvat/fft-sqnr.png){width=80%}

Puolittavassa rakenteessa jokainen vaihe pyöristää ja lisää saman
verran kohinaa, mutta satunnaisen signaalin teho puolittuu
vaiheessa: kahden riippumattoman luvun summa kasvaa vain
$\sqrt{2}$-kertaiseksi, ja se jaetaan kahdella. Signaali vajoaa siis puoli
bittiä vaihetta kohden kohinaan nähden. Kymmenen vaiheen muunnos
($N = 1024$) on 12 dB huonompi kuin kuuden vaiheen, kuten taulukko
näyttää. Sanaleveys valitaan tästä: 16 bittiä antaa 64 pisteellä
72 dB ja 1024 pisteellä 60 dB. Jos se ei riitä, levennetään sanaa tai
skaalataan vain niissä vaiheissa, joissa ylivuoto on mahdollinen
(lohkoliukuluku: yhteinen eksponentti koko kehykselle).

## Iteratiivinen rakenne

Pienin toteutus on yksi perhonen, $N$ sanan muisti ja kerrointaulukko.
Kehys ladataan muistiin, perhonen käy vaiheet läpi yksi kerrallaan ja
tulos puretaan muistista.

```{.dot otsikko="Iteratiivinen FFT. Yksi perhonen lukee parin muistista, laskee ja kirjoittaa tuloksen takaisin samoihin paikkoihin. Laskurit s (vaihe) ja c (perhonen) tuottavat osoitteet."}
digraph {
  rankdir=LR; nodesep=0.3; ranksep=0.35;
  node [height=0.4];
  x [label="x[n]", shape=plaintext, style=""];
  X [label="X[k]", shape=plaintext, style=""];
  lask [label="laskurit\ns, c"];
  ram [label="muisti\n64 × 32 b."];
  rom [label="kertoimet\n32 × 32 b."];
  mul [label="w · b\n4 kertojaa"];
  sum [label="a ± w b\nkavennus"];
  x -> ram [label="bitit käännetty"];
  lask -> ram [label="osoitteet"];
  lask -> rom;
  ram -> mul [label="b"];
  rom -> mul [label="w"];
  ram -> sum [label="a"];
  mul -> sum;
  ram -> sum [label="a′, b′", dir=back];
  sum -> X [style=invis];
  ram -> X [constraint=false];
  { rank=same; x; lask; }
}
```

Muistissa on yksi lukuportti ja yksi kirjoitusportti, ja molemmat ovat
tahdistettuja. Tällaisen muistin synteesi sijoittaa lohko-RAMiin:

```{.systemverilog tiedosto="esimerkit/rtl/fft_iter.sv" osa="muisti"}
```

Osoitteet lasketaan kahdesta laskurista. Vaiheessa $s$ perhosen parin
osoitteet eroavat bitissä $s$, joten ne saadaan lisäämällä
perhoslaskuriin $c$ nolla tai ykkönen sen bitin kohdalle. Kertoimen
osoite on $c$:n $s$ alinta bittiä siirrettynä taulukon alkuun:

```{.systemverilog tiedosto="esimerkit/rtl/fft_iter.sv" osa="osoitteet"}
```

Perhonen on viiden vaiheen liukuhihna. Koska lukuportteja on yksi,
$a$ ja $b$ luetaan peräkkäisillä jaksoilla ja tulokset kirjoitetaan
samoin:

```{.systemverilog tiedosto="esimerkit/rtl/fft_iter.sv" osa="perhonen"}
```

Perhonen vie siis kaksi jaksoa. Uusi perhonen voi alkaa ennen kuin
edellinen on kirjoitettu, koska saman vaiheen perhoset käyttävät eri
muistipaikkoja. Vaiheiden välillä tämä ei päde: seuraava vaihe lukee
edellisen tuloksia. Ohjaus odottaa siksi vaiheen lopussa neljä jaksoa,
kunnes liukuhihna on tyhjä. Kehyksen kesto seuraa näistä luvuista:

```{.python tiedosto="esimerkit/malli/fft.py" osa="jaksot"}
```

Testi vertaa jokaisen lokeron malliin ja mittaa keston:

```{.tuloste tiedosto="esimerkit/odotetut/cocotb-fft.odotettu"}
```

Perustapausten tulokset tunnetaan ennalta. Täyden asteikon impulssi
antaa tasaisen spektrin $32767/64 \approx 512$, tasavirta päätyy
lokeroon 0 ja kosini lokeroihin 5 ja 59. Satunnaisten kehysten SQNR on
sama 72 dB, jonka analyysi ennusti mallista. Kanttiaallon lokeron 8
tarkka arvo olisi 39554, joka ei mahdu 16 bittiin: saturaatio rajaa
sen, ja RTL saturoi samassa kohdassa kuin malli. Viimeinen testi
syöttää näytteen joka jaksolla ja varmistaa, että lataus, laskenta ja
purku kestävät täsmälleen funktion `jaksot` ilmoittamat määrät.

## Iteratiivinen vai liukuhihnoitettu

Iteratiivinen rakenne ei ota näytteitä vastaan laskennan aikana.
Kun näytevirta on jatkuva, vaihtoehto on liukuhihnoitettu rakenne,
jossa jokaisella vaiheella on oma perhosensa. Yleisin muoto on
*single-path delay feedback* (SDF): vaiheen perhosen rinnalla on
viivelinja, johon kehyksen alkupuoli odottaa loppupuolta. Summa jatkaa
seuraavaan vaiheeseen ja erotus kiertää viivelinjan kautta.
Viivelinjojen pituudet ovat $N/2, N/4, \ldots, 1$, yhteensä $N - 1$
sanaa. Kaksi viimeistä vaihetta kertovat vain luvuilla $\pm 1$ ja
$\pm j$, joten kertojia tarvitaan $\log_2 N - 2$ vaiheessa.

```{.tuloste tiedosto="esimerkit/odotetut/fft_tarkkuus.odotettu" alkaen="rakenteet:"}
```

Muistia on saman verran, mutta kertojien määrä kasvaa vaiheiden mukana
ja läpäisy on näyte jaksossa. Iteratiivinen rakenne tarvitsee noin
$\log_2 N + 2$ kellojaksoa näytettä kohden: 64 pisteen kehyksillä se
käsittelee kahdeksasosan liukuhihnan näytemäärästä, ja osuus pienenee
muunnoksen pidetessä. Valinta tehdään samalla laskulla kuin luvun 8
suotimissa: kuinka monta kellojaksoa näytettä kohden on käytettävissä.
Jos niitä on tarpeeksi, yksi perhonen riittää, ja jatkuvalle
näytevirralle lisätään toinen muisti, johon seuraava kehys kertyy
laskennan aikana. Jos näyte tulee joka jaksolla, tarvitaan liukuhihna.
UP5K:n kahdeksaan DSP-lohkoon liukuhihnoitettu 64 pisteen muunnos ei
mahdu.

Iteratiivinen 64 pisteen FFT syntetisoituna:

```{.tuloste tiedosto="esimerkit/raportit/fft.odotettu"}
```

| Toteutus | SB_MAC16 | Lohko-RAM | Soluja | Fmax |
|----------|----------|-----------|--------|------|
| FFT, 64 pistettä (kääre), DSP-lohkoilla | 4 | 2 | 842 | – |
| FFT, 64 pistettä (kääre), LUT | – | 2 | 4107 | 21 MHz |

Muisti (64 × 32 bittiä) vie kaksi lohko-RAMia ja perhonen neljä
DSP-lohkoa. LUT-toteutuksessa neljä 16 × 16 -kertojaa vie valtaosan
soluista, ja kriittinen polku kulkee muistin ulostulosta kertojan läpi
tulorekisteriin. Kellotaajuudella 21 MHz kehys valmistuu 26
mikrosekunnissa.

## Ikkunointi

Kun signaalin taajuus ei osu lokeroon, sen teho vuotaa kaikkiin
lokeroihin. Ikkunafunktio pienentää vuotoa; ikkunoiden ominaisuudet
ovat taidon *Digitaalinen signaalinkäsittely* asiaa. Laitteistossa
ikkuna on taulukko ja yksi kertolasku näytettä kohden ennen muistiin
kirjoitusta:

```{.python tiedosto="esimerkit/analyysit/fft_tarkkuus.py" osa="ikkuna"}
```

Symmetrisestä ikkunasta riittää tallentaa puolet. Iteratiivisessa
rakenteessa kertojaa ei tarvitse lisätä, koska perhosen kertojat ovat
latauksen aikana vapaina.

```{.tuloste tiedosto="esimerkit/odotetut/fft_tarkkuus.odotettu" alkaen="kosini lokeroiden" asti="Hann"}
```

![Lokeroiden 5 ja 6 väliin osuva kosini 16-bittisellä FFT:llä ja
liukuluvuilla. Ilman ikkunaa vuoto on yli −40 dBFS koko kaistalla, ja
kiinteän pilkun tulos on sama kuin liukulukutulos. Hann-ikkunalla
vuoto putoaa nopeasti, kunnes vastaan tulee sanan pohja: yksi LSB on
−90 dBFS, ja nollaksi pyöristyneet lokerot on piirretty tasolle
−96 dBFS.](kuvat/fft-ikkuna.png){width=100%}

Ikkuna paljastaa sanan pohjan. Puolittava FFT pitää siniaallon tason
ennallaan, mutta ulostulon LSB pysyy 16 bitillä tasolla −90 dBFS
muunnoksen pituudesta riippumatta. Pidempi muunnos kaventaa lokeroita
mutta ei tuo tätä heikompia signaaleja näkyviin. Ilman ikkunaa asiaa
ei huomaa, koska vuoto peittää pohjan. Kun dynamiikkaa tarvitaan
enemmän, sanaa levennetään tai annetaan leveyden kasvaa vaiheissa.

## Käytännössä

- Päätä skaalaus ennen sanaleveyttä. Puolitus joka vaiheessa on
  yksinkertaisin ja ylivuotovarma, kun sisääntulon itseisarvo on
  rajattu; sen hinta on puoli bittiä vaihetta kohden.
- Rajaa sisääntulon itseisarvo, ei vain komponentteja, tai pidä
  saturaatio perhosessa ja testaa se signaalilla, joka todella
  ylittää alueen.
- Mittaa SQNR mallista käytettävällä pituudella ja leveydellä.
  Kiertokertoimien leveys rajoittaa tarkkuutta yhtä lailla kuin datan.
- Kirjoita muisti tahdistetulla luvulla ja tarkista raportista, että
  se päätyi lohko-RAMiin.
- Kun liukuhihna lukee ja kirjoittaa samaa muistia, selvitä, milloin
  luku voi osua vielä kirjoittamattomaan tulokseen. Tyhjennys vaiheen
  lopussa on yksinkertaisin ratkaisu.
- Valitse rakenne läpäisyn mukaan: yksi perhonen, kun kellojaksoja on
  näytettä kohden runsaasti, liukuhihna, kun näytevirta on jatkuva.
- Tarkista kehyksen kesto testissä kaavaa vasten. Ohjauksen virhe
  näkyy usein yhden jakson erona ennen kuin se näkyy datassa.

## Itsearviointi

- Osaat kirjoittaa radix-2-perhosen kiinteällä pilkulla ja kertoa,
  missä muodossa tulo, summa ja tulos ovat.
- Osaat selittää, miksi puolitus joka vaiheessa ei yksin estä
  ylivuotoa ja mitä se maksaa signaali-kohinasuhteessa.
- Osaat johtaa perhosen parin ja kiertokertoimen osoitteet vaiheen ja
  laskurin arvosta ja selittää, miksi lataus tehdään bittikäänteisessä
  järjestyksessä.
- Osaat laskea iteratiivisen FFT:n kehyksen keston ja verrata
  iteratiivisen ja liukuhihnoitetun rakenteen kertojia, muistia ja
  läpäisyä.
- Osaat arvioida, kuinka heikko signaali erottuu annetulla
  sanaleveydellä ja skaalauksella.
