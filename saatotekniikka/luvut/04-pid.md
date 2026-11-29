# PID-säädin

PID-säädin on säätötekniikan yleistyökalu: valtaosa teollisuuden
säätöpiireistä ja suuri osa sulautettujen laitteiden säätimistä on
PID-säätimiä tai sen osia. Syy ei ole se, että se olisi paras
mahdollinen, vaan se, että kolme termiä kattavat sen, mitä säätimeltä
useimmiten tarvitaan, ja jokaisella on selvä tulkinta: nykyhetki,
menneisyys ja tulevaisuus.

## Kolme osaa

$$u(t) = K_p \left( e(t) + \frac{1}{T_i} \int_0^t e(\tau)\,d\tau
       + T_d \frac{de}{dt} \right)$$

- **P-osa** reagoi erosuureen nykyiseen arvoon. Vahvistus $K_p$ kertoo,
  kuinka voimakkaasti.
- **I-osa** reagoi erosuureen kertymään. **Integrointiaika** $T_i$ on
  aika, jossa I-osa kasvaa yhtä suureksi kuin P-osa, jos erosuure pysyy
  vakiona. Pieni $T_i$ on voimakas integrointi.
- **D-osa** reagoi erosuureen muutosnopeuteen. **Derivointiaika** $T_d$
  kertoo, kuinka pitkälle eteenpäin säädin ennustaa: P- ja D-osa
  yhdessä ovat $K_p\,e(t + T_d)$ suoraviivaisesti ennustettuna.

Siirtofunktiona $C(s) = K_p\,(1 + 1/(T_i s) + T_d s)$. Ohjelmana säädin
on muutama rivi: integraali on summa ja derivaatta erotus.

```{.python tiedosto="esimerkit/03-saatopiiri/saatopiiri.py" osa="pid"}
```

Tämä on **oppikirjan PID**. Se riittää tämän ja seuraavan luvun
kokeisiin, mutta oikeassa laitteessa siinä on neljä vikaa, jotka
korjataan luvussa 6.

Kirjallisuudessa ja laitteissa on kaksi muutakin kirjoitustapaa.
**Rinnakkaismuodossa** $u = K_p e + K_i \int e\,dt + K_d\,de/dt$
kertoimet ovat $K_i = K_p/T_i$ ja $K_d = K_p T_d$. Vanhemmissa
teollisuussäätimissä on **sarjamuoto**, jossa I- ja D-osa vaikuttavat
toisiinsa. Kun siirrät viritystä laitteesta tai kirjasta toiseen,
tarkista muoto ja yksiköt: integrointiaika voi olla sekunteina tai
minuutteina, ja vahvistuksen tilalla voi olla **suhdealue**
$100\,\%/K_p$.

## Askelvasteen tunnusluvut

Säädön laatu tiivistetään muutamaan lukuun, jotka luetaan asetusarvon
askeleen vasteesta:

- **Nousuaika**: aika, jossa lähtö nousee 10 %:sta 90 %:iin muutoksesta.
- **Ylitys**: kuinka paljon lähtö käy loppuarvonsa yli, prosentteina
  muutoksesta.
- **Asettumisaika**: hetki, jonka jälkeen lähtö pysyy 2 %:n kaistassa
  loppuarvon ympärillä.
- **Pysyvä virhe**: asetusarvon ja loppuarvon ero.

Häiriön kompensointia mitataan erosuureen itseisarvon integraalilla
(IAE) häiriön jälkeen: pieni luku tarkoittaa, että poikkeama oli pieni
ja lyhyt.

```{.python tiedosto="esimerkit/03-saatopiiri/saatopiiri.py" osa="tunnusluvut"}
```

## Osien vaikutus

Kokeessa uunin asetusarvoa nostetaan 10 astetta, ja 1 200 sekunnin
kohdalla ovi avataan. Säädintä kasvatetaan osa kerrallaan:

```{.python tiedosto="esimerkit/04-pid-osat.py" osa="koe"}
```

```{.tuloste tiedosto="esimerkit/04-pid-osat.odotettu"}
```

![Vasemmalla P-säätö kolmella vahvistuksella: suurempi vahvistus
pienentää pysyvää virhettä mutta lisää värähtelyä. Oikealla I-osa
poistaa pysyvän virheen ja D-osa vaimentaa värähtelyn, jolloin
vahvistusta voi nostaa.](kuvat/pid-osat.png){width=100%}

**P-säätö** jättää pysyvän virheen. Lähtö asettuu arvoon, jossa
erosuure kerrottuna vahvistuksella tuottaa juuri tarvittavan ohjauksen:
$e = r/(1 + K K_p)$. Vahvistuksen kasvattaminen pienentää virhettä
(2,0 → 0,9 → 0,5 astetta), mutta ylitys kasvaa 17 %:sta 86 %:iin.
Virhettä ei saa nollaan vahvistuksella, koska stabiilisuus loppuu
ennen.

**I-osa** poistaa pysyvän virheen kokonaan. Niin kauan kuin erosuure
ei ole nolla, integraali muuttuu ja ohjaus sen mukana; tasapaino on
mahdollinen vain, kun erosuure on nolla. Häiriön jälkeinen virheen
integraali putoaa kymmenesosaan. Hinta on lisää vaihejättöä: liian
lyhyt integrointiaika ($T_i = 30$ s) tekee vasteesta huonosti
vaimennetun.

**D-osa** vaimentaa. Kun lähtö lähestyy asetusarvoa nopeasti, erosuureen
derivaatta on negatiivinen ja D-osa jarruttaa jo ennen kuin asetusarvo
ylittyy. Vaimennuksen ansiosta vahvistusta voi nostaa ja integrointia
nopeuttaa: PID-säädin on taulukon nopein, ja häiriön vaikutus on
viidesosa PI-säätimen vastaavasta. D-osa on kuitenkin osista hankalin,
koska derivointi vahvistaa mittauskohinaa (luku 6). Monessa prosessissa
se jätetään pois, ja PI on yleisin säädin.

## Pysyvä virhe ja järjestelmän tyyppi

Pysyvän virheen voi päätellä laskematta vastetta. Ratkaisevaa on
silmukassa olevien integraattorien määrä, jota kutsutaan järjestelmän
**tyypiksi**. Loppuarvolauseesta seuraa:

| Tyyppi | Askel | Ramppi (kulmakerroin $v$) |
|:---|:---|:---|
| 0 (ei integraattoria) | $1/(1 + L(0))$ | kasvaa rajatta |
| 1 (yksi integraattori) | 0 | $v/K_v$, missä $K_v = \lim_{s\to 0} sL(s)$ |
| 2 (kaksi integraattoria) | 0 | 0 |

Integraattori voi olla säätimessä tai prosessissa. Asetusarvon
seurannan kannalta paikalla ei ole väliä, mutta kuormitushäiriön
kannalta on: vakiohäiriö poistuu vain, jos integraattori on **ennen**
häiriön tulokohtaa eli säätimessä.

```{.python tiedosto="esimerkit/04-tyyppi.py" osa="virhe"}
```

```{.tuloste tiedosto="esimerkit/04-tyyppi.odotettu"}
```

Uuni P-säätimellä on tyyppiä 0: askeleesta jää virhe $1/(1+4) = 0{,}2$,
ja ramppia se ei pysty seuraamaan. PI-säädin nostaa tyypin yhteen:
askelvirhe häviää ja ramppivirhe on $T_i/(K K_p) = 25$. Moottorin
asemasäätö on tyyppiä 1 jo P-säätimellä, koska prosessi integroi.
Asetusarvon askeleesta ei jää virhettä, mutta yhden voltin
kuormitushäiriö siirtää asemaa pysyvästi yhden radiaanin: prosessin
integraattori on häiriön jälkeen eikä auta. Vasta säätimen I-osa
poistaa virheen.

## Käytännössä

- **Aloita PI-säätimestä.** Se riittää useimpiin prosesseihin. Lisää
  D-osa vasta, kun vaimennus ei muuten riitä ja mittaus on siisti.
- **Käytä I-osaa aina, kun pysyvä virhe ei kelpaa.** Poikkeus on
  integroiva prosessi, jossa asetusarvon seuranta onnistuu ilmankin –
  mutta kuormitushäiriöt eivät.
- **Tarkista säätimen muoto ja yksiköt** ennen kuin kopioit
  viritysarvoja. $K_i$ ja $T_i$ ovat eri asia, ja väärä tulkinta voi
  olla satakertainen virhe.
- **Arvioi vaste tunnusluvuilla, ei silmämääräisesti.** Sama ylitys
  näyttää eri mittakaavoissa eri kokoiselta; luku ei.

## Itsearviointi

- Osaat selittää P-, I- ja D-osan tehtävän ja sen, mitä kunkin
  parametrin kasvattaminen tekee vasteelle.
- Osaat lukea askelvasteesta nousuajan, ylityksen, asettumisajan ja
  pysyvän virheen.
- Osaat päätellä silmukan integraattoreista, jääkö askeleesta, rampista
  tai kuormitushäiriöstä pysyvä virhe.
- Osaat muuntaa viritysarvot muotojen ($K_p$, $T_i$, $T_d$) ja
  ($K_p$, $K_i$, $K_d$) välillä.
