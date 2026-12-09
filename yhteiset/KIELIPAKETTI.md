# Kielipaketin rakenne

Tämä dokumentti määrittelee ohjelmointikieltä opettavan tutoriaalipaketin
(*kielipaketin*) rakenteen. Kaikki kielipaketit noudattavat samaa runkoa,
jotta lukija löytää saman asian eri kielistä samasta kohdasta ja jotta
paketit eivät toista toisiaan tai taitopuun muita taitoja. Tarkistin
`yhteiset/tarkista_paketti.py` valvoo rakennetta.

## Kolme tasoa

| Taso | Kenelle | Missä |
|------|---------|-------|
| **Perusteet** | Kieltä opetteleva, myös ohjelmoinnin aloittelija taitopuun esitietojen jälkeen | Paketin ydinluvut |
| **Kokeneelle** | Kehittäjä, joka osaa jonkin toisen kielen ja haluaa siirtyä nopeasti | Luku *Kieli X kokeneelle*, pikaopas ja lukujen itsearvioinnit |
| **Erityistarpeet** | Kehittäjä, jolla on rajattu tarve: kehys, integraatio toiseen kieleen, suorituskyky, tietokannat | Omat taidot taitopuussa (esim. *C++:n suorituskyky*, *Python ja C/C++ yhteen*). Eivät kuulu kielipakettiin. |

## Kielikohtainen ja yleinen sisältö

Kielipaketti opettaa sen, mikä on **kielikohtaista**. Kieliriippumattomat
käsitteet opetetaan kerran taitopuun omassa taidossa, ja kielipaketti
viittaa siihen.

| Aihe | Yleisellä tasolla | Kielipaketissa |
|------|-------------------|----------------|
| Algoritmit | *Algoritmit*, *Tietorakenteet* | Kirjaston valmiit algoritmit ja kokoelmat, niiden takuut ja oikea käyttö |
| Suorituskyky | *Suorituskyvyn analyysi ja optimointi* | Mikä kielessä on kallista ja mikä halpaa: poikkeukset, allokaatiot, kopiot, dynaaminen sidonta, roskienkeruu, globaali tulkkilukko |
| Rinnakkaisuus | *Rinnakkaisohjelmointi* | Kielen säikeet, muistimalli, synkronointi ja asynkronisuus |
| Testaus | *Käännösjärjestelmät, testaus ja CI* | Kielen testikehykset ja -käytännöt |
| Suunnittelumallit | *Suunnittelumallit* | Kielen idiomit ja mallit, joita kielen piirteet tukevat tai tekevät tarpeettomiksi |
| Verkko, GUI, tietokannat | Omat taidot | Viittaus |

Esimerkki: poikkeus on Pythonissa halpa ja idiomaattinen tapa ilmaista
tavallisiakin poikkeamia (*EAFP: easier to ask forgiveness than
permission*), mutta C++:ssa poikkeuksen heittäminen on kallista. Siksi C++:ssa
poikkeusta ei käytetä normaalin ohjausvuon osana. Tällainen hintatieto
kuuluu kielipakettiin, koska samat mallit eivät siirry kielestä toiseen.

## Pakolliset luvut

Jokaisen luvun pääotsikkoon merkitään, mitä rungon osaa se edustaa:

```markdown
# Virheenkäsittely {.runko-virheet}
```

| Luokka | Sisältö |
|--------|---------|
| `runko-johdanto` | Historia, käyttökohteet, mihin kieli ei sovellu, standardit ja toteutukset, työkalut, ensimmäinen ohjelma |
| `runko-kokeneelle` | Kielen ajattelutapa, vastaavuudet muihin kieliin, hinnat (mikä on kallista), tärkeimmät sudenkuopat ja lukuohje kokeneelle |
| `runko-tyypit` | Tyypit, lausekkeet, tulostus, muotoilu ja syötteen lukeminen |
| `runko-ohjaus` | Ohjausrakenteet ja funktiot |
| `runko-muisti` | Muistimalli, elinajat ja resurssienhallinta |
| `runko-kokoelmat` | Kokoelmat, merkkijonot ja standardikirjaston ydin algoritmeineen |
| `runko-omat-tyypit` | Rakenteet, luokat, rajapinnat ja geneerisyys |
| `runko-virheet` | Virheenkäsittely |
| `runko-modulit` | Moduulit, projektin rakenne, rajapinnat ja riippuvuudet |
| `runko-rinnakkaisuus` | Rinnakkaisuus kielen keinoin |
| `runko-tyokalut` | Käännös, debuggaus, profilointi, testaus ja koodin laatu |
| `runko-kaytannot` | Idiomit, mallit ja nyrkkisäännöt koottuina |
| `runko-lahteet` | Lähteet, dokumentaatio, kirjat ja ulkoiset kirjastot linkkeineen |

Säännöt:

- *Johdanto* on ensimmäinen luku ja *Kokeneelle* toinen.
- *Käytännöt* ja *Lähteet* ovat viimeisissä luvuissa; ne voivat olla
  samassa luvussa.
- Muiden lukujen järjestys noudattaa kielen pedagogiikkaa. Esimerkiksi
  C:ssä osoittimet opetetaan ennen taulukoita.
- Yksi rungon osa voi jakautua usealle luvulle, ja luvulla voi olla useita
  luokkia. Paketissa voi olla myös kielen omia lisälukuja, kuten C++:n
  käännösaikainen laskenta.

Jos jokin rungon osa ei sovellu kieleen (esim. Bashissa ei ole omia
tyyppejä eikä muistimallia), se ilmoitetaan paketin `metadata.yaml`-
tiedostossa, ja kokeneelle-luku kertoo syyn:

```yaml
runko_ei_sovellu: [muisti, omat-tyypit]
```

## Taitopaketit

Tutoriaalit, jotka eivät opeta yleiskäyttöistä ohjelmointikieltä, kuten
RTL-suunnittelu, SQL tai HTML ja CSS, ovat *taitopaketteja*. Niissä on
vapaa lukujako, mutta ensimmäinen luku on johdanto
(`{.runko-johdanto}`), viimeinen sisältää lähteet (`{.runko-lahteet}`),
muut luvut päättyvät osioihin *Käytännössä* ja *Itsearviointi*, ja
paketissa on pikaopas. Paketin Makefile valitsee rakenteen:

```make
NIMI    := sql
KIELI   := sql python        # testaajan kieliprofiilit
RAKENNE := taito             # kieli tai taito
include ../yhteiset/paketti.mk
```

## Johdanto ja viimeinen luku

Jokaisen paketin johdannossa on osio **`## Esitiedot ja rajaus`**: mitä
lukijan oletetaan osaavan (taidot taitopuun nimillä kursivoituna, samat
kuin taitopuun `edellyttaa`-kentässä), mitä paketti ei käsittele ja
missä taidossa se käsitellään. Johdanto kertoo myös, miten esimerkit
ajetaan, ja lukuohjeen tulee vastata paketin lukuja.

Viimeisessä luvussa on osio **`## Jatkotaidot`**: taidot, joihin tästä
edetään. Viimeinen luku kokoaa ja ohjaa eteenpäin; uusi asia kuuluu
sisältölukuihin. Muihin paketteihin viitataan taidon nimellä, ei
lukunumerolla, koska lukujen numerointi muuttuu.

Viimeinen luku voi sisältää myös osion **`## Harjoitustehtävät`**:
2–4 lyhyttä tehtävää, jotka lukija ratkaisee omin esimerkein
paketin tyyliin. Tehtävissä ei toisteta luvun esimerkkiä sellaisenaan.

## Luvun rakenne

Luku alkaa kappaleella, joka kertoo, mitä luvussa tehdään ja miksi se
tulee nyt. Käsite esitellään ennen kuin sitä käytetään; jos se on
pakko mainita aiemmin, viitataan eteenpäin.


Jokainen sisältöluku (muut kuin johdanto, kokeneelle, käytännöt ja
lähteet) päättyy kahteen osioon:

1. **`## Käytännössä`** kertoo, miten ammattilaiset luvun asioita
   käyttävät: yleiset mallit ja parhaat käytännöt perusteluineen,
   kielikohtaiset hinnat ja sudenkuopat. Perustelu on tärkeämpi kuin sääntö.
2. **`## Itsearviointi`** luettelee vähintään kolme osaamisväitettä
   muodossa "Osaat …". Kokenut lukija lukee itsearvioinnin ensin ja
   ohittaa luvun, jos hallitsee kaikki väitteet.

## Ei "Hello, World" -materiaalia

Esimerkit opettavat oikeita taitoja:

- Esimerkki ratkaisee tunnistettavan tehtävän, kuten syötteen
  jäsentämisen, resurssin hallinnan tai rajapinnan suunnittelun. Ei
  `foo`- ja `bar`-nimiä.
- Esimerkki on kirjoitettu niin kuin tuotantokoodi: virheet tarkistetaan,
  resurssit vapautetaan, syöte validoidaan ja rajapinnat dokumentoidaan.
  Jos jotain yksinkertaistetaan, se sanotaan.
- Mallit ja käytännöt nimetään (RAII, nollan sääntö, `goto`-siivous,
  läpinäkymätön osoitin, EAFP), jotta lukija tunnistaa ne muualla.
- Väärä tapa näytetään vain, jos se on yleinen virhe, ja silloin
  testattuna `.ei-kaanny`- tai `.kaatuu`-esimerkkinä.

Tuloste näytetään sen koodin vieressä, joka sen tuottaa. Pitkästä
tulosteesta näytetään kulloinkin puheena oleva osa attribuuteilla
`rivit="A-B"` tai `alkaen="…"` ja `asti="…"` (ks. `sisallyta.lua`), ei
koko tulostetta luvun lopussa.

Koodilohkot kirjoitetaan rivin alkuun, ei luettelon kohdan sisään
sisennettyinä: tarkistimet etsivät vain sisentämättömiä lohkoja. Taulukon
solussa olevan koodin pystyviiva näkyy PDF:ssä muodossa `\|`, joten
sellaista koodia ei kirjoiteta taulukkoon.

## Kaaviot ja kuvat

Kuva kertoo usein enemmän kuin kappale tekstiä: ajoituskaavio
kättelystä, tilakone, riippuvuusverkko tai mittaustuloksen kuvaaja.
Kaaviot kirjoitetaan tekstinä koodilohkoihin, ja suodatin `kaaviot.lua`
piirtää ne PDF:ään (ks. `yhteiset/kaaviot.py`):

- **Ajoituskaavio** `{.ajoituskaavio}` kirjoitetaan WaveDromin
  JSON-muodon osajoukolla (kellot `p`/`P`, tasot `0`/`1`, data `=` ja
  `data`-luettelo, `x`, `z`, ryhmät ja katkot).
- **Graphviz-kaavio** `{.dot}` sopii tilakoneisiin, verkkoihin,
  lohkokaavioihin ja riippuvuuksiin.
- `otsikko="…"` tekee kaaviosta numeroidun kuvan kuvatekstein, ja
  `leveys="60%"` rajaa leveyttä. Muuten kaavio ladotaan
  luonnolliseen kokoonsa, joten kaikkien kaavioiden teksti on
  samankokoista.

Kuten koodi, myös kaavion pitää vastata testattua todellisuutta. Kun
kaavio kuvaa simuloitua piiriä, se tuotetaan simulaation VCD-tiedostosta:

```
python3 ../../yhteiset/kaaviot.py vcd sim.vcd --kello clk \
    --signaalit valid,ready,data --alku 2 --jaksot 10 > kattely.json
```

Tiedosto `kattely.json` on versionhallinnassa ja kirjassa näytetään
`{.ajoituskaavio tiedosto="esimerkit/kattely.json"}`. Esimerkkien testi
tuottaa JSONin uudelleen ja vertaa sitä tallennettuun, joten muutos
piirissä paljastuu kaaviossa. Arvo näytetään jaksolla sellaisena kuin se
on kellon nousevan reunan jälkeen.

Lyhyt signaalinimi (`valid`) tarkoittaa ylimmän tason eli testipenkin
omaa signaalia. Syvemmällä olevaan viitataan polun loppuosalla
(`u_dut.valid`). Jos nimi sopii usealle eri signaalille, työkalu pysähtyy
virheeseen eikä arvaa. Yksibittinen signaali piirretään aina tasona,
myös etumerkillisellä kannalla (`--kanta s`), ja VHDL:n alustamaton
arvo `U` näkyy tuntemattomana.

Mittaus- ja laskentatulosten kuvaajat tehdään Matplotlibilla
skriptillä `kuvat/piirra.py` (`make kuvat`), ja syntyneet PNG-tiedostot
ovat versionhallinnassa.

## Pikaopas

Paketin juuressa on `pikaopas.md`, josta rakennetaan muutaman sivun
vaakasuuntainen kaksipalstainen PDF `<paketti>-pikaopas.pdf`. Se on
kokeneen kehittäjän muistilista: syntaksi tiiviisti, idiomit, hinnat,
sudenkuopat ja työkalukomennot. Pikaoppaan koodi tulee testatuista
esimerkkitiedostoista samoin kuin lukujen koodi.

## Tarkistukset

`make testaa` ajaa kielipaketille esimerkkien testien lisäksi tarkistimen,
joka varmistaa, että

- kaikki pakolliset rungon osat löytyvät ja johdanto, kokeneelle,
  käytännöt ja lähteet ovat oikeilla paikoillaan,
- jokainen sisältöluku päättyy osioihin *Käytännössä* ja *Itsearviointi*
  tässä järjestyksessä,
- itsearvioinnissa on vähintään kolme osaamisväitettä, ja
- pikaopas on olemassa.

## Oikoluku

`make oikoluku` tarkistaa paketin Markdown-tiedostojen proosan Voikolla
(`yhteiset/oikoluku.py`). Aja se ennen kuin viet muutoksen
versionhallintaan. Tarkistus ei kuulu `make testaa` -kohteeseen, koska
se vaatii Voikon asennuksen. CI ajaa oikoluvun kaikille
Markdown-tiedostoille jokaisella muutoksella. Tuntematon sana kaataa
ajon ja estää sivuston julkaisun.

- Korjaa kirjoitusvirheet. Epävarmoissa tapauksissa ratkaisee
  Kielitoimiston sanakirja: jos sanalla on siellä vakiintunut asu,
  käytetään sitä (esimerkiksi *moduuli*, ei `moduli`).
- Lisää oikeat erikoissanat sanalistaan `yhteiset/oikoluku-sanat.txt`
  komennolla `python3 ../yhteiset/oikoluku.py --hyvaksy` ja tarkista
  lisäykset `git diff`illä. Listalle kuuluvat termit, erisnimet ja
  vieraskieliset sanat taivutusmuotoineen, ei kirjoitusvirheitä.
- Tunnisteet ja komennot kirjoitetaan koodina (`` `git rebase` ``),
  jolloin niitä ei oikolueta.
- Samasta sanasta käytetään yhtä asua. Vanhat rinnakkaismuodot on
  poistettu sanalistasta, joten oikoluku huomauttaa niistä. Älä lisää
  niitä takaisin, vaan käytä alla olevaa muotoa.

| Käytä | Älä käytä | Peruste |
|-------|-----------|---------|
| netlista, netlistan, netlistassa | `netlisti`, `netlistissä` | suomen *lista* |
| parametrisoida, parametrisointi | `parametroida`, `parametrointi` | alalla vakiintunut asu |
| instansioida | `instantioida` | suomen *instanssi* |
| inlinoida, inlinointi | `inlinata` | vierasverbin johdin `-oida` |
| commit, commitin, committia, committiin | `commitia`, `commitiin` | astevaihtelu kuten sanassa *bitti* |
| soketti (myös TLM) | `socketin`, `socketit` | mukautettu laina |
| binni (FFT) | `binin`, `binejä` | mukautettu laina, kuten *bitti* |
| mock, mockata, mockaus | `mokki`, `mokata` | *mokata* tarkoittaa möhlimistä |
| testikaksonen | `testikaksoinen` | suomen *kaksonen* |
| multiplekseri, multipleksointi | `multipleksori`, `multipleksaus` | vakiintunut asu |
| deltasykli, dataluokka | `delta-sykli`, `data-luokka` | yhdyssana ilman yhdysmerkkiä |
| käsinlasku | `käsilasku` | lasketaan käsin |
| ajon aikana | `ajonaikana` | kaksi sanaa; adjektiivi on *ajonaikainen* |
| todennus, todennettu salaus | `autentikointi` | suomenkielinen termi |
| sarjallistus | `serialisointi` | suomenkielinen termi |
| Unix (otsikoissa lähteen mukaan) | `UNIX-soketti` | yleisnimenä pienin kirjaimin |
| NMOS, PMOS | `nMOS`, `pMOS` | sama asu kuin lyhenteellä CMOS |
| Thévenin | `Thevenin` | nimen alkuperäinen asu |
