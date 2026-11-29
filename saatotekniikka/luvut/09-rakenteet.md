# Säätörakenteet

Yksi takaisinkytketty silmukka reagoi vasta, kun virhe näkyy
säädettävässä suureessa. Hitaassa prosessissa se on myöhään. Jos
laitteesta saadaan muutakin tietoa – häiriö voidaan mitata tai
prosessin välivaiheesta on mittaus – sitä voi käyttää rakenteella, joka
ehtii ensin. Tässä luvussa esitellään kaksi tärkeintä: myötäkytkentä ja
kaskadisäätö.

## Myötäkytkentä mitatusta häiriöstä

Uunissa on raitisilmapelti, jonka avaaminen jäähdyttää uunia. Pellin
asento tiedetään. Takaisinkytkentä huomaa avauksen vasta, kun lämpötila
on jo laskenut. **Myötäkytkentä** käyttää tiedon heti: kun pelti
aukeaa, tehoa lisätään saman tien sen verran kuin malli sanoo
tarvittavan.

```{.dot otsikko="Myötäkytkentä häiriöstä: F lisää ohjaukseen korjauksen ennen kuin häiriö näkyy lähdössä."}
digraph {
  rankdir=LR; ranksep=0.35;
  r [label="r", shape=plaintext, style=""];
  e [label="+\n-", shape=circle, width=0.45, fixedsize=true];
  c [label="säädin\nC"];
  su [label="+", shape=circle, width=0.35, fixedsize=true];
  g [label="prosessi\nG"];
  sy [label="+", shape=circle, width=0.35, fixedsize=true];
  y [label="y", shape=plaintext, style=""];
  d [label="mitattu\nhäiriö d", shape=plaintext, style=""];
  f [label="myötäkytkentä\nF"];
  gd [label="häiriön vaikutus\nGd"];
  { rank=same; e; d; }
  { rank=same; c; f; }
  { rank=same; g; gd; }
  r -> e; e -> c; c -> su; su -> g; g -> sy; sy -> y;
  d -> f; f -> su;
  d -> gd [constraint=false]; gd -> sy;
  sy -> e [label="mittaus", constraint=false];
}
```

Häiriö vaikuttaa lähtöön kahta reittiä: suoraan lohkon $G_d$ kautta ja
myötäkytkennän ja prosessin kautta. Ne kumoavat toisensa, kun

$$F(s) = -\frac{G_d(s)}{G(s)}.$$

Kaava vaatii mallin kummastakin reitistä, ja tulos ei aina ole
toteutettavissa. Jos häiriö vaikuttaa nopeammin kuin ohjaus, $F$:n
pitäisi ennustaa tulevaa. Käytännössä toteutetaan se osa, joka on
mahdollinen. Esimerkissä on kaksi versiota: **staattinen**
myötäkytkentä on pelkkä vahvistusten suhde, ja **dynaaminen** ottaa
mukaan aikavakiot ja viive-eron.

```{.python tiedosto="esimerkit/09-myotakytkenta.py" osa="myota"}
```

```{.python tiedosto="esimerkit/09-myotakytkenta.py" osa="koe"}
```

```{.tuloste tiedosto="esimerkit/09-myotakytkenta.odotettu"}
```

![Pellin avaus 300 sekunnin kohdalla. Vasemmalla lämpötilan poikkeama,
oikealla tehon muutos: myötäkytkentä nostaa tehoa heti, pelkkä
takaisinkytkentä vasta lämpötilan laskiessa.](kuvat/myotakytkenta.png){width=100%}

Pelkkä PI-säätö päästää lämpötilan putoamaan 12 astetta. Staattinen
myötäkytkentä, yksi kertolasku, pudottaa poikkeaman kolmasosaan.
Dynaaminen versio pienentää sen kuudesosaan ja virheen integraalin
yhdeksäsosaan. Viimeinen rivi näyttää myötäkytkennän heikkouden: se on
avointa ohjausta ja siksi täsmälleen niin hyvä kuin mallinsa. Kun
pellin todellinen vaikutus on 30 % mallia suurempi, mallista puuttuva
osa häiriöstä jää kompensoimatta. Takaisinkytkentä hoitaa loput, ja siksi
rakenteet toimivat yhdessä: myötäkytkentä tekee karkean korjauksen
nopeasti, takaisinkytkentä tarkan hitaasti.

## Myötäkytkentä asetusarvosta

Sama ajatus toimii asetusarvolle. Jos tiedetään, mihin lähdön halutaan
menevän, tarvittava ohjaus voidaan laskea mallista ja syöttää suoraan,
jolloin takaisinkytkennälle jää vain mallivirheen korjaus. Luvun 6
asetusarvon painotus on tämän yksinkertaisin muoto. Liikkeenohjauksessa
menetelmä on vakiokäytäntö: asetusarvo ei ole askel vaan suunniteltu
liikerata, jonka nopeudesta ja kiihtyvyydestä lasketaan moottorin
tarvitsema jännite ja virta etukäteen.

## Kaskadisäätö

Uunin lämmitysvastus reagoi tehoon 20 sekunnissa, uunin ilma vastuksen
lämpötilaan 100 sekunnissa. Jos verkkojännite laskee, vastuksen
lämpötila putoaa heti, mutta ilman lämpötilaa mittaava säädin huomaa
sen vasta pitkän ajan kuluttua. Jos vastuksen lämpötila mitataan,
häiriö voidaan korjata ennen kuin se ehtii ilmaan.

```{.dot otsikko="Kaskadisäätö: ulompi säädin antaa asetusarvon sisemmälle, joka säätää nopeaa välisuuretta."}
digraph {
  rankdir=LR; ranksep=0.2; nodesep=0.3;
  r [label="r", shape=plaintext, style="", width=0.2];
  e1 [label="+\n-", shape=circle, width=0.45, fixedsize=true];
  c1 [label="ulompi\nsäädin"];
  e2 [label="+\n-", shape=circle, width=0.45, fixedsize=true];
  c2 [label="sisempi\nsäädin"];
  g1 [label="vastus"];
  g2 [label="uunin\nilma"];
  y [label="y", shape=plaintext, style="", width=0.2];
  r -> e1; e1 -> c1; c1 -> e2; e2 -> c2; c2 -> g1; g1 -> g2; g2 -> y;
  g1 -> e2 [constraint=false];
  g2 -> e1 [constraint=false];
}
```

**Kaskadisäädössä** on kaksi sisäkkäistä silmukkaa, ja kummallakin on
oma mittauksensa: sisempi mittaa vastuksen ja ulompi ilman lämpötilaa.
Sisempi säätää vastuksen lämpötilaa ohjaamalla tehoa. Ulompi säätää ilman lämpötilaa,
mutta sen ohjaus ei ole teho vaan sisemmän piirin asetusarvo.

```{.python tiedosto="esimerkit/09-kaskadi.py" osa="kaskadi"}
```

```{.tuloste tiedosto="esimerkit/09-kaskadi.odotettu"}
```

![Asetusarvon muutos alussa ja verkkojännitteen lasku 800 sekunnin
kohdalla. Kaskadisäädössä sisempi piiri korjaa tehon ennen kuin häiriö
ehtii ilman lämpötilaan.](kuvat/kaskadi.png){width=74%}

Verkkojännitteen lasku siirtää yhden säätimen piirissä lämpötilaa yli
viisi astetta. Kaskadissa poikkeama on 0,2 astetta: sisempi piiri näkee
vastuksen jäähtyvän ja nostaa tehoa sekunneissa. Samalla sisempi piiri
tekee vastuksesta nopeamman ja lineaarisemman ulomman säätimen
näkökulmasta, joten ulompi piiri voidaan virittää tiukemmaksi.

Kaskadi kannattaa, kun kolme ehtoa täyttyy: välisuure voidaan mitata,
merkittävät häiriöt vaikuttavat sisemmän piirin sisällä ja sisempi
piiri on selvästi ulompaa nopeampi, mielellään vähintään viisinkertaisesti.
Piirit viritetään sisältä ulos: ensin sisempi ulomman ollessa
käsiajolla, sitten ulompi. Tuttuja kaskadeja ovat moottorinohjauksen
virta-, nopeus- ja asemapiirit sekä venttiilin asennoitin
virtaussäätimen sisällä. Hakkuriteholähteen virtamoodisäätö on sama
rakenne (taito *Analogiaelektroniikka*).

Muita vakiorakenteita ovat **suhdesäätö**, jossa yhden virtauksen
asetusarvo on toisen mitattu virtaus kerrottuna halutulla suhteella
(polttoaine ja ilma), ja **valintasäätö**, jossa kahdesta säätimestä
valitaan se, jonka ohjaus on pienempi, esimerkiksi nopeussäädin, jonka
virtarajasäädin ohittaa tarvittaessa.

## Käytännössä

- **Kysy ennen virittämistä, mitä muuta voidaan mitata.** Yksi
  lisäanturi oikeassa paikassa voi parantaa säätöä enemmän kuin mikään
  viritys.
- **Aloita myötäkytkentä staattisesta vahvistuksesta.** Se antaa
  suurimman osan hyödystä, ja sen voi määrittää kahdesta tasapainotilan
  mittauksesta. Dynamiikka lisätään vain, jos hyöty on mitattavissa.
- **Älä jätä takaisinkytkentää pois.** Myötäkytkentä ei korjaa
  mittaamattomia häiriöitä eikä omaa mallivirhettään.
- **Hoida kaskadin kyllästys.** Kun sisempi piiri on rajalla, ulomman
  säätimen integraattori pitää pysäyttää (luvun 6 seuranta), muuten
  syntyy windup kahdessa kerroksessa.

## Itsearviointi

- Osaat johtaa myötäkytkennän siirtofunktion häiriön ja ohjauksen
  malleista ja kertoa, milloin se ei ole toteutettavissa.
- Osaat selittää, miksi myötäkytkentä ja takaisinkytkentä täydentävät
  toisiaan.
- Osaat piirtää kaskadisäädön lohkokaavion ja nimetä ehdot, joilla
  kaskadi parantaa säätöä.
- Osaat virittää kaskadisäädön oikeassa järjestyksessä.
