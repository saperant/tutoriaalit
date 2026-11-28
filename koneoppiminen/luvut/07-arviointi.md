# Luokittimen arviointi

Regressiossa RMSE kertoo lähes kaiken olennaisen. Luokittelussa yksi
luku ei riitä, koska virheitä on kahta lajia ja niiden hinnat eroavat:
huomaamatta jäänyt vika on eri asia kuin turha hälytys. Tässä luvussa
käydään läpi luokittimen mittarit, päätöskynnyksen valinta ja
todennäköisyyksien luotettavuus. Taidossa *Konenäkö (OpenCV)* samoja
mittareita käytetään kuvien luokitteluun ja kohteiden tunnistukseen.

## Sekaannusmatriisi ja mittarit

Kahden luokan tehtävässä kiinnostavaa luokkaa kutsutaan positiiviseksi.
Ennusteet jakautuvat neljään ryhmään: oikeat positiiviset (TP), väärät
positiiviset (FP, turhat hälytykset), väärät negatiiviset (FN,
huomaamatta jääneet) ja oikeat negatiiviset (TN). Niistä lasketaan:

| Mittari | Kaava | Kysymys |
|---|---|---|
| Osuvuus (accuracy) | $(TP + TN)/n$ | Kuinka suuri osa ennusteista on oikein? |
| Tarkkuus (precision) | $TP/(TP + FP)$ | Kuinka suuri osa hälytyksistä on aiheellisia? |
| Saanti (recall) | $TP/(TP + FN)$ | Kuinka suuri osa tapauksista löytyy? |
| F1 | $2PR/(P + R)$ | Tarkkuuden $P$ ja saannin $R$ harmoninen keskiarvo |

```{.python tiedosto="esimerkit/07-mittarit.py" osa="mittarit"}
```

Esimerkkinä on maksutapahtumien valvonta: 20 000 tapahtumaa, joista
kaksi prosenttia on väärinkäytöksiä. Malli antaa jokaiselle tapahtumalle
pisteet väliltä 0–1, ja hälytys tehdään, kun pisteet ylittävät
kynnyksen.

```{.tuloste tiedosto="esimerkit/07-mittarit.odotettu"}
```

Ensimmäinen rivi on luvun tärkein. Luokitin, joka ei koskaan hälytä,
on oikeassa 98 prosentissa tapauksista ja täysin hyödytön.
**Epätasapainoisessa** aineistossa osuvuus mittaa lähinnä luokkien
osuuksia. Kynnyksellä 0,3 osuvuus on huonompi kuin tällä
tyhjällä luokittimella, vaikka 99\ % väärinkäytöksistä löytyy.

Tarkkuus ja saanti liikkuvat vastakkain. Matala kynnys löytää lähes
kaiken mutta hälyttää 3550 kertaa, joista vain 11\ % on aiheellisia.
Korkea kynnys hälyttää harvoin ja osuu useimmiten, mutta 41\ %
väärinkäytöksistä jää huomaamatta. Tarkkuuden pienuus kynnyksellä 0,3
on perusosuuden seuraus (Bayesin kaava, taito *Todennäköisyys ja
tilastot*): kun positiivisia on vain 2\ %, pienikin väärien hälytysten
osuus negatiivisista tuottaa enemmän vääriä kuin oikeita hälytyksiä.

## Kynnys on päätös

Kynnystä ei valita mittarista vaan kustannuksista. Jos väärä hälytys
maksaa $c_{FP}$ ja huomaamatta jäänyt tapaus $c_{FN}$ ja mallin
todennäköisyydet ovat luotettavia, odotettu kustannus minimoituu, kun
hälytetään aina kun

$$p > \frac{c_{FP}}{c_{FP} + c_{FN}} .$$

Jos huomaamatta jäänyt väärinkäytös maksaa 500 € ja hälytyksen
tarkistus 10 €, kynnys on noin 0,02. Oletuskynnys 0,5 on oikea vain,
kun virheet ovat yhtä kalliita. Usein rajoitteena on kapasiteetti:
tarkastajat ehtivät käsitellä 300 hälytystä, ja kynnys asetetaan sen
mukaan.

## ROC-käyrä ja AUC

Kynnyksestä riippumaton kuva mallista saadaan käymällä kaikki
kynnykset läpi. **ROC-käyrä** piirtää saannin väärien positiivisten
osuuden $FP/(FP + TN)$ funktiona.

```{.python tiedosto="esimerkit/07-roc.py" osa="roc"}
```

Käyrän alle jäävä pinta-ala **AUC** tiivistää käyrän yhdeksi luvuksi.
Sillä on suora tulkinta: AUC on todennäköisyys, että satunnainen
positiivinen saa korkeammat pisteet kuin satunnainen negatiivinen.

```{.python tiedosto="esimerkit/07-roc.py" osa="parit"}
```

```{.tuloste tiedosto="esimerkit/07-roc.odotettu"}
```

![Vasemmalla mallin pisteiden jakauma luokittain ja kolme kynnystä.
Oikealla ROC-käyrä, jolla jokainen kynnys on yksi
piste.](kuvat/roc.png){width=100%}

AUC 0,5 vastaa arvaamista ja 1,0 täydellistä järjestystä. AUC mittaa
vain järjestystä: se ei muutu, vaikka pisteet muunnettaisiin millä
tahansa kasvavalla funktiolla, eikä se kerro, ovatko todennäköisyydet
oikeita.

AUC 0,99 kuulostaa lähes täydelliseltä, mutta edellisen taulukon mukaan
kynnyksellä 0,5 yli puolet hälytyksistä on silti vääriä. ROC-käyrän
vaaka-akseli on osuus negatiivisista, ja kun negatiivisia on 50 kertaa
enemmän, pieni osuus on suuri määrä. Epätasapainoisessa tehtävässä
kannattaa katsoa lisäksi **tarkkuus–saanti-käyrää**
(`precision_recall_curve`), joka näyttää hälytysten laadun suoraan.

## Kalibrointi

Malli on **kalibroitu**, jos sen todennäköisyydet pitävät: tapauksista,
joille ennuste on 0,2, noin 20\ % on positiivisia. Kalibrointi
tarkistetaan ryhmittelemällä ennusteet lokeroihin ja vertaamalla
lokeron keskimääräistä ennustetta toteutuneeseen osuuteen.

```{.python tiedosto="esimerkit/07-kalibrointi.py" osa="taulukko"}
```

Epätasapainoa hoidetaan usein opettamalla malli **tasapainotetulla**
otoksella, jossa negatiivisia on poistettu niin, että luokkia on yhtä
paljon. Esimerkissä verrataan koko aineistolla ja tasapainotetulla
otoksella opetettua logistista regressiota.

```{.tuloste tiedosto="esimerkit/07-kalibrointi.odotettu" rivit="1-14"}
```

Koko aineistolla opetettu malli on hyvin kalibroitu. Tasapainotettu
malli järjestää tapaukset yhtä hyvin, mutta sen todennäköisyydet ovat
moninkertaisesti liian suuria: ennusteen 0,50 saaneista vain 12\ % on
positiivisia. Malli on oppinut, että luokkia on yhtä paljon, ja se ei
pidä paikkaansa käytössä. Jos näillä luvuilla lasketaan odotettuja
kustannuksia, tulos on väärä.

Koska vain perusosuus on muuttunut, korjaus on Bayesin kaavan sovellus:
ennusteen vetosuhde kerrotaan oikean ja opetuksessa käytetyn
perusosuuden vetosuhteiden suhteella.

```{.python tiedosto="esimerkit/07-kalibrointi.py" osa="korjaus"}
```

```{.tuloste tiedosto="esimerkit/07-kalibrointi.odotettu" rivit="15-21"}
```

![Luotettavuuskäyrä: täydellisesti kalibroitu malli kulkee lävistäjää
pitkin. Tasapainotetulla otoksella opetettu malli yliarvioi
todennäköisyydet, ja osuuskorjaus palauttaa
kalibroinnin.](kuvat/kalibrointi.png){width=58%}

Sama koskee luokkapainoja (`class_weight="balanced"`), jotka
vaikuttavat samoin kuin tasapainotus. Logistinen regressio on yleensä
valmiiksi hyvin kalibroitu. Tukivektorikone, tehostetut puut ja naiivi
Bayes eivät ole, ja niiden pisteet kalibroidaan erillisellä
validointijoukolla (`CalibratedClassifierCV`). Yksi luku kalibroinnin
ja erottelun yhteismittariksi on **Brier-pisteet** eli todennäköisyyden
ja toteuman välinen neliövirhe.

## Käytännössä

- **Katso luokkien osuudet ensin** ja laske, mihin osuvuuteen
  ”ennusta aina yleisin luokka” yltää. Se on perustaso.
- **Valitse mittari ennen mallia.** Kysy, kumpi virhe on kalliimpi ja
  mikä on käsittelykapasiteetti. Raportoi tarkkuus ja saanti yhdessä.
- **Erota mallin laatu ja kynnys.** Vertaa malleja AUC:lla tai
  log-häviöllä ja valitse kynnys erikseen validointijoukolla.
- **Raportoi määrät, ei vain osuuksia.** ”799 hälytystä päivässä,
  joista 364 aiheellisia” on ymmärrettävämpi kuin tarkkuus 0,45.
- **Tarkista kalibrointi, jos todennäköisyyksiä käytetään laskennassa**
  (kustannukset, riskipisteet, usean mallin yhdistäminen).
- **Jos tasapainotat, korjaa perusosuus takaisin** tai valitse kynnys
  aidon jakauman validointijoukolla. Validointi- ja testijoukkoa ei
  tasapainoteta koskaan.

## Itsearviointi

- Osaat laskea osuvuuden, tarkkuuden, saannin ja F1:n
  sekaannusmatriisista ja kertoa, mihin kysymykseen kukin vastaa.
- Osaat selittää, miksi osuvuus on harhaanjohtava epätasapainoisessa
  aineistossa.
- Osaat johtaa päätöskynnyksen virheiden kustannuksista.
- Osaat piirtää ROC-käyrän, tulkita AUC:n todennäköisyytenä ja kertoa,
  mitä AUC ei mittaa.
- Osaat tarkistaa mallin kalibroinnin ja korjata tasapainotuksen
  aiheuttaman vääristymän.
