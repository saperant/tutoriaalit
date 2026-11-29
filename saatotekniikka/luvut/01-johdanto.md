# Johdanto {.runko-johdanto}

Säätötekniikka on oppi siitä, miten laite saadaan pitämään jokin suure
halutussa arvossa, vaikka ympäristö muuttuu eikä laitetta tunneta
tarkasti. Uunin lämpötila, moottorin nopeus, säiliön pinnankorkeus,
hakkuriteholähteen lähtöjännite ja nelikopterin asento ovat kaikki
samaa ongelmaa: mitataan, verrataan tavoitteeseen ja korjataan. Tämä
tutoriaali käy läpi sen perustan, jolla suurin osa käytännön säätimistä
suunnitellaan ja toteutetaan: takaisinkytkennän, PID-säätimen,
stabiilisuusvarat, tilasäädön ja säätimen ohjelmoinnin.

## Ensimmäinen esimerkki: uunin lämpötila

Sähköuunia lämmitetään vastuksella, jonka tehoa ohjataan prosentteina.
Uuni on hidas: täysi vaikutus näkyy vasta minuuttien päästä. Tavoite on
nostaa lämpötila 150 °C ympäristön yläpuolelle ja pitää se siinä.

Yksinkertaisin ratkaisu on **avoin ohjaus**: lasketaan mallista,
millä teholla lämpötila asettuu tavoitteeseen, ja asetetaan se. Uunin
malli sanoo, että prosentti tehoa nostaa lämpötilaa kaksi astetta,
joten tehoksi asetetaan 75 %.

```{.python tiedosto="esimerkit/01-uuni.py" osa="avoin"}
```

**Takaisinkytketty säätö** käyttää mittausta. P-säädin asettaa tehon
suoraan verrannolliseksi siihen, kuinka paljon lämpötila on tavoitteen
alla. PI-säädin lisäksi kasvattaa tehoa niin kauan kuin eroa on jäljellä
(luku 4). Kokeessa kutakin kolmea ajetaan kolmessa tilanteessa: uuni on
mallin mukainen, uunin ovi avataan kesken ajon (häviö vastaa 10 %:n
tehoa) ja lämmitysvastus on 10 % mallia heikompi.

```{.python tiedosto="esimerkit/01-uuni.py" osa="kokeet"}
```

Tulosteessa on lämpötilan nousu kokeen lopussa:

```{.tuloste tiedosto="esimerkit/01-uuni.odotettu"}
```

![Uunin lämpötila, kun ovi avataan 20 minuutin kohdalla. Avoin ohjaus
ei huomaa häiriötä, P-säätö korjaa siitä osan ja PI-säätö palauttaa
lämpötilan tavoitteeseen.](kuvat/uuni-kolme.png){width=78%}

Avoin ohjaus toimii täsmälleen niin hyvin kuin malli pitää paikkansa:
häiriö ja mallivirhe siirtyvät lämpötilaan sellaisinaan. P-säätö
pienentää kummankin vaikutusta, mutta jää itse tavoitteen alle.
PI-säätö osuu tavoitteeseen kaikissa kolmessa tilanteessa, vaikka se ei
tiedä ovesta eikä vastuksen kunnosta mitään. Tämä on takaisinkytkennän
ydin: säädin ei tarvitse tarkkaa mallia eikä tietoa häiriöistä, koska
se näkee niiden vaikutuksen mittauksesta.

Takaisinkytkennällä on hintansa. Kuvan P- ja PI-käyrät heilahtavat
tavoitteen yli ennen asettumistaan, ja liian innokas säädin saa saman
uunin värähtelemään kasvavalla amplitudilla. Suurin osa tästä
tutoriaalista käsittelee sitä, miten säädöstä tehdään nopea ja tarkka
ilman, että se muuttuu epästabiiliksi.

## Esitiedot ja rajaus

Tutoriaali rakentuu kahden taidon päälle:

- *Differentiaaliyhtälöt ja Laplace-muunnos*: ensimmäisen ja toisen
  kertaluvun järjestelmät, tilaesitys, siirtofunktio, navat,
  askelvaste, Routhin–Hurwitzin kriteeri ja takaisinkytketyn
  järjestelmän karakteristinen yhtälö.
- *Signaalit ja järjestelmät*: lineaariset aikainvariantit
  järjestelmät, taajuusvaste, näytteistys ja z-muunnos.

Näitä ei kerrata. Kun tekstissä lasketaan napoja, piirretään
taajuusvasteita tai diskretoidaan, menetelmä oletetaan tunnetuksi ja
huomio on siinä, mitä tulos kertoo säätöpiiristä. Ohjelmointikielenä on
Python; taulukkolaskenta NumPyllä oletetaan tutuksi.

Rajaukset:

- **Mittaaminen** on oma taitonsa. Anturit, mittausepävarmuus,
  kohinan suodatus ja kalibrointi käsitellään taidossa
  *Mittaustekniikka*. Tässä mittaus on signaali, jossa on kohinaa ja
  joskus viivettä.
- **Säätimen laskenta-alusta** kuuluu taitoihin *Mikrokontrollerit ja
  bare-metal-ohjelmointi* ja *Reaaliaikakäyttöjärjestelmät*. Luku 12
  kertoo, mitä säädin alustalta vaatii, mutta ei opeta ajastimia eikä
  tehtävien ajoitusta.
- **Vahvistinpiirien stabiilisuus** (silmukkavahvistus
  operaatiovahvistimessa, jänniteregulaattorin kompensointi) on taidossa
  *Analogiaelektroniikka*. Käsitteet ovat samat kuin tässä, kohde eri.
- **Edistyneet menetelmät** jäävät maininnoiksi: malliprediktiivinen
  säätö, adaptiivinen säätö, epälineaarinen säätöteoria ja Kalmanin
  suodin. Luku 14 kertoo, mistä niitä kannattaa lähteä opiskelemaan.

## Rakenne ja esimerkkiprosessit

Sama pieni joukko prosesseja kulkee läpi koko tutoriaalin:

| Prosessi | Luonne | Missä |
|:---|:---|:---|
| Uunin lämpötila | hidas, viiveellinen | luvut 1–7, 9 ja 13 |
| Moottorin asema | nopea, integroiva | luvut 7, 8, 12 ja 13 |
| Käänteinen heiluri | epästabiili, neljä tilaa | luvut 10 ja 11 |
| Säiliön pinnankorkeus | epälineaarinen | luku 13 |

Luvut 2–3 esittelevät säätöpiirin käsitteet ja prosessimallit. Luvut
4–6 käsittelevät PID-säädintä: osat, viritys ja ne käytännön lisäykset,
joita ilman säädin ei toimi oikeassa laitteessa. Luvut 7–8 katsovat
säätöpiiriä taajuustasossa: stabiilisuusvarat ja kompensaattorit. Luku 9
esittelee rakenteet, joilla yhden silmukan rajoista päästään yli. Luvut
10–11 käsittelevät tilasäätöä ja havaitsijaa, luku 12 säätimen
toteutusta ohjelmana ja luku 13 tavallisimpia epälineaarisuuksia.

## Työkalut

Simulaatiot ja säätimet kirjoitetaan ensin itse NumPyllä ja SciPyllä,
jotta nähdään, mitä laskenta sisältää. Sen jälkeen samat laskut tehdään
`python-control`-kirjastolla (pip-paketti `control`, versio 0.10.2),
joka on alan vakiintunut avoin työkalu. Kirjasto tuo valmiina sen, mitä
tässä rakennetaan käsin: siirtofunktio-oliot, lohkojen kytkennät,
stabiilisuusvarat, napojen sijoittelun ja LQR-suunnittelun.

Luvussa 3 kirjoitetaan pieni simulointikirjasto `saatopiiri.py`, jota
myöhemmät esimerkit käyttävät. Säädin on siinä olio, jonka metodia
`askel` kutsutaan kerran näytevälissä – samalla tavalla kuin säädintä
kutsutaan mikrokontrollerin ajastinkeskeytyksessä. Luvun 6 PID-luokka
on siksi sellaisenaan mallina oikealle toteutukselle.

Jokainen esimerkki tulostaa tunnuslukuja, jotka testit tarkistavat, ja
kuvat piirretään samoista ajoista. Lukuja kannattaa kokeilla itse:
muuta viritystä, viivettä tai häiriötä ja katso, mitä tapahtuu.
