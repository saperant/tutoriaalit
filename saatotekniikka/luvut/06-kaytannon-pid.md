# Käytännön PID

Luvun 4 oppikirjan PID toimii simulaatiossa, jossa mittaus on puhdas ja
toimilaite rajaton. Oikeassa laitteessa siinä on neljä vikaa:

1. Derivaatta vahvistaa mittauskohinan toimilaitteelle.
2. Asetusarvon askel tuottaa ohjaukseen piikin ja lähtöön ylityksen.
3. Kun toimilaite on rajallaan, integraali kasvaa hallitsemattomasti.
4. Säätimen kytkeminen päälle tai parametrin muutos aiheuttaa
   ohjaukseen hyppäyksen.

Jokaiseen on vakiintunut korjaus, ja yhdessä ne erottavat toimivan
säätimen oppikirjan kaavasta. Tässä luvussa korjaukset tehdään yksi
kerrallaan ja kootaan luokaksi, joka kelpaa pohjaksi oikealle
toteutukselle.

## Derivaatan suodatus

Derivaatta kertoo mittauksen muutoksen näytevälillä luvulla
$K_p T_d / \Delta t$. Uunin PID-virityksellä ja puolen sekunnin
näytevälillä kerroin on 100: anturin 0,3 asteen kohina näkyy tehossa
kymmenien prosenttien heiluntana.

Korjaus on alipäästösuodin derivaattaan. D-osan siirtofunktioksi tulee

$$D(s) = \frac{K_p T_d s}{1 + T_d s / N},$$

missä $N$ on tyypillisesti 5–20. Suodin rajaa D-osan vahvistuksen
korkeilla taajuuksilla arvoon $K_p N$. Kokeessa uunin mittaukseen
lisätään kohina ja verrataan suodattamatonta säädintä kolmeen $N$:n
arvoon:

```{.python tiedosto="esimerkit/06-suodatus.py" osa="suodatus"}
```

```{.tuloste tiedosto="esimerkit/06-suodatus.odotettu"}
```

![Lämmitystehon muutos, kun mittauksessa on 0,3 asteen kohina.
Vasemmalla suodattamaton derivaatta, oikealla suodatus arvolla
$N = 5$. Lämpötila on kummassakin sama.](kuvat/suodatus.png){width=100%}

Ilman suodatusta teho heiluu 45 prosenttiyksikön keskihajonnalla.
Lämpötilassa sitä ei näe, koska uuni suodattaa nopean heilunnan pois,
mutta toimilaite kuluu ja energiaa hukkuu. Suodatus arvolla $N = 5$
pudottaa heilunnan kuudesosaan, eikä häiriön kompensointi käytännössä
muutu. Arvo $N = 2$ alkaa jo syödä D-osan hyötyä. Suodin lisää
vaihejättöä, joten se kuuluu ottaa mukaan, kun varoja lasketaan.

Jos kohina on niin suurta, ettei kohtuullinen suodatus riitä, oikea
ratkaisu on parantaa mittausta (taito *Mittaustekniikka*) tai jättää
D-osa pois.

## Asetusarvon painotus

Kun asetusarvoa muutetaan askeleella, erosuure hyppää. Oppikirjan
säätimessä hyppäys kulkee P-osan läpi vahvistettuna ja D-osan läpi
piikkinä, jonka korkeus riippuu vain näytevälistä. Häiriöt taas
muuttavat mittausta pehmeästi. Säätimen ei siksi tarvitse reagoida
asetusarvoon ja mittaukseen samalla tavalla:

$$u = K_p \left( b\,r - y + \frac{1}{T_i}\int (r - y)\,dt
      - T_d \frac{dy}{dt} \right).$$

D-osa lasketaan pelkästä mittauksesta, ja P-osassa asetusarvo
kerrotaan painolla $b$ väliltä 0–1. I-osa käyttää aina todellista
erosuuretta, joten pysyvä virhe poistuu kuten ennenkin.

```{.python tiedosto="esimerkit/06-painotus.py" osa="painotus"}
```

```{.tuloste tiedosto="esimerkit/06-painotus.odotettu"}
```

Oppikirjan PID vaatisi askeleen hetkellä yli tuhannen prosentin tehon.
Kun derivaatta lasketaan mittauksesta, piikki katoaa. Paino $b = 0{,}5$
pudottaa ylityksen 36 %:sta kolmeen, ja häiriön kompensointi on
kaikilla riveillä täsmälleen sama, koska häiriö näkyy vain
mittauksessa. Säätimessä on nyt **kaksi vapausastetta**:
takaisinkytkentä viritetään häiriöitä varten niin tiukaksi kuin varat
sallivat, ja asetusarvon vaste muotoillaan erikseen painolla.

## Kyllästys ja integraattorin windup

Jokaisella toimilaitteella on rajat: lämmitysteho on 0–100 %, venttiili
on kiinni tai täysin auki, jännite loppuu käyttöjännitteeseen. Kun
säädin pyytää enemmän kuin toimilaite antaa, silmukka on käytännössä
auki: lähtö ei enää riipu siitä, mitä säädin laskee. Integraali ei
tiedä tätä. Se kasvaa niin kauan kuin erosuure on positiivinen, ja kun
lähtö viimein saavuttaa asetusarvon, integraalissa on suuri ylimäärä,
jonka purkamiseen tarvitaan pitkä aika asetusarvon väärällä puolella.
Ilmiö on **integraattorin windup**.

Korjaus on **anti-windup**: integraattorille kerrotaan, mitä toimilaite
todella teki. Takaisinlaskennassa (back-calculation) rajoitetun ja
halutun ohjauksen erotus viedään integraattoriin aikavakiolla $T_t$:

$$\frac{dI}{dt} = \frac{K_p}{T_i}\,e + \frac{1}{T_t}\,(u_\text{rajattu} -
u_\text{haluttu}).$$

Kun ohjaus ei ole rajalla, lisätermi on nolla. Rajalla se vetää
integraalia takaisin niin, että haluttu ohjaus pysyy lähellä rajaa.
Kokeessa kylmä uuni lämmitetään 150 asteen nousuun luvun 5
lambda-virityksellä:

```{.python tiedosto="esimerkit/06-windup.py" osa="windup"}
```

```{.tuloste tiedosto="esimerkit/06-windup.odotettu"}
```

![Kylmän uunin lämmitys. Ilman anti-windupia integraali kasvaa koko
sen ajan, jonka teho on rajalla, ja lämpötila käy 30 astetta tavoitteen
yli. Anti-windup päästää tehon irti rajalta ajoissa.](kuvat/windup.png){width=100%}

Rajaton säädin pyytäisi 212 %:n tehoa. Kun teho rajataan mutta
integraattoria ei, ylitys kasvaa 12 asteesta 30:een ja asettuminen
kestää kolme kertaa kauemmin. Anti-windupin kanssa rajattu säädin on
jopa parempi kuin rajaton: ylitys on alle kolme astetta. Rajoja ei voi
jättää huomiotta, mutta oikein käsiteltyinä ne eivät pilaa säätöä.

Windup ei vaadi suurta asetusarvon muutosta. Sama tapahtuu aina, kun
säädin ei pääse vaikuttamaan: toimilaite on käsiohjauksella, laite on
pysäytetty tai kaskadisäädön sisempi piiri on rajallaan (luku 9).

## PID-luokka

Korjaukset mahtuvat yhteen luokkaan. Asetukset ovat erillinen tietue:

```{.python tiedosto="esimerkit/06-pid/pid.py" osa="asetukset"}
```

Itse säädin laskee kolme osaa, rajaa ohjauksen ja päivittää
integraattorin:

```{.python tiedosto="esimerkit/06-pid/pid.py" osa="pid"}
```

Toteutuksessa on kolme yksityiskohtaa, jotka kannattaa huomata.
Integraattori tallentaa valmiiksi vahvistuksella kerrotun arvon, eli
I-osan sellaisenaan. Siksi vahvistuksen tai integrointiajan muuttaminen
kesken ajon ei aiheuta hyppäystä: muutos vaikuttaa vain siihen, miten
integraali kasvaa tästä eteenpäin. Derivaatan suodin on diskretoitu
takenevalla Eulerin menetelmällä, joka on stabiili kaikilla näyteväleillä
(luku 12). Ja säädin olettaa, että sitä kutsutaan täsmälleen
näytevälin $\Delta t$ välein; jos kutsuväli heiluu, integraali ja
derivaatta ovat väärin.

## Tasainen vaihto käsiajolta automaatille

Säädin ei ole aina päällä. Käynnistyksessä, huollossa ja häiriötilanteissa
toimilaitetta ohjataan käsin, ja säädin kytketään päälle prosessin
ollessa käynnissä. Jos säädin aloittaa tyhjästä, sen ensimmäinen ohjaus
on jotain aivan muuta kuin käsin asetettu arvo.

Luokassa tämä on ratkaistu **seurannalla**: käsiajolla säädintä
kutsutaan edelleen joka näytevälillä, ja se asettaa integraalinsa
niin, että sen oma lähtö olisi sama kuin käsiohjaus. Vaihdon hetkellä
ohjaus jatkuu siitä, missä se oli.

```{.python tiedosto="esimerkit/06-pid/main.py" osa="vaihto"}
```

```{.tuloste tiedosto="esimerkit/06-pid.odotettu"}
```

![Vaihto käsiajolta automaatille 900 sekunnin kohdalla. Ilman
seurantaa säädin aloittaa nollasta, teho putoaa ja lämpötila notkahtaa
yli 20 astetta. Seurannan kanssa vaihtoa ei huomaa.](kuvat/siirto.png){width=100%}

Uuni on käsiajolla juuri asetusarvossaan, joten ihanteellinen säädin ei
tekisi vaihdossa mitään. Ilman seurantaa teho putoaa 40 %:sta nollaan
ja lämpötila notkahtaa 21 astetta, ennen kuin integraali ehtii kasvaa
takaisin. Seuranta ja anti-windup ovat sama mekanismi: kummassakin
integraattori pidetään sopusoinnussa sen kanssa, mitä toimilaitteelle
todella menee.

## Käytännössä

- **Älä käytä oppikirjan kaavaa sellaisenaan.** Derivaatan suodatus,
  derivaatta mittauksesta, ohjauksen rajaus ja anti-windup kuuluvat
  jokaiseen PID-toteutukseen.
- **Aseta säätimen rajat toimilaitteen todellisiin rajoihin.** Jos
  säädin luulee rajan olevan 100 % mutta toimilaite kyllästyy 80 %:ssa,
  anti-windup ei toimi.
- **Valitse $N$ kohinan mukaan** väliltä 5–20 ja ota suodin huomioon
  varoissa. Jos D-osa ei suodatettunakaan pysy rauhallisena, jätä se
  pois.
- **Viritä häiriöille, muotoile asetusarvon vaste erikseen.** Paino $b$
  tai asetusarvon ramppi poistaa ylityksen heikentämättä häiriön
  kompensointia.
- **Testaa poikkeustilanteet:** käynnistys, kyllästys, vaihto käsiajolta
  ja parametrin muutos kesken ajon. Useimmat PID-toteutusten viat
  löytyvät näistä, eivät normaalista säädöstä.

## Itsearviointi

- Osaat selittää, miksi derivaatta suodatetaan ja miten suodatuskerroin
  $N$ vaikuttaa ohjauksen kohinaan.
- Osaat kertoa, mitä asetusarvon painotus ja derivaatan laskeminen
  mittauksesta muuttavat ja mitä ne jättävät ennalleen.
- Osaat tunnistaa integraattorin windupin vasteesta ja toteuttaa
  anti-windupin.
- Osaat toteuttaa vaihdon käsiajolta automaatille ilman ohjauksen
  hyppäystä.
