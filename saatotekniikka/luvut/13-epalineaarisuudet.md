# Epälineaarisuudet

Tähän asti prosessit ovat olleet lineaarisia: kaksinkertainen ohjaus
tuottaa kaksinkertaisen vasteen, ja säädin toimii samalla tavalla
kaikissa toimintapisteissä. Todelliset laitteet eivät ole. Venttiili
takertelee, rele on joko päällä tai pois, ja säiliön vaste riippuu
siitä, kuinka täynnä se on. Yleinen epälineaarinen säätöteoria on oma
alansa, mutta muutama epälineaarisuus on niin tavallinen, että ne pitää
tunnistaa ja osata käsitellä.

## Kaksipistesäätö ja hystereesi

Yksinkertaisin säädin on kytkin: lämmitys päälle, kun on liian kylmä,
ja pois, kun on liian kuuma. **Kaksipistesäädin** ei tarvitse viritystä
eikä tehonsäätöä, ja siksi se on jokaisessa silitysraudassa ja
lämminvesivaraajassa. Jotta kytkin ei rätisisi asetusarvon kohdalla,
päälle- ja poiskytkennän rajat erotetaan toisistaan **hystereesillä**.

```{.python tiedosto="esimerkit/13-termostaatti.py" osa="rele"}
```

```{.python tiedosto="esimerkit/13-termostaatti.py" osa="termostaatti"}
```

```{.tuloste tiedosto="esimerkit/13-termostaatti.odotettu" asti="5.0 °C"}
```

![Uunin kaksipistesäätö hystereesillä ±2 °C. Oikealla lähikuva:
lämpötila jatkaa nousuaan vielä pitkään sen jälkeen, kun teho on
katkaistu, koska prosessissa on viivettä ja kaksi
aikavakiota.](kuvat/termostaatti.png){width=100%}

Kaksipistesäätö ei koskaan asetu. Se päätyy **rajasykliin**, pysyvään
värähtelyyn, jonka amplitudin määräävät hystereesi ja prosessin
hitaus. Tulos on huonompi kuin hystereesistä voisi päätellä: ±0,5 asteen
hystereesillä lämpötila vaihtelee silti 13 astetta, koska viiveen ja
vastuksen lämpökapasiteetin takia lämpötila jatkaa matkaansa
kytkennän jälkeen. Hystereesin kaventaminen ei siksi auta loputtomiin;
se vain lisää kytkentöjä.

Kaksipistesäätö riittää, kun vaihtelu kelpaa ja toimilaite kestää
kytkennät. Kun ei kelpaa, sama rele voi toteuttaa portaattoman tehon
pulssinleveysmodulaatiolla: rele kytketään päälle osaksi kiinteää
jaksoa, ja PI-säädin määrää osuuden.

## Relekoe

Rajasyklillä on hyödyllinen käyttö. Luvun 5 rajakokeessa prosessi piti
viedä stabiilisuuden rajalle vahvistusta nostamalla. Rele tekee saman
hallitusti: se saa prosessin värähtelemään pienellä, ennalta valitulla
amplitudilla lähes samalla taajuudella, jolla vaihe on −180°. Kun releen
amplitudi on $d$ ja lähdön värähtelyn amplitudi $a$, kriittinen
vahvistus on likimain

$$K_u \approx \frac{4d}{\pi a}.$$

```{.python tiedosto="esimerkit/13-termostaatti.py" osa="relekoe"}
```

```{.tuloste tiedosto="esimerkit/13-termostaatti.odotettu" alkaen="relekoe"}
```

Taajuusvasteesta lasketut arvot olivat $K_u = 12{,}6$ ja $T_u = 59$ s.
Relekoe antaa ne kymmenen prosentin tarkkuudella yhdestä lyhyestä
kokeesta ilman mallia. Tähän perustuu useimpien teollisuussäätimien
automaattiviritys.

## Kuollut alue

Moottori ei lähde liikkeelle pienellä jännitteellä, koska lepokitka
pitää sen paikallaan. Venttiilin karan välys tekee saman: pieni
ohjauksen muutos ei liikuta mitään. Toimilaitteessa on **kuollut
alue**.

```{.python tiedosto="esimerkit/13-kuollut-alue.py" osa="kuollut"}
```

```{.tuloste tiedosto="esimerkit/13-kuollut-alue.odotettu"}
```

P-säädin pyytää 0,2 radiaanin virheellä 0,2 voltin jännitettä, mikä on
kuolleen alueen sisällä: moottori ei liiku lainkaan. Kompensointi, joka
lisää ohjaukseen kuolleen alueen levyisen hypyn, palauttaa suurimman
osan tarkkuudesta. PI-säädin poistaa virheen ilman tietoa alueen
leveydestä, koska integraali kasvaa, kunnes ohjaus riittää. Se kestää
kuitenkin hetken, ja jokainen suunnanvaihto vaatii integraalin
kulkemista alueen läpi.

Pahemmissa tapauksissa integraali ja epälineaarisuus synnyttävät
yhdessä rajasyklin. Jos lepokitka on liikekitkaa suurempi, integraali
kasvattaa ohjausta, kunnes laite nytkähtää liikkeelle ja ohi
tavoitteen, ja sama toistuu vastakkaiseen suuntaan. Venttiilissä ilmiö
tunnetaan takerteluna (stiction), ja se on teollisuuden säätöpiirien
yleisimpiä värähtelyn syitä. Sitä ei korjata virityksellä vaan
huoltamalla venttiili.

## Vahvistuksen aikataulutus

Kartion muotoisessa säiliössä nestepinnan ala kasvaa korkeuden neliössä.
Sama tulovirtauksen muutos nostaa pintaa pohjalla nopeasti ja ylhäällä
hitaasti: prosessin vahvistus ja aikavakio riippuvat toimintapisteestä.

```{.python tiedosto="esimerkit/13-aikataulutus.py" osa="sailio"}
```

Kiinteä viritys on oikea vain yhdessä pisteessä. **Vahvistuksen
aikataulutus** (gain scheduling) laskee virityksen uudelleen
toimintapisteen mukaan. Tässä lambda-viritys lasketaan jokaisella
näytteellä mitatusta pinnankorkeudesta:

```{.python tiedosto="esimerkit/13-aikataulutus.py" osa="koe"}
```

```{.tuloste tiedosto="esimerkit/13-aikataulutus.odotettu"}
```

![Viiden sentin asetusarvon nosto kolmella pinnankorkeudella.
Kiinteällä virityksellä vaste on pohjalla nopea ja ylhäällä hidas;
aikataulutettuna se on lähes sama kaikilla tasoilla.](kuvat/aikataulutus.png){width=100%}

Yhden metrin tasolle laskettu kiinteä viritys asettuu 0,4 metrin
tasolla 15 sekunnissa ja kahden metrin tasolla 158 sekunnissa.
Aikataulutettuna asettumisaika pysyy välillä 13–41 sekuntia. Säädin on
edelleen tavallinen PI; vain sen parametrit ovat taulukossa tai
kaavassa.

Aikataulutus on yleisin tapa säätää selvästi epälineaarista prosessia.
Sen edellytys on, että toimintapistettä kuvaava suure voidaan mitata ja
että se muuttuu hitaammin kuin säätöpiiri reagoi. Luvun 6 PID-luokassa
parametrin vaihto ei aiheuta hyppäystä, koska integraattori tallentaa
I-osan arvon eikä pelkkää erosuureen summaa.

Tunnetun epälineaarisuuden voi joskus poistaa kokonaan ajamalla
säätimen lähdön sen käänteisfunktion läpi, kuten kuolleen alueen
kompensoinnissa edellä.

## Käytännössä

- **Tee askelkoe useassa toimintapisteessä ja kumpaankin suuntaan.**
  Jos vahvistus tai aikavakio muuttuu yli kaksinkertaiseksi, kiinteä
  viritys on kompromissi ja aikataulutus kannattaa.
- **Viritä kiinteä säädin pisteessä, jossa prosessin vahvistus on
  suurin.** Siellä varat ovat pienimmät.
- **Jos piiri värähtelee tasaisella amplitudilla virityksestä
  riippumatta, epäile toimilaitetta.** Lineaarinen epästabiilisuus
  kasvaa; rajasykli pysyy samankokoisena.
- **Käytä kaksipistesäätöä, kun se riittää.** Se on halpa ja varma;
  mitoita hystereesi kytkentätiheyden mukaan.

## Itsearviointi

- Osaat selittää, miksi kaksipistesäätö päätyy rajasykliin ja mikä sen
  amplitudin määrää.
- Osaat kuvata relekokeen ja laskea siitä kriittisen vahvistuksen ja
  jakson.
- Osaat tunnistaa kuolleen alueen ja takertelun vaikutuksen
  säätöpiirissä.
- Osaat toteuttaa vahvistuksen aikataulutuksen ja kertoa, milloin se on
  perusteltu.
