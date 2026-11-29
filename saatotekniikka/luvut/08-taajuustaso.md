# Suunnittelu taajuustasossa

Edellisessä luvussa silmukkavahvistuksesta luettiin, kuinka hyvä
valmis säätö on. Sama kuvaaja toimii toiseenkin suuntaan: päätetään,
miltä silmukkavahvistuksen pitää näyttää, ja valitaan säädin, joka
muokkaa sen sellaiseksi. Menetelmä on nimeltään **silmukan muokkaus**
(loop shaping), ja sen perustyökalut ovat vaihejohto- ja
vaihejättökompensaattori.

## Millainen silmukkavahvistus on hyvä

Luvun 2 siirtofunktioista saadaan kolme vaatimusta:

- **Matalilla taajuuksilla $|L|$ suuri.** Silloin $S \approx 1/L$ on
  pieni: häiriöt vaimenevat ja asetusarvoa seurataan tarkasti.
  Integraattori tekee vahvistuksesta äärettömän nollataajuudella.
- **Korkeilla taajuuksilla $|L|$ pieni.** Silloin $T \approx L$ on
  pieni: mittauskohina ei pääse lähtöön eikä ohjaukseen, eivätkä
  mallintamattomat resonanssit ja viiveet horjuta piiriä.
- **Rajataajuuden ympärillä riittävästi vaihetta.** Tässä kahden
  edellisen välillä vaihevara ratkaisee vaimennuksen.

Vaatimukset kilpailevat keskenään, koska itseisarvo ja vaihe eivät ole
riippumattomia. Jos itseisarvo laskee jyrkkyydellä $1/\omega$, vaihe on
noin −90°; jyrkkyydellä $1/\omega^2$ se on noin −180°. Itseisarvo ei
siis voi pudota suuresta pieneksi mielivaltaisen nopeasti: rajataajuuden
kohdalla jyrkkyyden pitää olla lähellä $1/\omega$:aa, jotta vaihevaraa
jää.

Rajataajuus on samalla säädön nopeuden mitta. Suljetun silmukan
kaistanleveys on rajataajuuden luokkaa, ja nousuaika on karkeasti
$1{,}5/\omega_c$.

## Vaihejohto

Moottorin asemasäädöltä halutaan rajataajuus 60 rad/s. P-säädin, joka
tuottaa sen, jättää vaihevaraksi 21°, koska moottorin mekaaninen
aikavakio on jo kääntänyt vaihetta. **Vaihejohtokompensaattori**

$$C(s) = K\,\frac{\tau s + 1}{\alpha\tau s + 1}, \qquad \alpha < 1,$$

lisää vaihetta nollan $1/\tau$ ja navan $1/(\alpha\tau)$ välisellä
taajuusalueella. Suurin lisäys on taajuudella $1/(\tau\sqrt{\alpha})$,
ja sen suuruus riippuu vain $\alpha$:sta:

$$\sin\varphi_\text{max} = \frac{1-\alpha}{1+\alpha}.$$

Suunnittelu on kolme askelta: lasketaan, paljonko vaihetta
rajataajuudella puuttuu, valitaan $\alpha$ sen mukaan ja sijoitetaan
suurin vaihelisäys rajataajuudelle. Lopuksi $K$ asetetaan niin, että
silmukkavahvistus on rajataajuudella yksi.

```{.python tiedosto="esimerkit/08-lead.py" osa="lead"}
```

Säädin on nyt siirtofunktio eikä PID. Simulointia varten kirjastossa on
luokka, joka toteuttaa minkä tahansa rationaalisen säätimen
differenssiyhtälönä (diskretointiin palataan luvussa 12):

```{.python tiedosto="esimerkit/03-saatopiiri/saatopiiri.py" osa="kompensaattori"}
```

```{.tuloste tiedosto="esimerkit/08-lead.odotettu" asti="johto, w_c = 60"}
```

![Silmukkavahvistus P-säätimellä ja johtokompensaattorilla.
Rajataajuus on sama, mutta johto nostaa vaihetta sen ympärillä.
Hinta näkyy itseisarvossa: matalilla taajuuksilla vahvistus on
pienempi ja korkeilla suurempi.](kuvat/lead-bode.png){width=76%}

![Aseman askelvaste ja kuormitushäiriö hetkellä 0,5 s. Johto poistaa
värähtelyn, mutta kuormitushäiriöstä jää kummallakin pysyvä
poikkeama.](kuvat/lead-askel.png){width=74%}

Vaihevara nousi 21 asteesta 55:een ja ylitys putosi 55 %:sta 14:ään
nousuajan pysyessä samana. Taulukon kaksi viimeistä saraketta näyttävät
hinnan. Johto pienentää matalien taajuuksien vahvistusta, joten
kuormitushäiriöstä jäävä virhe kasvaa, ja se suurentaa korkeiden
taajuuksien vahvistusta, joten anturin kohina näkyy ohjauksessa
kaksinkertaisena. PID-säätimen suodatettu D-osa on sama asia toisin
kirjoitettuna: PD-säädin on vaihejohtokompensaattori.

## Kaistanleveyden hinta

Miksei rajataajuutta nosteta niin ylös kuin halutaan? Sama suunnittelu
neljällä rajataajuudella:

```{.python tiedosto="esimerkit/08-lead.py" osa="kaista"}
```

```{.tuloste tiedosto="esimerkit/08-lead.odotettu" alkaen="sama suunnittelu"}
```

Jokainen rajataajuuden kaksinkertaistus puolittaa nousuajan ja
pienentää häiriön vaikutuksen noin kolmasosaan. Ohjauksen kohina
kuitenkin viisinkertaistuu, koska tämän prosessin vahvistus putoaa
taajuuden toisessa potenssissa ja säätimen pitää korvata pudotus.
Rajataajuudella 240 rad/s yhden milliradiaanin anturikohina heiluttaa
jännitettä jo 0,4 voltin hajonnalla: moottori lämpenee ja vaihteisto
kuluu tekemättä hyödyllistä työtä.

Kohinan lisäksi kaistaa rajoittavat toimilaitteen kyllästys,
mallista puuttuvat mekaaniset resonanssit ja viiveet. Hyvä rajataajuus
on pienin, joka täyttää vaatimukset.

## Vaihejättö

Johto korjasi vaimennuksen mutta heikensi tarkkuutta. Tarkkuutta
parantaa **vaihejättökompensaattori**, joka nostaa vahvistusta vain
rajataajuuden alapuolella:

$$C(s) = \frac{s + z}{s + z/k}.$$

Matalilla taajuuksilla vahvistus on $k$-kertainen ja korkeilla yksi.
Nolla $z$ sijoitetaan noin dekadin päähän rajataajuuden alapuolelle,
jolloin kompensaattorin vaihejättö ehtii palautua ennen rajataajuutta.
Esimerkissä asemasäädön pitää seurata ramppia, jonka nopeus on 10 rad/s.
Luvun 4 mukaan seurantavirhe on $v/K_v$.

```{.python tiedosto="esimerkit/08-lag.py" osa="lag"}
```

```{.tuloste tiedosto="esimerkit/08-lag.odotettu"}
```

![Seurantavirhe rampissa. Kymmenkertainen vahvistus pienentää virheen
mutta saa piirin värähtelemään; jättökompensaattori saavuttaa saman
virheen rauhallisesti, joskin hitaasti.](kuvat/lag.png){width=74%}

Jättö kymmenkertaistaa nopeusvakion $K_v$ ja pienentää seurantavirheen
kymmenesosaan viiden asteen vaihevaralla. Pelkkä vahvistuksen nosto
antaisi saman tarkkuuden mutta veisi vaihevaran 17 asteeseen. Kuvassa
näkyy jätön heikkous: virhe asettuu lopulliseen arvoonsa hitaasti,
koska kompensaattorin matala nolla jää suljettuun silmukkaan hitaaksi
moodiksi.

PI-säädin on jättökompensaattori, jonka napa on viety origoon:
vahvistus nollataajuudella on ääretön eikä vain $k$-kertainen. Koko
PID on siis jättö ja johto peräkkäin. Kompensaattorimuotoilun etu on,
että navat ja nollat sijoitetaan suoraan Bode-kuvaajan perusteella.

## Käytännössä

- **Päätä ensin rajataajuus.** Se määrää nopeuden, kohinan ja
  toimilaitteen rasituksen. Muu suunnittelu on vaiheen ja matalien
  taajuuksien vahvistuksen korjaamista sen ympärillä.
- **Lisää vaihetta johdolla enintään noin 60°.** Suurempi lisäys vaatii
  hyvin pienen $\alpha$:n ja vahvistaa kohinaa kohtuuttomasti; silloin
  ongelma on väärin valittu rajataajuus.
- **Sijoita jätön tai integraalin nolla selvästi rajataajuuden
  alapuolelle.** Liian lähellä se syö vaihevaran, liian kaukana virhe
  korjautuu hitaasti.
- **Tarkista lopputulos aikatasossa:** ylitys, asettumisaika ja virhe.

## Itsearviointi

- Osaat kuvata, miltä hyvän silmukkavahvistuksen itseisarvo näyttää
  matalilla taajuuksilla, rajataajuudella ja korkeilla taajuuksilla.
- Osaat suunnitella vaihejohtokompensaattorin annetulle rajataajuudelle
  ja vaihevaralle.
- Osaat käyttää vaihejättöä pysyvän virheen pienentämiseen ja selittää
  sen yhteyden PI-säätimeen.
- Osaat perustella, miksi kaistanleveyden kasvattaminen lisää
  ohjauksen kohinaa.
