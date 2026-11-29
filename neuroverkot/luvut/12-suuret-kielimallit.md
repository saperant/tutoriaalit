# Suuret kielimallit

Suuri kielimalli (engl. large language model, LLM) on edellisen luvun
malli suurennettuna: sama lohko, sama häviö ja sama opetus, mutta
parametreja ja dataa on kuudesta kahdeksaan kertaluokkaa enemmän. Tämä
luku käsittelee kielimalleja yleisellä tasolla: mistä ne koostuvat,
miten ne opetetaan ja mitä niiden rakenteesta seuraa. Yksittäisiä
tuotteita, rajapintoja ja kehotteiden kirjoittamista ei käsitellä. Ne
vanhenevat nopeasti, mutta tässä esitetyt ominaisuudet seuraavat siitä,
mikä kielimalli on, ja ne pätevät niin kauan kuin rakenne pysyy samana.

## Tokenisointi

Edellisen luvun malli käsitteli merkkejä. Se on yksinkertaista, mutta
jonot ovat pitkiä, ja mallin on opittava jokainen sana kirjain
kirjaimelta. Kokonaiset sanat olisivat toinen ääripää, mutta sanasto
ei koskaan ole täydellinen, ja suomen kaltaisessa kielessä yhdellä
sanalla on tuhansia taivutusmuotoja.

Käytännössä tokenit ovat **sananosia**. Yleisin menetelmä on
tavuparien yhdistäminen (engl. byte pair encoding, BPE): aloitetaan
yksittäisistä merkeistä ja yhdistetään toistuvasti yleisin vierekkäinen
pari uudeksi tokeniksi, kunnes sanasto on halutun kokoinen.

```{.python tiedosto="esimerkit/12-tokenisointi.py" osa="opi"}
```

Uusi teksti tokenisoidaan soveltamalla opittuja sääntöjä samassa
järjestyksessä.

```{.tuloste tiedosto="esimerkit/12-tokenisointi.odotettu"}
```

Ensimmäiset säännöt yhdistävät suomen yleisimmät merkkiparit, ja 150
säännön jälkeen sanat "aurinko", "nousee" ja "järven" ovat kukin yksi
token. Teksti lyhenee puoleen. Sana "tietokone", jota opetustekstissä
ei ole, hajoaa pieniksi paloiksi. Mikään ei jää tokenisoimatta, koska
yksittäiset merkit ovat aina sanastossa.

Suurten mallien sanastossa on kymmeniä tuhansia tokeneita. Tokenisoinnista
seuraa kolme käytännön asiaa:

- **Malli ei näe kirjaimia.** Se näkee tokenien numeroita. Kirjainten
  laskeminen sanasta tai sanan kirjoittaminen takaperin on sille
  vaikeampaa kuin tehtävän helppous antaisi odottaa.
- **Pituus ja hinta mitataan tokeneina,** ei sanoina. Suomenkielinen
  teksti vie tyypillisesti enemmän tokeneita kuin samansisältöinen
  englanninkielinen, koska sanasto on opittu enimmäkseen englannista ja
  suomen sanat ovat pitkiä.
- **Harvinaiset sanat ja nimet pilkkoutuvat,** ja malli käsittelee
  niitä heikommin kuin yleisiä.

## Esikoulutus

**Esikoulutus** (engl. pretraining) on seuraavan tokenin ennustamista
hyvin suurella tekstiaineistolla: kirjoja, verkkosivuja, ohjelmakoodia.
Menetelmä on **itseohjattua oppimista**: oikea vastaus on tekstin
seuraava token, joten ihmisen ei tarvitse merkitä mitään, ja dataa on
käytettävissä lähes rajattomasti.

Häviö mittaa, kuinka yllättynyt malli keskimäärin on oikeasta
jatkosta. Jotta häviö pienenee, mallin on opittava kaikki, mikä auttaa
ennustamaan: oikeinkirjoitus, kielioppi, tyyli, usein toistuvat
tosiasiat ja päättelyn tavalliset muodot. Kukaan ei ohjelmoi näitä.
Ne ovat sivutuote yhdestä tavoitteesta.

Samasta tavoitteesta seuraa mallin perusrajoitus. Häviö palkitsee
**todennäköisen** jatkon, ei **toden**. Useimmiten ne ovat sama asia,
koska teksteissä esitetyt väitteet ovat enimmäkseen tosia. Kun ne
eroavat, malli on opetettu valitsemaan todennäköinen.

## Tekstin tuottaminen ja lämpötila

Malli tuottaa tekstiä silmukassa: lasketaan jakauma seuraavalle
tokenille, arvotaan siitä yksi, lisätään se jonon jatkoksi ja toistetaan.

```{.python tiedosto="esimerkit/11-kielimalli/kielimalli.py" osa="naytteistys"}
```

**Lämpötila** $T$ säätää arvonnan satunnaisuutta jakamalla logitit
ennen softmaxia: $p_i \propto e^{z_i/T}$. Kun $T < 1$, erot kasvavat ja
todennäköisin vaihtoehto saa lähes kaiken painon. Kun $T > 1$, jakauma
tasoittuu.

![Edellisen luvun mallin jakauma seuraavalle merkille tekstin "lintu l" jälkeen kolmella lämpötilalla. Opetustekstissä jatkoja ovat "laulaa", "lentää" ja "lähtee". Malli pitää silti todennäköisimpänä merkkiä i: se on oppinut merkkiparin "li" paremmin kuin lauseyhteyden.](kuvat/lampotila.png){width=82%}

```{.tuloste tiedosto="esimerkit/11-kielimalli.odotettu" rivit="7-9"}
```

Matalalla lämpötilalla malli valitsee aina lähes varmimman jatkon ja
jää toistamaan samaa. Korkealla se tekee yllättäviä valintoja, ja
teksti hajoaa. Välissä syntyy tekstiä, jossa on oikeita sanoja
("aamulla", "lumi") ja suomelta näyttäviä sanoja, joita ei ole
olemassa ("satvaalla", "eunaun", "aurinas").

Kaksi havaintoa pätee kaikenkokoisiin malleihin:

- **Tuloste on arvottu näyte.** Sama syöte voi antaa eri kerroilla eri
  tuloksen. Malli ei hae vastausta mistään, vaan arpoo uskottavan
  jatkon.
- **Sujuvuus ei todista mitään.** Pieni malli tuottaa suomen näköisiä
  sanoja, joilla ei ole merkitystä. Suuri malli tuottaa samalla
  mekanismilla asiantuntevan näköisiä lauseita, ja osalla niistä ei ole
  vastinetta todellisuudessa.

## Hienosäätö

Esikoulutettu malli jatkaa tekstiä. Kysymyksiin vastaava tai ohjeita
noudattava malli saadaan **hienosäädöllä** (engl. fine-tuning):
opetusta jatketaan pienemmällä aineistolla, joka on halutun
käyttäytymisen muodossa, esimerkiksi kysymys–vastaus-pareina tai
keskusteluina. Mekanismi on sama gradienttimenetelmä, ja ajatus on sama
siirto-oppiminen kuin luvun 8 kuvaverkoissa: yleiset piirteet opitaan
suuresta aineistosta ja tehtävä pienestä.

Keskusteleva malli on siis edelleen seuraavan tokenin ennustaja. Se on
vain opetettu jatkamaan tekstiä, joka näyttää keskustelulta, avuliaan
vastaajan repliikillä.

## Konteksti-ikkuna

Malli näkee kerralla korkeintaan **konteksti-ikkunan** verran
tokeneita. Edellisen luvun mallissa ikkuna oli 32 merkkiä, suurissa
malleissa tuhansista satoihin tuhansiin tokeneihin. Ikkunan ulkopuolella
olevaa tekstiä ei ole mallille olemassa.

Mallilla ei ole muuta muistia. Painot eivät muutu käytön aikana, joten
malli ei opi keskustelusta mitään pysyvää. Kaikki, mitä se "muistaa"
aiemmasta, on tekstiä, joka on syötetty ikkunaan uudelleen. Sama koskee
ajankohtaista tietoa ja omia dokumentteja: malli voi käyttää niitä
vain, jos ne on haettu ja liitetty syötteeseen.

Ikkunaa ei voi kasvattaa ilmaiseksi, koska itsehuomion työ kasvaa
pituuden neliössä (luku 10).

## Mitä malli tietää ja mitä ei

Kielimalli on tilastollinen malli tekstistä. Sen "tieto" on
painoihin tiivistynyttä säännönmukaisuutta siitä, mikä teksti seuraa
mitäkin. Tästä seuraa joukko ominaisuuksia, jotka eivät ole
ohjelmointivirheitä vaan rakenteen seurauksia.

**Malli ei erota tietämistä arvaamisesta.** Kun asia toistuu
koulutusdatassa usein, todennäköisin jatko on oikea. Kun asiaa ei ole
tai se on harvinainen, malli tuottaa silti jatkon, joka on muodoltaan
uskottava: olemattoman lähdeviitteen, keksityn funktion nimen, väärän
vuosiluvun. Ilmiötä kutsutaan **hallusinaatioksi**. Nimi on
harhaanjohtava sikäli, että kyse ei ole häiriöstä. Malli tekee samaa
kuin aina, ja pienen mallin "satvaalla" on sama ilmiö pienoiskoossa.

**Tiedolla on katkaisupäivä.** Malli tuntee maailman sellaisena kuin
se oli koulutusdatan keruuhetkellä. Sen jälkeisistä tapahtumista se ei
tiedä mitään, ellei tietoa anneta syötteessä.

**Malli toistaa datansa vinoumat.** Jos koulutustekstissä jokin kieli,
näkökulma tai ihmisryhmä on yliedustettu tai kuvattu yksipuolisesti,
sama näkyy tulosteissa. Suomenkielistä tekstiä on murto-osa
englanninkielisestä, joten malli on suomeksi heikompi.

**Malli voi toistaa koulutusdataansa sanasta sanaan.** Jatketaan
pienen mallin opetusta 300 askeleesta 1200:aan ja mitataan, kuinka
pitkä pätkä tuotetusta tekstistä löytyy opetustekstistä sellaisenaan:

```{.python tiedosto="esimerkit/11-kielimalli/main.py" osa="ulkoa"}
```

```{.tuloste tiedosto="esimerkit/11-kielimalli.odotettu" rivit="11-14"}
```

Opetushäviö on pudonnut 0,3:een ja validointihäviö noussut 2,4:ään:
malli on ylisovittunut. Sen tuottama teksti on nyt virheetöntä suomea,
koska se on opetustekstin lauseita. Suurissa malleissa dataa on
parametreihin nähden paljon enemmän, mutta ilmiö on sama: usein
toistuvat tai poikkeukselliset kohdat voivat tallentua sellaisinaan.
Tällä on merkitystä tekijänoikeuden ja tietosuojan kannalta (luku 14).

**Malli ei laske, se ennustaa.** Yhteenlasku onnistuu pienillä luvuilla,
koska niitä on datassa. Pitkillä luvuilla jokainen numero on erillinen
ennuste, ja virheen todennäköisyys kasvaa pituuden mukana. Tarkkaa
laskentaa, hakua ja ajantasaista tietoa varten mallin rinnalle kytketään
tavallisia ohjelmia, joiden tulokset syötetään kontekstiin.

## Laskennan hinta

Lasketaan parametrien ja kertolaskujen määrä. Aloitetaan tämän
tutoriaalin pienistä verkoista. Täysin kytketyssä kerroksessa on yksi
kertolasku painoa kohti. Konvoluutiossa jokainen suotimen paino
käytetään kerran jokaisessa ulostulon kohdassa.

```{.tuloste tiedosto="esimerkit/12-hinta.odotettu" rivit="1-4"}
```

Konvoluutioverkossa on kolmannes täysin kytketyn verkon parametreista,
mutta se tekee enemmän kertolaskuja, koska jokainen suodin lasketaan 36
kohdassa. Painojen jakaminen säästää muistia, ei laskentaa.

Transformerille kaavat ovat:

```{.python tiedosto="esimerkit/12-hinta.py" osa="parametrit"}
```

```{.python tiedosto="esimerkit/12-hinta.py" osa="kertolaskut"}
```

Kaava tarkistetaan omaa mallia vasten ja sovelletaan sitten kahteen
suurempaan kokoon. Mitat ovat suuntaa antavia esimerkkejä keskikokoisesta
ja suuresta mallista, eivät minkään tietyn mallin tietoja.

```{.tuloste tiedosto="esimerkit/12-hinta.odotettu" rivit="6-11"}
```

Kymmenen miljardin parametrin malli vie 40 gigatavua muistia pelkkinä
painoina, ja yhden täyden kontekstin käsittely vaatii noin sata
biljoonaa kertolaskua. Tekstiä tuotettaessa verkon läpi kuljetaan
kerran jokaista tuotettua tokenia kohti. Opetuksessa sama lasku
tehdään eteen- ja taaksepäin jokaiselle koulutusdatan tokenille, ja
niitä on biljoonia.

Tästä seuraa kolme asiaa:

- **Laskenta tehdään grafiikkasuorittimilla.** Työ on lähes kokonaan
  suurten matriisien kertolaskua, joka rinnakkaistuu hyvin (taito
  *GPU-laskenta*). Suurimpien mallien koulutus vie tuhansilta
  suorittimilta viikkoja.
- **Energiankulutus on todellinen kustannus.** Koulutus kuluttaa sähköä
  teollisuuslaitoksen mittakaavassa, ja käytön osuus kasvaa
  käyttömäärän mukana. Pienempi malli, joka riittää tehtävään, on myös
  ympäristön kannalta parempi valinta.
- **Suurten mallien koulutus on harvojen käsissä.** Useimmille
  käyttäjille realistista on valmiin mallin käyttö tai hienosäätö, ei
  esikoulutus.

Parametrien määrää pienennetään käytännössä muun muassa jakamalla
upotustaulukko ja lähtökerros (ne ovat samanmuotoisia) ja tallettamalla
painot neljän tavun sijasta kahdella tai yhdellä.

## Arvioinnin vaikeus

Luokittimen arviointi on suoraviivaista: testijoukko ja osuvuus.
Kielimallille sama on vaikeaa neljästä syystä:

- **Oikeita vastauksia on monta.** Tiivistelmälle tai selitykselle ei
  ole yhtä oikeaa merkkijonoa, joten automaattinen vertailu on karkea
  ja ihmisarviointi kallista ja epäyhtenäistä.
- **Testiaineistot vuotavat.** Julkinen testi päätyy ennen pitkää
  koulutusdataan, ja sen jälkeen se mittaa muistamista.
- **Tulos riippuu sanamuodosta.** Sama kysymys eri tavoin esitettynä
  voi antaa eri tuloksen, joten yksittäinen luku kätkee hajonnan.
- **Keskiarvo ei kerro häntää.** Malli voi olla keskimäärin hyvä ja
  silti epäonnistua täysin tietyssä tapaustyypissä.

Johtopäätös on sama kuin taidossa *Koneoppiminen*: arvioi malli omalla
tehtävälläsi omilla esimerkeillä, joita se ei ole voinut nähdä.

## Käytännössä

- **Kohtele tulostetta luonnoksena.** Tarkista tosiasiaväitteet,
  viitteet, luvut ja ohjelmakoodi itse tai toisesta lähteestä. Mitä
  suurempi virheen seuraus, sitä tarkemmin.
- **Anna tarvittava tieto syötteessä.** Malli ei tunne tuoreita
  tapahtumia eikä omia aineistojasi, ellei niitä liitetä kontekstiin.
- **Älä oleta toistettavuutta.** Jos sama tulos tarvitaan joka kerta,
  tulos on talletettava, tai satunnaisuus on poistettava.
- **Mittaa omalla tehtävällä.** Kokoa pieni testijoukko omista
  tapauksista ennen kuin päätät, kelpaako malli käyttöön.
- **Valitse pienin riittävä malli.** Hinta, viive ja energiankulutus
  kasvavat mallin koon mukana.
- **Selvitä, mihin syötteet päätyvät,** ennen kuin annat mallille
  luottamuksellista tietoa.

## Itsearviointi

- Osaat selittää, miksi tokenit ovat sananosia, ja toteuttaa tavuparien
  yhdistämisen pienelle tekstille.
- Osaat kertoa, mitä esikoulutuksen häviö mittaa ja miksi se palkitsee
  todennäköisen jatkon eikä toden.
- Osaat selittää lämpötilan vaikutuksen jakaumaan ja tuotettuun tekstiin.
- Osaat perustella rakenteesta käsin, miksi kielimalli hallusinoi,
  miksi sen tiedolla on katkaisupäivä ja miksi se voi toistaa
  koulutusdataansa.
- Osaat arvioida transformer-mallin parametrien ja kertolaskujen määrän
  sen mitoista.
- Osaat nimetä syitä, miksi kielimallin arviointi on vaikeampaa kuin
  luokittimen.
