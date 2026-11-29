# Konvoluutioverkot

Täysin kytketty kerros käsittelee kuvaa 64 erillisenä lukuna. Se ei
tiedä, mitkä pikselit ovat vierekkäin, ja reunan tunnistaminen kuvan
vasemmassa yläkulmassa on sille eri tehtävä kuin saman reunan
tunnistaminen oikeassa alakulmassa. **Konvoluutiokerros** rakentaa
kuvan rakenteen malliin kahdella periaatteella: neuroni näkee vain
pienen alueen (paikallisuus), ja sama neuroni lasketaan kuvan
jokaisessa kohdassa (painojen jakaminen).

## Konvoluutio

Konvoluutiossa pieni painotaulukko, **suodin** (engl. filter, kernel),
liukuu kuvan yli. Jokaisessa kohdassa lasketaan suotimen ja sen alle
jäävän kuvan osan pistetulo:

$$S_{ij} = \sum_{u=0}^{k-1} \sum_{v=0}^{k-1} K_{uv} \, X_{i+u,\,j+v} .$$

Tulos $S$ on **piirrekartta**: se kertoo, missä kohdissa kuvaa
suotimen kuvio esiintyy. (Tarkasti ottaen operaatio on
ristikorrelaatio: suodinta ei käännetä ympäri. Suotimien käyttö
kuvankäsittelyssä kuuluu taitoon *Konenäkö (OpenCV)*.)

```{.python tiedosto="esimerkit/08-konvoluutio.py" osa="konvoluutio"}
```

Kokeillaan suodinta, joka vähentää vasemman sarakkeen oikeasta. Se
antaa suuren arvon kohdissa, joissa kuva kirkastuu vasemmalta
oikealle:

```{.python tiedosto="esimerkit/08-konvoluutio.py" osa="ajo"}
```

```{.tuloste tiedosto="esimerkit/08-konvoluutio.odotettu"}
```

Piirrekartta on nollasta poikkeava vain reunan kohdalla, ja arvo on
sitä suurempi, mitä pidemmälti reuna osuu suotimen alle. Viimeinen rivi
toteaa konvoluution tärkeimmän ominaisuuden: kun kuvaa siirretään,
piirrekartta siirtyy saman verran. Kerros on **siirtoekvivariantti**.
Piirre tunnistetaan samalla tavalla riippumatta siitä, missä kohdassa
kuvaa se on.

## Painojen jakaminen

Koska sama suodin lasketaan jokaisessa kohdassa, parametrien määrä ei
riipu kuvan koosta. Tulosteen lopussa on vertailu: täysin kytketty
kerros, joka tuottaisi samankokoisen ulostulon, tarvitsisi yli
kaksisataa kertaa enemmän parametreja. Vähemmän parametreja
tarkoittaa vähemmän ylisovitusta, ja jokainen suodin saa opetussignaalia
kuvan jokaisesta kohdasta.

Yleisessä kerroksessa syötteellä on $C$ **kanavaa** (värikuvassa
kolme, verkon sisällä edellisen kerroksen suotimien määrä) ja
suotimia on $F$. Jokainen suodin on $C \times k \times k$ -taulukko,
joka summaa kaikkien kanavien yli, ja kerroksen ulostulossa on $F$
piirrekarttaa. Kaksi lisävalintaa määrää ulostulon koon:

- **Täyte** (engl. padding) lisää kuvan reunoille nollia, jotta
  ulostulo ei pienene.
- **Askel** (engl. stride) siirtää suodinta useamman pikselin
  kerrallaan, jolloin ulostulo pienenee.

Sivun pituudella $H$, täytteellä $p$ ja askeleella $s$ ulostulon sivu
on $\lfloor (H + 2p - k)/s \rfloor + 1$. Tämän tutoriaalin
toteutuksessa täytettä ei ole ja askel on yksi: 8 × 8 -kuva ja 3 × 3
-suodin antavat 6 × 6 -kartan.

## Poolaus ja vastaanottokenttä

**Poolaus** pienentää piirrekarttaa korvaamalla jokaisen pienen lohkon
yhdellä luvulla, tavallisesti suurimmalla arvolla. Edellä tulosteen
4 × 5 -kartasta jäi 2 × 2 -lohkojen maksimit.

Maksimipoolaus säilyttää tiedon siitä, että piirre löytyi, ja
unohtaa tarkan paikan lohkon sisällä. Verkosta tulee hieman tunteeton
pienille siirroille, ja seuraava kerros saa neljä kertaa vähemmän
laskettavaa.

Neuronin **vastaanottokenttä** on se alue alkuperäisestä kuvasta, joka
vaikuttaa sen arvoon. Yhden 3 × 3 -konvoluution jälkeen se on 3 × 3.
Toinen 3 × 3 -kerros näkee kolme vierekkäistä ensimmäisen kerroksen
neuronia, joiden kentät yhdessä kattavat 5 × 5 pikseliä. Poolaus 2 × 2
kaksinkertaistaa sen jälkeen jokaisen askeleen vaikutuksen. Näin syvä
verkko yhdistää pienistä suotimista suuria alueita: ensimmäiset
kerrokset näkevät reunoja, myöhemmät kokonaisia muotoja.

## Taaksepäin kulku

Kirjaston konvoluutio käsittelee koko erän ja kaikki kanavat kerralla.
Eteenpäin kulku poimii kuvasta kaikki ikkunat ja laskee pistetulot
yhdellä tensoritulolla:

```{.python tiedosto="esimerkit/04-pienverkko/pienverkko.py" osa="konvoluutio"}
```

Derivaatat seuraavat luvun 3 periaatteesta. Suotimen paino vaikuttaa
jokaiseen ulostulon kohtaan, joten sen derivaatta on summa kaikkien
kohtien yli: ikkunan arvo kertaa kohdan derivaatta. Kuvan pikseli
vaikuttaa jokaiseen ikkunaan, joka peittää sen, joten sen derivaatta
kootaan näistä ikkunoista suotimen painoilla. Maksimipoolauksessa
derivaatta kulkee vain sille alkiolle, joka oli suurin.

## Konvoluutioverkko numeroille

Verkko on konvoluutiokerros, ReLU, poolaus ja täysin kytketty
lähtökerros:

```{.python tiedosto="esimerkit/08-numerot.py" osa="verkko"}
```

Verkko opetetaan Adamilla 30 epookkia. Verrataan sitä softmax-regressioon ja täysin kytkettyyn verkkoon. Toinen
osuvuussarake on laskettu testikuvista, joita on siirretty yksi pikseli
oikealle:

```{.tuloste tiedosto="esimerkit/08-numerot.odotettu"}
```

Tuloksessa on kaksi opetusta, eikä kumpikaan ole konvoluutioverkon
mainos.

**Kaikki mallit saavuttavat saman osuvuuden.** Aineisto on helppo:
numerot on keskitetty ja skaalattu, ja 650 parametrin lineaarinen malli
riittää. Monimutkaisempi malli ei paranna tulosta, jos yksinkertainen
jo ratkaisee tehtävän. Tähän palataan luvussa 14.

**Yhden pikselin siirto romahduttaa kaikki mallit.** Opetusdatassa
numerot ovat aina samassa kohdassa, joten mikään malli ei ole nähnyt
siirrettyjä kuvia. Konvoluutioverkko kestää siirron hieman paremmin,
mutta ei hyvin: konvoluutio on siirtoekvivariantti, mutta sen jälkeen
tuleva täysin kytketty kerros sitoo jokaisen piirteen tiettyyn
paikkaan. Verkko, jossa on kaksi konvoluutiokerrosta ja joka poolaa
kartat yhteen arvoon ennen lähtökerrosta, on selvästi kestävämpi
(0,80), koska lähtökerros näkee vain sen, löytyikö piirre, ei mistä.

Toinen tapa on opettaa siirretyillä kuvilla (datan lisäys, luku 7).
Käytännössä tehdään molemmat.

## Opitut suotimet

![Vasemmalla syötekuva. Ylärivillä verkon kahdeksan opittua 3 × 3 -suodinta (violetti positiivinen, oranssi negatiivinen paino), alarivillä niiden piirrekartat tälle kuvalle ReLU:n jälkeen.](kuvat/suotimet.png){width=84%}

Suotimia ei ole suunniteltu. Ne ovat syntyneet gradienttimenetelmällä
satunnaisista alkuarvoista, ja silti useimmat niistä ovat tunnistettavia
reunan ja viivan ilmaisimia: paino on positiivinen yhdellä laidalla ja
negatiivinen toisella. Eri suotimet reagoivat numeron eri osiin, ja
yksi kartoista on tälle kuvalle tyhjä.

Suurissa kuvaverkoissa ensimmäisen kerroksen suotimet ovat samoin
reunoja ja väriläiskiä tehtävästä riippumatta. Siksi yhdellä
aineistolla opetetun verkon alimpia kerroksia voi käyttää toisessa
tehtävässä ja opettaa vain ylimmät kerrokset uudelleen. Tämä
**siirto-oppiminen** on tavallisin tapa käyttää kuvaverkkoja, kun omaa
dataa on vähän.

## Käytännössä

- **Käytä konvoluutiota, kun syötteellä on hilarakenne** ja sama kuvio
  voi esiintyä missä tahansa: kuvat, spektrogrammit, aikasarjat
  (yksiulotteinen konvoluutio).
- **Pienet suotimet ja monta kerrosta.** Kaksi 3 × 3 -kerrosta kattaa
  saman alueen kuin yksi 5 × 5, vähemmillä parametreilla ja yhdellä
  epälineaarisuudella enemmän.
- **Poolaa lopuksi koko kartan yli** (engl. global pooling) ennen
  lähtökerrosta. Verkosta tulee siirtoja sietävä.
- **Lisää dataan ne muunnokset, joita käytössä esiintyy:** rakenne ei
  anna kierron, skaalan tai valaistuksen sietoa.

## Itsearviointi

- Osaat laskea konvoluution käsin pienelle kuvalle ja suotimelle ja
  määrittää ulostulon koon täytteestä ja askeleesta.
- Osaat perustella, miksi painojen jakaminen vähentää parametreja ja
  tekee kerroksesta siirtoekvivariantin.
- Osaat selittää, mitä maksimipoolaus säilyttää ja hävittää ja miten
  vastaanottokenttä kasvaa kerrosten myötä.
- Osaat kuvata, miten derivaatta kulkee konvoluution ja poolauksen läpi.
- Osaat selittää, miksi konvoluutioverkko voi olla herkkä siirrolle.
