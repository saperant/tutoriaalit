# Tilasäätö

PID-säädin näkee prosessista yhden mittauksen ja muodostaa siitä
ohjauksen. Jos prosessilla on monta tilaa, jotka kaikki vaikuttavat
siihen, mitä seuraavaksi tapahtuu, yksi mittaus on kapea ikkuna.
**Tilasäätö** käyttää ohjaukseen koko tilavektoria. Se on luonteva
tapa säätää järjestelmiä, joissa on useita kytkeytyneitä suureita, ja
ainoa tässä tutoriaalissa esitelty tapa, joka tekee epästabiilin
monitilaisen prosessin stabiloinnista suoraviivaista.

## Käänteinen heiluri vaunulla

Esimerkkiprosessi on säätötekniikan klassikko: vaunu liikkuu radalla,
ja sen päällä on nivelöity sauva, joka pitäisi pitää pystyssä vaunua
työntämällä. Tilassa on neljä suuretta: vaunun asema ja nopeus sekä
sauvan kulma pystysuorasta ja kulmanopeus. Pystyasento on tasapaino
mutta epästabiili (satulapiste taidon *Differentiaaliyhtälöt ja
Laplace-muunnos* luokittelussa).

Säädin suunnitellaan pystyasennon ympärillä linearisoidulle mallille
$\mathbf{x}' = A\mathbf{x} + BF$:

```{.python tiedosto="esimerkit/10-heiluri/heiluri.py" osa="lineaarinen"}
```

Säädin testataan kuitenkin epälineaarisella mallilla, jotta nähdään,
kestääkö linearisointi suuren alkupoikkeaman:

```{.python tiedosto="esimerkit/10-heiluri/heiluri.py" osa="malli"}
```

```{.python tiedosto="esimerkit/10-heiluri/heiluri.py" osa="simuloi"}
```

## Ohjattavuus

Ennen säätimen suunnittelua pitää tietää, voiko ohjauksella ylipäätään
vaikuttaa kaikkiin tiloihin. Järjestelmä on **ohjattava**, jos tila
voidaan viedä mistä tahansa mihin tahansa äärellisessä ajassa. Ehto on,
että ohjattavuusmatriisin

$$\mathcal{C} = \begin{bmatrix} B & AB & A^2B & \cdots & A^{n-1}B \end{bmatrix}$$

aste on tilojen määrä $n$.

```{.python tiedosto="esimerkit/10-heiluri/main.py" osa="ohjattavuus"}
```

```{.tuloste tiedosto="esimerkit/10-heiluri.odotettu" asti="aste"}
```

Avoimen järjestelmän navoista yksi on oikeassa puolitasossa: sauva
kaatuu aikavakiolla $1/6{,}77 \approx 0{,}15$ sekuntia. Kaksi napaa on
origossa, koska vaunun asema ei vaikuta mihinkään. Aste on neljä, joten
yhdellä voimalla voidaan hallita sekä vaunua että sauvaa.

Aste on kyllä–ei-tieto. Käytännössä kiinnostavampaa on, kuinka
*helposti* tila on ohjattavissa. Jos ohjattavuusmatriisi on lähes
singulaarinen (suuri ehtoluku, taito *Lineaarialgebra*), jonkin tilan
liikuttaminen vaatii valtavan ohjauksen, ja säädin on käytännössä
toteuttamaton, vaikka matematiikka sen sallii.

## Napojen sijoittelu

Tilasäädin on vahvistusvektori $K$:

$$F = -K\mathbf{x}, \qquad \mathbf{x}' = (A - BK)\,\mathbf{x}.$$

Suljetun silmukan navat ovat matriisin $A - BK$ ominaisarvot. Kun
järjestelmä on ohjattava, ne voidaan sijoittaa mihin tahansa:
valitaan navat, ja $K$ seuraa. Yhden ohjauksen järjestelmälle
ratkaisun antaa **Ackermannin kaava**, jossa haluttu karakteristinen
polynomi lasketaan matriisille $A$:

```{.python tiedosto="esimerkit/10-heiluri/main.py" osa="ackermann"}
```

```{.python tiedosto="esimerkit/10-heiluri/main.py" osa="koe"}
```

```{.tuloste tiedosto="esimerkit/10-heiluri.odotettu" alkaen="hidas"}
```

![Sauva on aluksi 0,2 radiaania (11°) vinossa. Säädin työntää vaunua
ensin kaatumissuuntaan saadakseen sen sauvan alle ja palauttaa sitten
vaunun lähtöpaikkaan.](kuvat/napasijoittelu.png){width=100%}

Navat päätyvät täsmälleen sinne, minne ne asetettiin, ja säädin
stabiloi myös epälineaarisen mallin. Vahvistukset ovat negatiivisia:
kun sauva kallistuu oikealle, vaunua työnnetään oikealle. Tulos näyttää
myös menetelmän ongelman. Navat saa valita vapaasti, mutta mikään ei
kerro, mitkä navat ovat hyviä. Nopeammat navat lyhentävät asettumisen
kahdesta sekunnista yhteen, mutta voiman huippu nelinkertaistuu.
Napojen ja ohjauksen suuruuden yhteys ei näy valinnasta itsestään.

## LQR: optimaalinen tilasäätö

**LQR** (linear quadratic regulator) kääntää kysymyksen toisin päin.
Navoista ei päätetä suoraan, vaan kerrotaan, mikä on tärkeää:
minimoidaan kustannus

$$J = \int_0^\infty \bigl(\mathbf{x}^\mathsf{T} Q\,\mathbf{x} + r F^2\bigr)\,dt,$$

missä $Q$ painottaa tilojen poikkeamia ja $r$ ohjauksen käyttöä.
Ratkaisu on tilatakaisinkytkentä $K = r^{-1}B^\mathsf{T}P$, missä $P$
on **Riccatin yhtälön**

$$A^\mathsf{T}P + PA - PB\,r^{-1}B^\mathsf{T}P + Q = 0$$

ratkaisu. Yhtälön ratkaisee SciPyn valmis funktio:

```{.python tiedosto="esimerkit/10-lqr.py" osa="lqr"}
```

```{.python tiedosto="esimerkit/10-lqr.py" osa="koe"}
```

```{.tuloste tiedosto="esimerkit/10-lqr.odotettu"}
```

![LQR-säätimen vaste neljällä ohjauksen painolla. Pieni paino sallii
suuren voiman ja nopean palautuksen, suuri paino säästää
voimaa.](kuvat/lqr.png){width=100%}

Paino $r$ on yksi nuppi, jolla nopeus ja ohjauksen suuruus vaihdetaan
toisiinsa: kun paino pudotetaan kymmenestä sadasosaan, asettuminen
nopeutuu kolminkertaiseksi ja voima seitsenkertaistuu. Navat seuraavat painoista, ja
menetelmä jakaa ohjauksen tilojen kesken järkevästi ilman, että jokaista
napaa tarvitsee miettiä erikseen.

Painojen lähtöarvoiksi sopii sääntö, jossa kukin paino on yksi jaettuna
suurimman sallitun poikkeaman neliöllä: jos asema saa heittää 0,3 m,
kulma 0,1 rad ja voimaa on käytössä 3 N, painot ovat suunnilleen
$1/0{,}3^2 \approx 10$, $1/0{,}1^2 = 100$ ja $1/3^2 \approx 0{,}1$. Siitä
eteenpäin painoja säädetään simuloimalla. LQR-säätimellä on lisäksi
taattu kestävyys: kun koko tila mitataan, vaihevara on vähintään 60°.
Takuu ei kuitenkaan säily, kun tila pitää estimoida (luku 11).

## Asetusarvo ja integraali

Tilasäädin vie tilan nollaan. Jos vaunun halutaan siirtyvän uuteen
paikkaan, takaisinkytkentä lasketaan poikkeamasta tavoitetilaan. Pelkkä
tilasäätö on kuitenkin P-säätimen kaltainen: vakiohäiriö jättää pysyvän
virheen. Korjaus on sama kuin PID:ssä. Tilaan lisätään asemavirheen
integraali, ja säädin suunnitellaan laajennetulle järjestelmälle:

```{.python tiedosto="esimerkit/10-integraali.py" osa="laajennus"}
```

```{.python tiedosto="esimerkit/10-integraali.py" osa="ohjaimet"}
```

```{.tuloste tiedosto="esimerkit/10-integraali.odotettu"}
```

![Vaunu siirretään puoli metriä, kun sitä vetää yhden newtonin
vakiovoima. Ilman integraalia vaunu jää 10 senttiä vajaaksi. Vaunu
lähtee aluksi väärään suuntaan, koska sauva pitää ensin kallistaa
menosuuntaan.](kuvat/integraali.png){width=74%}

Ilman integraalia vaunu pysähtyy kohtaan 0,4 m, jossa takaisinkytkennän
voima kumoaa häiriön: virhe on häiriö jaettuna aseman vahvistuksella,
$1/10 = 0{,}1$ m. Integraalin kanssa vaunu päätyy tavoitteeseen.
Kuvassa näkyy myös prosessin luonne: vaunu liikkuu ensin taaksepäin.
Käänteisellä heilurilla on oikean puolitason nolla, joka luvun 7 mukaan
rajoittaa sitä, kuinka nopeaksi asemasäädön voi tehdä.

## Sama python-controlilla

```{.python tiedosto="esimerkit/10-control.py" osa="control"}
```

```{.tuloste tiedosto="esimerkit/10-control.odotettu"}
```

Vahvistukset ovat samat kuin Ackermannin kaavalla ja omalla
Riccati-ratkaisulla lasketut. Korkean kertaluvun järjestelmissä
kirjaston `place` on Ackermannin kaavaa parempi valinta, koska kaavan
matriisipotenssit ovat numeerisesti herkkiä.

## Käytännössä

- **Käytä tilasäätöä, kun tiloja on useita ja ne kytkeytyvät.** Yhden
  suureen hitaaseen prosessiin PID on yksinkertaisempi ja yhtä hyvä.
- **Suosi LQR:ää napojen sijoittelun sijaan.** Painot ovat helpompia
  perustella kuin navat, ja tulos käyttää ohjausta tasapainoisemmin.
- **Simuloi epälineaarisella mallilla ja ohjauksen rajoilla.**
  Linearisoitu suunnittelu pätee vain tasapainon lähellä; kokeile,
  kuinka suuri poikkeama vielä palautuu.
- **Lisää integraali suureelle, jonka pitää osua tarkasti.** Muista
  anti-windup myös tilasäätimen integraattorille.
- **Tarkista ohjattavuuden lisäksi ohjauksen suuruus.** Säädin, joka
  vaatii kymmenkertaisen voiman toimilaitteeseen nähden, ei toimi,
  vaikka navat olisivat kohdallaan.

## Itsearviointi

- Osaat tarkistaa järjestelmän ohjattavuuden ja kertoa, mitä tulos
  tarkoittaa käytännössä.
- Osaat laskea tilatakaisinkytkennän vahvistuksen napojen sijoittelulla
  ja LQR-menetelmällä.
- Osaat valita LQR:n painot ja selittää, miten ne vaikuttavat
  nopeuteen ja ohjauksen suuruuteen.
- Osaat lisätä tilasäätimeen integraalin pysyvän virheen poistamiseksi.
