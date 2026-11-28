# Oppimisen teoria

Edelliset luvut nojasivat kokeisiin: yleistäminen mitattiin
validointijoukolla. Tässä luvussa kysytään, mitä yleistämisestä voidaan
*taata* etukäteen. Tulokset ovat käytännön mitoitukseen liian väljiä,
mutta ne selittävät, mistä opetus- ja testivirheen ero syntyy, miksi se
riippuu mallin joustavuudesta ja miksi mikään menetelmä ei voi olla
paras kaikessa.

## Yksi hypoteesi ja monta

Otetaan yksi kiinteä luokitin $h$, joka on valittu *ennen* datan
näkemistä. Sen virhe $n$ havainnon otoksessa on $n$ riippumattoman
kolikonheiton keskiarvo, ja **Hoeffdingin epäyhtälö** rajoittaa, kuinka
kauas se voi osua todellisesta virheestä $R(h)$:

$$P\bigl(\lvert \hat R(h) - R(h) \rvert > \varepsilon\bigr)
  \le 2 e^{-2 n \varepsilon^2} .$$

Raja ei oleta datan jakaumasta mitään. Testijoukon tulos on juuri tämä
tilanne: malli on kiinnitetty ennen testidataa, ja siksi testivirhe on
luotettava.

Oppiminen ei ole tämä tilanne. Hypoteesi valitaan datan perusteella
$M$ ehdokkaan joukosta, ja valituksi tulee se, jonka opetusvirhe sattui
olemaan pienin. Jotta opetusvirheeseen voi luottaa, eron on oltava
pieni *kaikille* ehdokkaille yhtä aikaa. Yhdisteraja (tapahtumien
yhdisteen todennäköisyys on enintään todennäköisyyksien summa) antaa:
todennäköisyydellä vähintään $1 - \delta$ jokaiselle $M$ hypoteesista
pätee

$$\lvert \hat R(h) - R(h) \rvert \le
  \sqrt{\frac{\ln(2M/\delta)}{2n}} .$$

```{.python tiedosto="esimerkit/12-hoeffding.py" osa="raja"}
```

Kokeessa jokainen hypoteesi on puhdas arvaus, jonka todellinen virhe
on 0,5, ja niistä valitaan opetusvirheeltään paras.

```{.python tiedosto="esimerkit/12-hoeffding.py" osa="koe"}
```

```{.tuloste tiedosto="esimerkit/12-hoeffding.odotettu"}
```

Yhden hypoteesin opetusvirhe on keskimäärin oikea 0,50. Kymmenestä
tuhannesta arvaajasta paras saa sadalla havainnolla opetusvirheen 0,31,
vaikka se on täsmälleen yhtä hyödytön kuin muut. Tämä on ylisovitus
puhtaimmillaan: se ei vaadi monimutkaista mallia, vain riittävän monta
vaihtoehtoa. Sama mekanismi oli luvun 8 datavuodon takana (5000
piirteestä valittiin parhaat) ja on syy siihen, ettei testijoukkoa
käytetä mallien vertailuun.

Rajasta nähdään kaksi asiaa, jotka pätevät paljon yleisemmin:

- **Vaihtoehtojen määrä vaikuttaa logaritmisesti.** Ehdokkaiden määrän
  kymmenkertaistaminen kasvattaa rajaa vain vähän. Siksi dataa voi
  käyttää kohtuulliseen määrään valintoja.
- **Havaintojen määrä vaikuttaa kuten $1/\sqrt{n}$.** Eron
  puolittamiseen tarvitaan nelinkertainen data. Taulukon alaosassa raja
  ja mitattu ero pienenevät kymmenesosaan, kun dataa on satakertaisesti.

Raja pitää kaikilla riveillä, ja se on vain hieman mitattua eroa
suurempi, koska tässä kokeessa hypoteesit ovat riippumattomia.
Todellisissa malleissa ehdokkaat muistuttavat toisiaan, ja raja on
väljempi.

## Kapasiteetti ja VC-ulottuvuus

Lineaarisella luokittimella on äärettömän monta parametriarvoa, joten
$M$ on ääretön ja edellinen raja on hyödytön. Olennaista ei kuitenkaan
ole parametrien vaan *erilaisten luokittelujen* määrä: $n$ pistettä
voidaan merkitä kahteen luokkaan $2^n$ tavalla, ja kysymys on, kuinka
monta niistä malli pystyy toteuttamaan.

Hypoteesiluokka **hajottaa** (shatter) pistejoukon, jos se pystyy
toteuttamaan jokaisen merkinnän. Luokan **VC-ulottuvuus**
(Vapnik–Chervonenkis) on suurimman pistejoukon koko, jonka se hajottaa.
Se mittaa mallin **kapasiteettia**: kuinka monen pisteen aineiston
malli voi opetella ulkoa riippumatta siitä, mitä luokat ovat.

Lineaariselle luokittimelle kysymys ”onko merkintä toteutettavissa” on
lineaarinen käypyystehtävä, joten VC-ulottuvuuden voi tarkistaa
kokeellisesti.

```{.python tiedosto="esimerkit/12-hajotus.py" osa="erottuva"}
```

```{.tuloste tiedosto="esimerkit/12-hajotus.odotettu"}
```

Tasossa suora hajottaa kolme pistettä, kunhan ne eivät ole samalla
suoralla. Neljää pistettä se ei hajota millään asettelulla: neliön
kulmista vastakkaiset samaan luokkaan (XOR) ei onnistu, eikä
200 satunnaisesta nelikosta yksikään ylitä 14:ää merkintää. Suoran
VC-ulottuvuus tasossa on siis 3, ja taulukon alaosa vahvistaa yleisen
tuloksen: $d$ piirteen lineaarisen luokittimen VC-ulottuvuus on
$d + 1$ eli parametrien määrä.

VC-ulottuvuus korvaa edellisen rajan termin $\ln M$. Kun
VC-ulottuvuus on $d_{VC}$, opetus- ja todellisen virheen ero on
suuruusluokkaa

$$\sqrt{\frac{d_{VC} \ln n}{n}} .$$

Yleistäminen vaatii siis, että havaintoja on selvästi enemmän kuin
mallilla on kapasiteettia. Tämä on harha–varianssi-vaihtokaupan
teoreettinen muoto: suuri kapasiteetti antaa pienen opetusvirheen mutta
suuren eron, pieni kapasiteetti päinvastoin.

Kapasiteetti ei ole sama asia kuin parametrien määrä. Lähimmän
naapurin luokittimella ei ole parametreja, ja sen VC-ulottuvuus on
ääretön. Tukivektorikoneen kapasiteettia rajoittaa marginaali eikä
piirreavaruuden ulottuvuus, ja siksi RBF-ydin toimii, vaikka sen
piirreavaruus on ääretönulotteinen. Regularisointi yleisemmin
pienentää tehollista kapasiteettia muuttamatta parametrien määrää.

Teorialla on rajansa. VC-rajat ovat pahimman tapauksen rajoja kaikille
jakaumille, ja ne ovat käytännössä kertaluokkia liian väljiä. Suurissa
neuroverkoissa parametreja on enemmän kuin havaintoja ja kapasiteetti
riittäisi ulkoa opetteluun, ja silti ne yleistävät. Ilmiön
selittäminen on avointa tutkimusta (taito *Neuroverkot ja
syväoppiminen*). Teoria kertoo, mitkä tekijät vaikuttavat. Luvut
saadaan validoinnista.

## Ei ilmaista lounasta

Voisiko olla menetelmä, joka on paras kaikissa tehtävissä?
**No free lunch -lause** vastaa kieltävästi: jos kaikki mahdolliset
kohdefunktiot ovat yhtä todennäköisiä, jokainen oppija on
opetusjoukon ulkopuolella keskimäärin yhtä hyvä kuin arvaus.

Pienessä tapauksessa väitteen voi laskea tyhjentävästi. Syötteitä on
16 (neljä bittiä), joista 11 on opetusjoukossa. Mahdollisia
kohdefunktioita on $2^{16} = 65\,536$.

```{.python tiedosto="esimerkit/12-lounas.py" osa="oppijat"}
```

```{.tuloste tiedosto="esimerkit/12-lounas.odotettu"}
```

Kaikkien funktioiden yli keskiarvo on tasan 0,5 jokaiselle oppijalle,
myös sille, joka ennustaa tahallaan päinvastoin kuin naapurit. Syy on
symmetria: jokaista funktiota kohden on toinen, joka on opetusjoukossa
sama ja sen ulkopuolella vastakkainen. Opetusdata ei kerro, kumpi on
kyseessä.

Oikeat tehtävät eivät ole satunnaisia funktioita. Toinen sarake
rajoittaa kohteet 16 säännölliseen funktioon, joissa lähekkäiset
syötteet saavat useimmiten saman luokan. Niissä lähimpien naapurien
menetelmä on oikeassa 83 prosentissa ja sen vastakohta 18 prosentissa.

Oppiminen onnistuu siis vain, koska oppija tekee oletuksia ja oletukset
sopivat tehtävään. Näitä oletuksia kutsutaan **induktiiviseksi
vinoumaksi**. Jokaisella tämän tutoriaalin menetelmällä on omansa:

- **Lineaarinen malli**: vaste on piirteiden painotettu summa.
- **Regularisointi**: pienet kertoimet ovat todennäköisempiä.
- **Lähimmät naapurit**: lähellä olevilla pisteillä on sama vastaus.
- **Päätöspuu**: vaste riippuu muutaman piirteen kynnysarvoista.
- **RBF-ydin**: vaste muuttuu sileästi etäisyyden funktiona.

Menetelmän valinta on oletuksen valinta, ja paras menetelmä on se,
jonka oletus vastaa dataa. Siksi menetelmiä verrataan validoinnilla
eikä periaatteesta, ja siksi tieto ongelmasta, kuten luvun 3
jaksollinen piirre, on arvokkaampaa kuin hienostunut algoritmi.

## Käytännössä

- **Laske, montako valintaa teet datalla.** Jokainen kokeiltu malli,
  piirrejoukko ja hyperparametri on yksi hypoteesi lisää, ja paras
  niistä näyttää validointijoukossa todellista paremmalta.
- **Pidä testijoukko yhden hypoteesin tilanteena.** Kun malli on
  kiinnitetty ennen testiä, Hoeffdingin raja antaa testitulokselle
  suoraan luottamusvälin.
- **Suhteuta mallin joustavuus datan määrään.** Kun havaintoja on
  vähän suhteessa piirteisiin, valitse jäykkä malli ja vahva
  regularisointi.
- **Muista $1/\sqrt{n}$.** Tuloksen tarkentaminen yhdellä desimaalilla
  vaatii satakertaisen datan. Usein parempi piirre auttaa enemmän.
- **Kirjaa mallin oletukset.** Kun malli pettää, syy on useimmiten
  oletus, joka ei pidä: lineaarisuus, sileys tai sama jakauma.

## Itsearviointi

- Osaat selittää Hoeffdingin epäyhtälön sisällön ja sen, miksi se
  pätee testijoukolle mutta ei sellaisenaan opetusvirheelle.
- Osaat perustella yhdisterajan avulla, miksi parhaan hypoteesin
  opetusvirhe on optimistinen ja miten tämä riippuu hypoteesien ja
  havaintojen määrästä.
- Osaat määritellä hajottamisen ja VC-ulottuvuuden ja kertoa
  lineaarisen luokittimen VC-ulottuvuuden.
- Osaat kertoa, miksi kapasiteetti ei ole sama asia kuin parametrien
  määrä ja missä VC-teorian rajat tulevat vastaan.
- Osaat selittää no free lunch -lauseen ja sen seurauksen: jokainen
  oppija tarvitsee oletuksia.
