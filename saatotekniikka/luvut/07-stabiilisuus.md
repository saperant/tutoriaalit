# Stabiilisuus ja varat

Takaisinkytkentä voi tehdä stabiilista prosessista epästabiilin
säätöpiirin. Jokainen säädin on kompromissi nopeuden ja tämän riskin
välillä, ja kompromissin tekemiseen tarvitaan mitta sille, kuinka
kaukana rajasta ollaan. Pelkkä tieto "navat ovat vasemmalla" ei riitä,
koska malli on aina hieman väärä. Tässä luvussa stabiilisuutta
katsotaan ensin napojen ja sitten taajuusvasteen kautta, ja tuloksena
ovat stabiilisuusvarat, joilla säädön kestävyys ilmoitetaan.

## Navat vahvistuksen funktiona

Moottorin asemasäädössä P-säätimellä suljetun silmukan navat ovat
yhtälön $s\,(\tau_e\tau_m s^2 + \tau_m s + 1) + 20K_p = 0$ juuret.
Kun vahvistusta kasvatetaan, navat liikkuvat s-tasossa. Niiden piirtämää
käyrää kutsutaan **juuriuraksi**.

```{.python tiedosto="esimerkit/07-navat.py" osa="navat"}
```

```{.tuloste tiedosto="esimerkit/07-navat.odotettu"}
```

![Asemasäädön juuriura. Navat lähtevät avoimen silmukan navoista
(ristit). Kaksi niistä kohtaa reaaliakselilla, irtoaa kompleksipariksi
ja kaartuu kohti oikeaa puolitasoa. Kolmas napa on kaukana
vasemmalla kuvan ulkopuolella.](kuvat/juuriura.png){width=64%}

Pienellä vahvistuksella vaste on hidas ja värähtelemätön. Arvolla
$K_p = 1$ hallitseva napapari on kompleksinen ja vaimennussuhde 0,56,
mikä vastaa 12 %:n ylitystä. Vahvistuksen kasvaessa navat liikkuvat
lähes pystysuoraan ylös: värähtely nopeutuu, mutta sen vaimeneminen ei.
Arvolla $K_p = 100$ navat ovat imaginaariakselilla, kuten
Routhin–Hurwitzin kriteeri ennustaa (ehto on $K_p < 1/(20\tau_e)$), ja
sen jälkeen piiri on epästabiili.

Juuriura antaa hyvän mielikuvan siitä, mitä vahvistus tekee, ja
toisen kertaluvun kaavat yhdistävät hallitsevan napaparin
vaimennussuhteen ylitykseen. Menetelmällä on kuitenkin kaksi rajaa.
Viive $e^{-Ls}$ ei ole polynomi, joten viiveellisellä prosessilla ei ole
äärellistä määrää napoja. Eikä napojen sijainti kerro suoraan, kuinka
paljon mallivirhettä piiri kestää. Kumpaankin vastaa taajuustaso.

## Nyquistin kriteeri

Oletetaan, että silmukka katkaistaan ja siihen syötetään sinisignaali.
Jos signaali palaa silmukan kierrettyään täsmälleen samankokoisena ja
vastakkaisessa vaiheessa, eli $L(j\omega) = -1$, takaisinkytkennän
miinusmerkki kääntää sen alkuperäiseksi, ja värähtely ylläpitää itse
itseään. Piste $-1$ on siksi silmukkavahvistuksen kriittinen piste.

**Nyquistin kriteeri** tekee tästä täsmällisen. Piirretään $L(j\omega)$
kompleksitasoon, kun $\omega$ käy läpi kaikki taajuudet. Silloin

$$Z = N + P,$$

missä $P$ on avoimen silmukan epästabiilien napojen määrä, $N$ käyrän
kierrokset pisteen $-1$ ympäri myötäpäivään ja $Z$ suljetun silmukan
epästabiilien napojen määrä. Stabiilille prosessille ($P = 0$) sääntö on
yksinkertainen: käyrä ei saa kiertää pistettä $-1$.

```{.python tiedosto="esimerkit/07-nyquist.py" osa="kierrokset"}
```

Kriteeri käyttää vain taajuusvastetta, joten viive ei ole ongelma:
$e^{-j\omega L}$ kiertää vaihetta muuttamatta itseisarvoa. Esimerkissä
on uuni viiveineen ja lisäksi epästabiili prosessi, jonka stabilointi
vaatii takaisinkytkentää:

```{.python tiedosto="esimerkit/07-nyquist.py" osa="tapaukset"}
```

```{.tuloste tiedosto="esimerkit/07-nyquist.odotettu"}
```

![Nyquistin käyrät. Vasemmalla uuni: vahvistuksella 20 käyrä kiertää
pisteen $-1$ (risti), ja piiri on epästabiili. Oikealla epästabiili
prosessi: vahvistuksella 5 käyrä kiertää pisteen kerran vastapäivään,
mikä kumoaa prosessin oman epästabiilin navan. Pisteviiva on
negatiivisten taajuuksien peilikuva.](kuvat/nyquist.png){width=100%}

Uuni käyttäytyy odotetusti: liian suuri vahvistus venyttää käyrän
pisteen $-1$ yli. Epästabiili prosessi on opettavaisempi. Pienellä
vahvistuksella takaisinkytkentä ei riitä stabiloimaan sitä, sopivalla
riittää, ja liian suurella piiri on taas epästabiili, nyt kahdella
navalla. Vahvistuksella on sekä ala- että yläraja. Suljetun silmukan
navoista laskettu tulos on sama kuin kierroksista päätelty.

## Vahvistusvara ja vaihevara

Kun avoin silmukka on stabiili, stabiilisuus riippuu siitä, kummalta
puolelta käyrä ohittaa pisteen $-1$. Etäisyys pisteeseen ilmoitetaan
kahdella luvulla:

- **Vahvistusvara** on kerroin, jolla silmukkavahvistusta voi
  kasvattaa ennen kuin piiri on rajalla. Se luetaan taajuudelta
  $\omega_{180}$, jolla vaihe on −180°: vara on $1/|L(j\omega_{180})|$.
- **Vaihevara** on vaihejättö, jonka silmukkaan voi lisätä ennen rajaa.
  Se luetaan **rajataajuudelta** $\omega_c$, jolla $|L| = 1$: vara on
  $180° + \arg L(j\omega_c)$.

Bode-kuvaajasta, jossa itseisarvo ja vaihe on piirretty taajuuden
funktiona, kumpikin vara luetaan suoraan.

```{.python tiedosto="esimerkit/03-saatopiiri/saatopiiri.py" osa="varat"}
```

Funktio laskee varat tiheästä taajuusruudukosta eikä tarvitse
siirtofunktiota polynomina, joten sille kelpaa mikä tahansa silmukka,
myös viiveellinen tai mitattu. Uunille ja luvun 5 lambda-viritykselle:

```{.python tiedosto="esimerkit/07-varat.py" osa="varat"}
```

```{.tuloste tiedosto="esimerkit/07-varat.odotettu" asti="6 x"}
```

![Uunin ja PI-säätimen silmukkavahvistuksen Bode-kuvaaja. Vahvistusvara
luetaan taajuudelta, jolla vaihe on −180°, ja vaihevara taajuudelta,
jolla itseisarvo on yksi. Nelinkertainen vahvistus nostaa
itseisarvokäyrää ja siirtää rajataajuuden kohtaan, jossa vaihetta on
vähemmän jäljellä.](kuvat/bode.png){width=76%}

Nimellisellä virityksellä vahvistusvara on 8 ja vaihevara 59°, ja
ylitys jää kahdeksaan prosenttiin. Kun vahvistus nelinkertaistetaan,
vahvistusvara putoaa kahteen ja vaihevara 20 asteeseen, ja ylitys on
59 %. Vaihevara ja ylitys kulkevat käsi kädessä: toisen kertaluvun
järjestelmälle vaimennussuhde on karkeasti vaihevara asteina jaettuna
sadalla. Tavallisia vaatimuksia ovat vahvistusvara vähintään 2 ja
vaihevara 45–60°.

## Herkkyyshuippu

Kaksi varaa mittaa etäisyyttä pisteeseen $-1$ kahdessa suunnassa.
Käyrä voi silti kulkea läheltä jostain muusta suunnasta. Yksi luku
kattaa kaikki suunnat: **herkkyyshuippu**

$$M_s = \max_\omega |S(j\omega)| = \max_\omega \frac{1}{|1 + L(j\omega)|}$$

on Nyquistin käyrän ja pisteen $-1$ lyhimmän etäisyyden käänteisluku.
Se on samalla luvun 2 herkkyysfunktion suurin arvo eli pahin kerroin,
jolla säätö vahvistaa häiriöitä. Hyvän virityksen $M_s$ on 1,2–2.
Arvo 2 takaa vahvistusvaraksi vähintään 2 ja vaihevaraksi vähintään
29°. Taulukon nimellinen viritys ($M_s = 1{,}4$) on tällä mitalla
hyvä ja nelinkertainen vahvistus ($M_s = 3{,}4$) selvästi liian tiukka.

Herkkyyttä ei voi painaa pieneksi kaikilla taajuuksilla. **Boden
integraali** sanoo, että stabiilille silmukalle $\ln|S|$:n integraali
yli kaikkien taajuuksien on nolla: jokainen taajuusalue, jolla häiriöt
vaimenevat, maksetaan toisella alueella, jolla ne vahvistuvat. Ilmiötä
kutsutaan vesisänkyefektiksi, ja se näkyy luvun 2 kuvassa kohtana,
jossa $|S|$ nousee yli yhden.

## Viive on säädön vihollinen

Viive ei muuta silmukkavahvistuksen itseisarvoa, mutta lisää
vaihejättöä $\omega L$ radiaania, sitä enemmän mitä suurempi taajuus.
Vaihevara voidaan siksi ilmaista myös aikana: **viivevara** on
ylimääräinen viive, jonka piiri kestää, ja se on vaihevara
(radiaaneina) jaettuna rajataajuudella.

```{.python tiedosto="esimerkit/07-varat.py" osa="viivevara"}
```

```{.tuloste tiedosto="esimerkit/07-varat.odotettu" alkaen="viivevara"}
```

Simulaatio vahvistaa laskun: 30 sekunnin lisäviiveellä värähtely
vaimenee, 60 sekunnin lisäviiveellä kasvaa, ja raja on välissä.

Viive asettaa säädölle katon, jota mikään säädin ei riko: rajataajuus
ei voi olla juuri suurempi kuin $1/L$, koska sen yläpuolella viive
yksin syö koko vaihevaran. Jos säätö on liian hidas ja viive hallitsee,
tehokkain korjaus ei ole parempi säädin vaan lyhyempi viive: anturi
lähemmäs, nopeampi näytteistys, vähemmän suodatusta. Samanlaisen katon
asettavat oikean puolitason nollat (prosessi, joka lähtee aluksi
väärään suuntaan) ja epästabiilit navat, jotka puolestaan vaativat
tietyn vähimmäisnopeuden.

## Sama python-controlilla

Kirjaston `margin` laskee varat siirtofunktio-oliosta. Viive korvataan
**Padén approksimaatiolla**, rationaalifunktiolla, jonka vaihe seuraa
viiveen vaihetta haluttuun taajuuteen asti:

```{.python tiedosto="esimerkit/07-control.py" osa="control"}
```

```{.tuloste tiedosto="esimerkit/07-control.odotettu"}
```

Tulokset ovat samat kuin omalla funktiolla tarkasta viiveestä
lasketut.

## Käytännössä

- **Ilmoita säädön kestävyys varoina.** Vahvistusvara vähintään 2,
  vaihevara 45–60° ja $M_s$ alle 2 ovat hyviä lähtövaatimuksia.
- **Laske viivevara ja vertaa sitä tunnettuihin viiveisiin:**
  näyteväli, laskenta-aika, anturin suodin, väylän viive. Jos ne
  yhdessä ovat samaa luokkaa kuin viivevara, piiri on liian tiukka.
- **Mittaa silmukkavahvistus, jos voit.** Laitteesta mitattu
  taajuusvaste sisältää myös ne viiveet, jotka mallista puuttuvat.
- **Jos varat eivät riitä, hidasta.** Rajataajuuden pienentäminen
  on varmin tapa lisätä varoja. Seuraava luku näyttää, miten vaihetta
  saa lisää hidastamatta.

## Itsearviointi

- Osaat päätellä juuriurasta, miten vahvistuksen kasvattaminen muuttaa
  vasteen nopeutta ja vaimennusta.
- Osaat soveltaa Nyquistin kriteeriä stabiiliin ja epästabiiliin
  avoimeen silmukkaan.
- Osaat lukea vahvistus- ja vaihevaran Bode-kuvaajasta ja laskea ne
  taajuusvasteesta.
- Osaat selittää, mitä herkkyyshuippu mittaa ja miksi viive rajoittaa
  saavutettavaa nopeutta.
