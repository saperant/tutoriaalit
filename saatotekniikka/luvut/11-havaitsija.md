# Havaitsija

Tilasäädin tarvitsee koko tilan, mutta anturit mittaavat siitä yleensä
vain osan. Heilurissa on anturi vaunun asemalle ja sauvan kulmalle;
nopeuksia ei mitata. **Havaitsija** laskee puuttuvat tilat: se on
prosessin malli, joka pyörii säätimen sisällä rinnan todellisen
prosessin kanssa ja jota mittaukset korjaavat jatkuvasti.

## Havaittavuus

Tila voidaan päätellä mittauksista vain, jos jokainen tila jättää
niihin jäljen. Järjestelmä on **havaittava**, jos alkutila voidaan
määrittää lähdön ja ohjauksen historiasta. Ehto on ohjattavuuden
peilikuva: havaittavuusmatriisin, jonka riveinä ovat $C$, $CA$, …,
$CA^{n-1}$, asteen pitää olla $n$.

```{.python tiedosto="esimerkit/11-havaitsija.py" osa="havaittavuus"}
```

```{.tuloste tiedosto="esimerkit/11-havaitsija.odotettu" asti="havaittavuus"}
```

Tulos kertoo jotain anturien valinnasta. Pelkkä vaunun asema riittäisi
periaatteessa, koska sauvan liike näkyy vaunun liikkeessä. Pelkkä
kulma ei riitä: vaunun asema ja nopeus eivät vaikuta sauvaan, joten
niitä ei voi päätellä kulmasta. Kuten ohjattavuudessa, aste on vasta
alaraja. Tila, joka näkyy mittauksessa heikosti, on käytännössä
kohinan peitossa.

## Luenbergerin havaitsija

Jos malli olisi täydellinen ja alkutila tunnettu, tilan saisi
simuloimalla mallia samalla ohjauksella kuin prosessia. Kumpikaan
oletus ei päde, joten simulaatiota korjataan: mallin ennustamaa
mittausta verrataan todelliseen, ja erotus viedään takaisin malliin
vahvistuksella $L$:

$$\hat{\mathbf{x}}' = A\hat{\mathbf{x}} + BF
  + L\,(\mathbf{y} - C\hat{\mathbf{x}}).$$

Estimointivirhe $\mathbf{e} = \mathbf{x} - \hat{\mathbf{x}}$ noudattaa
yhtälöä $\mathbf{e}' = (A - LC)\,\mathbf{e}$. Virhe siis häviää
nopeudella, jonka matriisin $A - LC$ ominaisarvot määräävät, ja ne
valitaan vahvistuksella $L$ samaan tapaan kuin säätimen navat
vahvistuksella $K$. Koska $A - LC$:n ja sen transpoosin
$A^\mathsf{T} - C^\mathsf{T}L^\mathsf{T}$ ominaisarvot ovat samat,
havaitsijan vahvistus saadaan napojen sijoittelulla parille
$(A^\mathsf{T}, C^\mathsf{T})$. Tätä kutsutaan **duaalisuudeksi**.

```{.python tiedosto="esimerkit/11-havaitsija.py" osa="suunnittelu"}
```

Havaitsija on säätimen sisällä muutama rivi: mallin askel ja korjaus.

```{.python tiedosto="esimerkit/11-havaitsija.py" osa="havaitsija"}
```

Säädin käyttää estimaattia kuin se olisi todellinen tila:

```{.python tiedosto="esimerkit/11-havaitsija.py" osa="koe"}
```

## Erotusperiaate

Säädin suunniteltiin olettaen, että tila tunnetaan, ja havaitsija
välittämättä siitä, mihin estimaattia käytetään. Onko yhdistelmä
stabiili? Lineaarisille järjestelmille vastaus on yksiselitteinen:
koko järjestelmän navat ovat säätimen navat ja havaitsijan navat
sellaisinaan.

```{.python tiedosto="esimerkit/11-havaitsija.py" osa="erotus"}
```

```{.tuloste tiedosto="esimerkit/11-havaitsija.odotettu" rivit="2-3"}
```

Tämä **erotusperiaate** on tilasäädön käytännöllisin tulos: säädin ja
havaitsija voidaan suunnitella erikseen. Periaate takaa stabiilisuuden
ja navat, mutta ei sitä, että vaste tai varat olisivat samat kuin
täydellä tilan mittauksella.

## Kuinka nopea havaitsijan pitää olla

Havaitsijan navat valitaan säätimen napoja nopeammiksi, jotta
estimointivirhe ehtii hävitä ennen kuin se vaikuttaa säätöön.
Tavallinen ohje on 2–6-kertainen nopeus. Nopeudella on kuitenkin
hinta, joka näkyy, kun mittauksiin lisätään kohina:

```{.python tiedosto="esimerkit/11-havaitsija.py" osa="kohina"}
```

```{.tuloste tiedosto="esimerkit/11-havaitsija.odotettu" rivit="4-"}
```

![Vasemmalla sauvan kulmanopeus ja sen estimaatit, kun havaitsija
aloittaa nollasta. Oikealla ohjausvoima tasapainossa, kun mittauksissa
on kohinaa: nopea havaitsija päästää kohinan
ohjaukseen.](kuvat/havaitsija.png){width=100%}

Kumpikin havaitsija stabiloi heilurin, vaikka estimaatti lähtee
nollasta ja sauva on vinossa. Nopea havaitsija löytää oikean tilan
sekunnin kymmenyksissä, mutta sen alkuvirhe näkyy suurena voimapiikkinä
ja mittauskohina kolminkertaisena ohjauksessa. Hidas havaitsija
suodattaa kohinan mutta luottaa pidempään malliin.

Havaitsijan vahvistus on siis painotus mallin ja mittauksen välillä.
Suuri $L$ uskoo mittausta: virheet korjautuvat nopeasti, mutta kohina
tulee mukana. Pieni $L$ uskoo mallia: estimaatti on sileä, mutta
mallivirhe ja häiriöt korjautuvat hitaasti. **Kalmanin suodin** on
havaitsija, jonka vahvistus lasketaan tästä painotuksesta
optimaalisesti, kun mittauskohinan ja prosessiin vaikuttavien
häiriöiden varianssit tunnetaan. Rakenne on täsmälleen sama kuin
edellä; vain $L$:n valinta muuttuu. Sen johtaminen vaatii
todennäköisyyslaskentaa (taito *Todennäköisyys ja tilastot*) eikä kuulu
tähän tutoriaaliin. LQR-säädin ja Kalmanin suodin yhdessä tunnetaan
nimellä LQG.

Havaitsija ei ole ainoa tapa saada nopeus asemasta. Yksinkertaisin on
derivoida mittaus ja suodattaa tulos, kuten PID:n D-osassa. Havaitsijan
etu on, että se käyttää myös tietoa ohjauksesta: se tietää, mihin
suuntaan tila on menossa, ennen kuin mittaus sen näyttää.

## Käytännössä

- **Tarkista havaittavuus ennen anturien valintaa.** Jos tila ei näy
  missään mittauksessa, mikään havaitsija ei löydä sitä.
- **Aloita havaitsijan navoista, jotka ovat 3–4 kertaa säätimen napoja
  nopeammat,** ja hidasta, jos ohjaus on kohinainen.
- **Syötä havaitsijalle todellinen, rajattu ohjaus.** Jos toimilaite
  kyllästyy ja havaitsija saa rajaamattoman arvon, estimaatti karkaa –
  tämä on havaitsijan windup.
- **Tarkista varat estimaattiin perustuvalle säätimelle.** LQR:n
  takuut eivät päde havaitsijan kanssa; laske silmukkavahvistus ja varat
  kuten luvussa 7.
- **Testaa mallivirheellä.** Havaitsija nojaa malliin enemmän kuin
  PID. Simuloi prosessilla, jonka parametrit poikkeavat suunnittelumallista.

## Itsearviointi

- Osaat tarkistaa havaittavuuden ja päätellä, mitkä mittaukset
  riittävät tilan estimointiin.
- Osaat kirjoittaa Luenbergerin havaitsijan yhtälön ja laskea sen
  vahvistuksen napojen sijoittelulla.
- Osaat selittää erotusperiaatteen ja sen rajat.
- Osaat perustella havaitsijan nopeuden valinnan kohinan ja mallivirheen
  avulla ja kertoa, mihin Kalmanin suodin tässä liittyy.
