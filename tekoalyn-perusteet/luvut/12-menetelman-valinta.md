# Menetelmän valinta ja takuut

Edelliset luvut esittelivät menetelmän kerrallaan omalla
esimerkillään. Käytännössä järjestys on toinen: on ongelma, ja siihen
pitää valita menetelmä. Sama ongelma taipuu usein moneen muotoiluun,
ja valinta ratkaisee, mitä vastaukselta voi odottaa. Tässä luvussa
ratkaistaan yksi ongelma kolmella tavalla, kootaan menetelmien takuut
ja katsotaan, miten klassiset menetelmät yhdistyvät oppimiseen.

## Sama ongelma kolmella tavalla

Kuningatarongelma yleistyy $n$ kuningattareksi $n \times n$ -laudalla.
Luvussa *Paikallinen haku* se ratkaistiin mäenkiipeilyllä. Sama
ongelma on rajoiteongelma, jossa muuttujia ovat sarakkeet ja arvoja
rivit:

```{.python tiedosto="esimerkit/kirjasto/csp.py" osa="kuningattaret"}
```

Rajoiteongelman voi ratkaista myös paikallisella haulla.
**Pienimpien ristiriitojen** menetelmä (*min-conflicts*) lähtee
satunnaisesta sijoituksesta, valitsee jonkin ristiriidassa olevan
muuttujan ja antaa sille arvon, joka rikkoo vähiten rajoitteita:

```{.python tiedosto="esimerkit/kirjasto/csp.py" osa="pienimmat-ristiriidat"}
```

Kolmas muotoilu on propositiologiikka: jokaiselle ruudulle
totuusarvoinen muuttuja ”ruudussa on kuningatar” ja lausekkeet, jotka
vaativat yhden kuningattaren sarakkeeseen ja kieltävät uhkaavat parit.

```{.python tiedosto="esimerkit/12-vertailu.py" osa="sat"}
```

```{.python tiedosto="esimerkit/12-vertailu.py" osa="vertailu"}
```

```{.tuloste tiedosto="esimerkit/12-vertailu.odotettu" rivit="1-6"}
```

Sarakkeissa on peruuttavan haun sijoitukset ilman päättelyä ja
eteenpäin tarkistuksella ja MRV:llä, paikallisen haun askelet,
logiikkamuotoilun lausekkeiden määrä ja DPLL:n vastaus.

Ensimmäinen rivi on tärkein. Kolmen kuningattaren ongelmalla ei ole
ratkaisua. Peruuttava haku toteaa sen 18 sijoituksella ja DPLL
todistaa lausekejoukon ristiriitaiseksi. Paikallinen haku käyttää
kaikki 2 000 askeltaan eikä tiedä lopuksi, onko ongelma mahdoton vai
oliko sillä huono onni. Systemaattinen menetelmä on täydellinen;
paikallinen ei.

Toiseen suuntaan ero näkyy koon kasvaessa:

```{.python tiedosto="esimerkit/12-vertailu.py" osa="iso"}
```

```{.tuloste tiedosto="esimerkit/12-vertailu.odotettu" rivit="8-9"}
```

Paikallinen haku ratkaisee 40 kuningattaren ongelman 92 askelella, ja
menetelmän tiedetään skaalautuvan miljooniin kuningattariin, koska
ratkaisuja on tiheässä ja lähes mistä tahansa alkutilasta pääsee
johonkin niistä. Logiikkamuotoilussa pelkkä lausekkeiden määrä
kasvaa nopeasti (1 480 lauseketta, kun $n = 10$), ja tämän
tutoriaalin yksinkertainen DPLL hidastuu selvästi jo sitä
suuremmilla laudoilla. Teolliset SAT-ratkaisijat pärjäävät paljon
pidemmälle, mutta periaate pysyy: yleisempi esitys kadottaa
rakennetta, jonka erikoistuneempi menetelmä osaa käyttää.

## Mitä menetelmät takaavat

| Menetelmä | Täydellinen | Optimaalinen | Hinta |
|------------------------------|---------|------------------------|--------------------------|
| leveyshaku, iteratiivinen syvennys | kyllä | askelmäärän suhteen | eksponentiaalinen aika |
| A\* hyväksyttävällä heuristiikalla | kyllä | kyllä | eksponentiaalinen muisti |
| painotettu A\* | kyllä | kertoimen $w$ tarkkuudella | vähemmän laajennuksia |
| mäenkiipeily, simuloitu jäähdytys | ei | ei | vakiomuisti |
| minimax, alfa–beeta loppuun asti | kyllä | pahinta vastustajaa vastaan | eksponentiaalinen aika |
| syvyysrajoitettu alfa–beeta | – | arviointifunktion varassa | säädettävä |
| Monte Carlo -puuhaku | rajalla | rajalla | milloin tahansa keskeytettävä |
| peruuttava haku päättelyllä | kyllä | – | eksponentiaalinen pahimmillaan |
| eteenpäin ketjutus (Horn) | kyllä | – | lineaarinen |
| Bayes-verkko, tarkka päättely | kyllä | tarkka posteriori | eksponentiaalinen pahimmillaan |
| otanta | rajalla | virhe suhteessa $1/\sqrt{n}$ | säädettävä |
| arvo- ja politiikkaiteraatio | kyllä | kyllä, mallin mukaan | tilojen määrä |
| Q-oppiminen | rajalla | rajalla | kokemuksen määrä |

”Rajalla” tarkoittaa, että takuu pätee, kun kierrosten, näytteiden tai
kokemuksen määrä kasvaa rajatta; äärellisellä määrällä vastaus on
arvio.

Taulukosta näkyy kolme toistuvaa vaihtokauppaa. **Takuu maksaa
laskentaa**: täydelliset ja optimaaliset menetelmät ovat pahimmassa
tapauksessa eksponentiaalisia, ja ongelmien vaativuus on sellainen,
ettei tätä voi kiertää. **Tieto ostaa nopeutta**: heuristiikka,
siirtojärjestys, rajoitteiden päättely ja verkon rakenne pienentävät
työtä kertaluokilla muuttamatta vastausta. **Malli on oletus**:
optimaalisuus tarkoittaa aina optimaalisuutta mallin suhteen. A\*
löytää lyhimmän reitin kartassa, ei maastossa, ja arvoiteraatio
optimoi sen palkkion, joka kirjoitettiin.

Klassisilla menetelmillä on lisäksi ominaisuus, jota taulukko ei
näytä: **vastauksen voi tarkistaa ja perustella**. Suunnitelman voi
ajaa askel kerrallaan, rajoiteongelman ratkaisusta voi tarkistaa
jokaisen ehdon, päättelyketjun jokainen sääntö on luettavissa ja
Bayes-verkon jokainen luku on väite, josta voi olla eri mieltä.
Kun vastaus on ”ratkaisua ei ole”, täydellinen haku on sen todistus.

## Missä raja kulkee

Klassinen menetelmä tarvitsee muotoilun: jonkun on kirjoitettava
tilat, toiminnot, rajoitteet tai todennäköisyydet. Se onnistuu, kun
maailma on ihmisen rakentama ja tarkkarajainen: pelit, logistiikka,
aikataulut, piirisuunnittelu, protokollat ja konfiguraatiot. Se ei
onnistu, kun syöte on kuva, ääni tai vapaa teksti. Kukaan ei osaa
kirjoittaa sääntöjä, jotka tunnistavat kissan pikseleistä.

Koneoppiminen on vahva täsmälleen siellä: se sovittaa funktion
esimerkkeihin tilanteissa, joissa sääntöjä ei osata kirjoittaa. Sen
heikkoudet ovat klassisten menetelmien vahvuuksia. Opittu malli ei
takaa oikeaa vastausta, ei osaa todeta mahdottomuutta eikä yleensä
perustele tulostaan, ja monivaiheisessa päättelyssä pienet virheet
kertautuvat.

## Haku ja oppiminen yhdessä

Vahvimmat järjestelmät yhdistävät molemmat. Yhdistelmän periaate on
työnjako: **oppiminen arvioi, haku varmistaa**.

Luvuissa *Pelit ja vastustajahaku* ja *Monte Carlo -puuhaku*
jäi kaksi käsin tehtyä osaa: arviointifunktio ja simulaatioiden
satunnainen siirtojen valinta. Molemmat voi korvata opitulla
funktiolla. **Arvoverkko** saa aseman ja palauttaa arvion
lopputuloksesta, eli se on arviointifunktio, jota kukaan ei
kirjoittanut. **Politiikkaverkko** antaa siirroille
ennakkotodennäköisyydet, ja puuhaku käyttää niitä kuten
siirtojärjestystä: lupaavat siirrot tutkitaan ensin ja syvemmälle.
Haku puolestaan korjaa verkon virheitä katsomalla muutaman siirron
eteenpäin, ja haun tulosta käytetään verkon opetuksessa
tavoitteena, jolloin ohjelma paranee pelaamalla itseään vastaan.
Näin toimivat go-, shakki- ja shogiohjelmat, jotka ohittivat sekä
ihmiset että käsin viritetyt edeltäjänsä.

```{.dot otsikko="Puuhaun ja opitun mallin työnjako (periaatekuva). Malli ohjaa hakua, ja haun tulos on mallin opetusaineistoa."}
digraph {
  rankdir=LR; nodesep=0.4; ranksep=0.9;
  node [shape=box];
  verkko [label="opittu malli\n(politiikka ja arvo)"];
  haku [label="puuhaku"];
  siirto [label="siirto"];
  verkko -> haku [label="ohjaa, arvioi"];
  haku -> siirto;
  haku -> verkko [label="opetustavoite", constraint=false];
}
```

Sama työnjako toistuu muualla. Opittu heuristiikka ohjaa A\*-hakua tai
rajoiteratkaisijan haarautumista, ja haku takaa, että lopullinen
vastaus toteuttaa ehdot. Robotiikassa opittu havaintomalli tuottaa
tilan, jonka päällä suunnittelija toimii. Kielimallin voi kytkeä
ratkaisijaan niin, että malli kirjoittaa ongelman muotoilun ja
ratkaisija laskee vastauksen; silloin muotoilun oikeellisuus on
edelleen tarkistettava, mutta itse päättely on varmaa.

Yhdistelmissä takuut kulkevat klassisen osan mukana. Jos opittu
heuristiikka ei ole hyväksyttävä, A\* ei enää takaa optimia, mutta
löydetty reitti on silti kelvollinen reitti. Jos arvoverkko erehtyy,
ohjelma pelaa huonommin, mutta jokainen siirto on laillinen. Tämä on
hyvä suunnitteluperiaate: annetaan opitun osan päättää, *mihin työ
kohdistetaan*, ja systemaattisen osan päättää, *mikä kelpaa*.

## Käytännössä

- **Aloita kysymyksestä, mitä vastaukselta vaaditaan.** Jos tarvitaan
  todistus mahdottomuudesta tai optimaalisuudesta, menetelmän täytyy
  olla systemaattinen.
- **Kokeile kahta muotoilua.** Sama ongelma voi olla helppo
  rajoiteongelmana ja vaikea hakuna, tai päinvastoin. Pieni kokeilu
  kertoo enemmän kuin pohdinta.
- **Käytä erikoistuneinta työkalua, joka sopii.** Lyhimmän polun
  algoritmi voittaa yleisen rajoiteratkaisijan, joka voittaa yleisen
  SAT-muotoilun, kun rakenne sopii.
- **Pidä tarkistin erillään.** Ratkaisun kelpoisuuden tarkistava
  funktio on yleensä kymmenen riviä. Aja se jokaiselle vastaukselle,
  tulipa se haulta tai opitulta mallilta.
- **Epäile mallia ennen algoritmia.** Kun optimaalinen ratkaisu
  näyttää väärältä, vika on useimmiten muotoilussa: puuttuva
  rajoite, väärä hinta tai palkkio.

## Itsearviointi

- Osaat muotoilla saman ongelman hakuna, rajoiteongelmana ja
  logiikkana ja vertailla muotoiluja.
- Osaat kertoa kustakin luvun menetelmästä, onko se täydellinen ja
  optimaalinen ja millä ehdoilla.
- Osaat selittää, miksi paikallinen haku tai opittu malli ei voi
  todeta, ettei ratkaisua ole.
- Osaat kuvata, miten puuhaku ja opittu arviointi täydentävät
  toisiaan ja kumpi osa kantaa takuut.
