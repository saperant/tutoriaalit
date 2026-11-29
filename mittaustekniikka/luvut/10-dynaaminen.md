# Dynaaminen mittaus

Tähän asti mitattava suure on pysynyt paikallaan. Todelliset suureet
muuttuvat: uuni lämpenee, paine heilahtaa, kuorma lasketaan vaa'alle.
Anturi ja mittausketju eivät seuraa muutosta välittömästi, ja lukema on
aina hieman menneisyydessä. Jos mittaus tehdään liian aikaisin tai liian
harvoin, tulos on väärä, vaikka jokainen lohko olisi kalibroitu. Tässä
luvussa lasketaan, kuinka kauan asettumista pitää odottaa, kuinka
paljon muuttuvan suureen lukema jää jälkeen ja miten näytetaajuus ja
suodatus valitaan yhdessä.

## Aikavakio ja askelvaste

Useimmat anturit käyttäytyvät likimain *ensimmäisen kertaluvun
järjestelmän* tavoin: lähdön muutosnopeus on verrannollinen tulon ja
lähdön erotukseen. Lämpöanturissa tämä seuraa suoraan fysiikasta, sillä
lämpö virtaa anturiin sitä nopeammin, mitä suurempi lämpötilaero on.
Käyttäytymisen kuvaa yksi luku, *aikavakio* $\tau$. Sama yhtälö kuvaa
RC-piiriä taidossa *Elektroniikan perusteet ja SPICE*, ja sen ratkaisu
johdetaan taidossa *Differentiaaliyhtälöt ja Laplace-muunnos*.

```{.python tiedosto="esimerkit/10-aikavakio.py" osa="anturi"}
```

Kun tulo muuttuu askelmaisesti, lähtö lähestyy uutta arvoa
eksponentiaalisesti, ja jäljellä oleva virhe on
$e^{-t/\tau}$ kertaa askeleen suuruus. Esimerkin anturi on
suojaputkessa oleva lämpöanturi, jonka aikavakio on viisi sekuntia, ja
se siirretään 20 asteesta 100 asteeseen:

```{.python tiedosto="esimerkit/10-aikavakio.py" osa="askel"}
```

Tasaisesti muuttuvaa suuretta anturi seuraa vakioviiveellä. Kun uuni
lämpenee puoli astetta sekunnissa:

```{.python tiedosto="esimerkit/10-aikavakio.py" osa="ramppi"}
```

Jaksollisesti vaihtelevan suureen anturi vaimentaa ja viivästää sitä
enemmän, mitä nopeampaa vaihtelu on:

```{.python tiedosto="esimerkit/10-aikavakio.py" osa="taajuus"}
```

Aikavakio saadaan mitatusta askelvasteesta. Jäljellä olevan virheen
logaritmi on ajan suora, jonka kulmakerroin on $-1/\tau$:

```{.python tiedosto="esimerkit/10-aikavakio.py" osa="sovitus"}
```

```{.tuloste tiedosto="esimerkit/10-aikavakio.odotettu"}
```

![Vasemmalla anturin vaste askeleeseen: yhden aikavakion kuluttua
muutoksesta on tapahtunut 63 %. Oikealla ramppi: anturi seuraa
todellista lämpötilaa vakioviiveellä, ja virhe on aikavakio kertaa
muutosnopeus.](kuvat/dynaaminen.png){width=100%}

Askelvasteen luvut kannattaa muistaa. Yhden aikavakion kuluttua
muutoksesta puuttuu vielä 37 %, ja prosentin tarkkuuteen tarvitaan 4,6
ja promillen tarkkuuteen 6,9 aikavakiota. Viiden sekunnin anturilla
tämä tarkoittaa 23 ja 35 sekuntia. Kärsimätön mittaaja, joka lukee
tuloksen kymmenen sekunnin kohdalla, saa kymmenen astetta liian pienen
arvon ja pitää sitä hyvänä, koska lukema ei enää juuri liiku.

Rampissa anturi jää jälkeen määrän $\tau$ kertaa muutosnopeus, tässä
2,5 astetta, eikä virhe pienene odottamalla. Jos lämmitystä ohjataan
tämän anturin mukaan, todellinen lämpötila on aina edellä mitattua.
Kun aikavakio tunnetaan, viiveen voi korjata lisäämällä lukemaan
aikavakion ja muutosnopeuden tulon, mutta korjaus vahvistaa kohinaa,
koska muutosnopeus lasketaan erotuksena.

Taajuustasossa anturi on alipäästösuodin, jonka rajataajuus on
$1/(2\pi\tau)$, tässä 0,03 Hz eli noin 30 sekunnin jakso. Sitä
nopeammat vaihtelut vaimenevat: kymmenen sekunnin jaksolla heiluva
lämpötila näkyy lukemassa kolmasosan suuruisena. Anturi ei siis näytä
nopeiden vaihteluiden huippuja, ja sen antama keskiarvo on oikea vain,
jos vaihtelu on symmetristä.

Koko mittausketjun vaste on lohkojen vasteiden yhdistelmä. Hitain
lohko määrää, ja se on useimmiten anturi tai antialiasointisuodin.
Lämpöanturin aikavakio riippuu lisäksi asennuksesta: sama anturi on
virtaavassa vedessä kymmenen kertaa nopeampi kuin seisovassa ilmassa,
ja suojaputki voi moninkertaistaa aikavakion.

## Näytetaajuuden valinta

Näytetaajuudelle on kaksi vaatimusta, jotka menevät helposti sekaisin.
Ensimmäinen tulee mitattavasta suureesta: näytteitä pitää olla
riittävän tiheässä, jotta suureen muutokset näkyvät. Kun anturin
aikavakio on viisi sekuntia, sen lähdössä ei ole mitään sekuntia
nopeampaa, ja pari näytettä sekunnissa riittää hyvin. Toinen vaatimus
tulee häiriöistä: kaikki, mitä signaalissa on näytetaajuuden
puolikkaan yläpuolella, laskostuu mittauskaistalle. Hitaassa
mittauksessa jälkimmäinen on se, joka yllättää.

Esimerkissä tasajännitteeseen on summautunut 20 mV verkkohurinaa, ja
näytteitä otetaan kymmenen sekunnissa:

```{.python tiedosto="esimerkit/10-naytetaajuus.py" osa="nayte"}
```

```{.python tiedosto="esimerkit/10-naytetaajuus.py" osa="laskostuminen"}
```

```{.tuloste tiedosto="esimerkit/10-naytetaajuus.odotettu"}
```

![Verkkohurina 50,05 Hz näytteistettynä kymmenen kertaa sekunnissa.
Näytteet muodostavat hitaan, 20 sekunnin jaksoisen aallon, jota ei
erota todellisesta suureen vaihtelusta.](kuvat/laskostuminen.png){width=88%}

Kun verkon taajuus on täsmälleen 50 Hz, se on näytetaajuuden
viides monikerta, ja jokainen näyte osuu hurinan samaan vaiheeseen.
Hurina ei näy vaihteluna lainkaan vaan vakiovirheenä: lukema on
13 mV pielessä ja täysin vakaa. Virheen suuruus riippuu siitä, mihin
vaiheeseen näytteenotto sattuu, joten se vaihtuu käynnistyskerrasta
toiseen.

Verkon taajuus ei kuitenkaan ole tasan 50 Hz. Kun se on 50,05 Hz,
näytteenottohetki liukuu hurinan vaiheen yli hitaasti ja näytteissä
näkyy 0,05 hertsin aalto, jonka amplitudi on hurinan koko amplitudi.
Tulos näyttää siltä, että mitattava suure heilahtelee 20 sekunnin
jaksolla. Säätäjä yrittäisi korjata heilahtelua, jota ei ole.

Kolme alinta riviä näyttävät korjauksen. RC-suodin, jonka rajataajuus
on 1,6 Hz, vaimentaa hurinan kolmaskymmenesosaan. Jokaisen näytteen
integrointi 20 ms:n ajalta vaimentaa sen tuhannesosaan, kuten
edellisessä luvussa laskettiin. Yhdessä ne poistavat hurinan
käytännössä kokonaan. Suodatus pitää tehdä ennen näytteenottoa tai sen
aikana; laskostunutta häiriötä ei voi jälkikäteen erottaa signaalista,
koska se on samalla taajuudella.

Käytännön mitoitus etenee näin:

1. Arvioi, kuinka nopeita muutoksia mitattavassa suureessa on ja
   kuinka nopeasti anturi ne välittää.
2. Valitse näytetaajuus vähintään kymmenkertaiseksi suurimpaan
   kiinnostavaan taajuuteen nähden, jotta aaltomuoto näkyy näytteistä
   ilman rekonstruointia.
3. Mitoita antialiasointisuodin niin, että häiriöt näytetaajuuden
   puolikkaan yläpuolella vaimenevat alle halutun erottelukyvyn.
4. Tarkista, että suotimen asettumisaika sopii mittaustahtiin, erityisesti
   jos kanavia vuorotellaan.

Ylinäytteistys helpottaa kohtaa 3. Kun näytteitä otetaan paljon
tarvittua tiheämmin, analoginen suodin saa olla loiva, ja jyrkkä
suodatus tehdään digitaalisesti ennen näytemäärän harventamista.
Suotimien suunnittelu on taidon *Digitaalinen signaalinkäsittely*
aihe.

Näytteenoton pitää olla myös tasavälistä. Jos näytteenottohetki
heiluu, muuttuvan signaalin arvo heiluu sen mukana, ja virhe on
signaalin muutosnopeus kertaa ajoituksen heilunta. Siksi AD-muunnin
käynnistetään laitteistoajastimella eikä ohjelmasilmukasta; toteutus
on taidossa *Mikrokontrollerit ja bare-metal-ohjelmointi*.

## Käytännössä

- Selvitä anturin aikavakio asennettuna. Datalehden arvo on mitattu
  tietyissä oloissa, usein virtaavassa vedessä.
- Odota askeleen jälkeen vähintään viisi aikavakiota ennen lukemista,
  tai seuraa lukemaa ja hyväksy se vasta, kun muutos on alle sallitun
  rajan.
- Kun mittaat muuttuvaa suuretta, arvioi seurantavirhe tulona
  aikavakio kertaa muutosnopeus ja ota se budjettiin.
- Älä näytteistä ilman suodatusta. Hitainkin mittaus tarvitsee suotimen
  tai integroivan muuntimen häiriöitä vastaan.
- Epäile hitaita, säännöllisiä heilahteluja tuloksissa. Muuta
  näytetaajuutta hieman: jos heilahtelun jakso muuttuu, se on
  laskostunutta häiriötä.

## Itsearviointi

- Osaat laskea ensimmäisen kertaluvun anturin asettumisajan haluttuun
  tarkkuuteen.
- Osaat arvioida seurantavirheen, kun mitattava suure muuttuu tasaisesti,
  ja vaimennuksen, kun se vaihtelee jaksollisesti.
- Osaat määrittää aikavakion mitatusta askelvasteesta.
- Osaat selittää, miten verkkohurina voi näkyä hitaassa mittauksessa
  vakiovirheenä tai hitaana aaltona.
- Osaat valita näytetaajuuden ja suodatuksen yhdessä.
