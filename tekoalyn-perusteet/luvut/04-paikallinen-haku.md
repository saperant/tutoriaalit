# Paikallinen haku

Monessa ongelmassa polulla ei ole väliä, vain lopputuloksella.
Työvuorolistassa, piirilevyn sijoittelussa tai kuningatarongelmassa
kysytään kelvollista tai mahdollisimman hyvää asetelmaa, ei sitä,
missä järjestyksessä siihen päädyttiin. Silloin voidaan luopua
hakupuusta kokonaan: pidetään muistissa yksi ehdokas ja parannetaan
sitä pienin muutoksin.

## Maisema

Paikallinen haku (*local search*) tarvitsee kolme asiaa: tilan, joka
on täydellinen ehdokasratkaisu, **naapuruston** eli tilat, joihin
yhdellä pienellä muutoksella päästään, ja **kohdefunktion**, joka
kertoo ehdokkaan hyvyyden. Kun kohdefunktio ajatellaan korkeutena,
tilat muodostavat maiseman, jossa etsitään matalinta kohtaa (tai
korkeinta, jos funktio on hyöty eikä kustannus).

Esimerkkinä on kahdeksan kuningattaren ongelma: kahdeksan kuningatarta
pitää asettaa shakkilaudalle niin, ettei mikään uhkaa toista. Tilassa
jokaisessa sarakkeessa on yksi kuningatar, naapuri saadaan siirtämällä
yhtä kuningatarta sarakkeessaan, ja kohdefunktio on toisiaan uhkaavien
parien määrä:

```{.python tiedosto="esimerkit/04-kuningattaret.py" osa="energia"}
```

Tiloja on $8^8 \approx 1{,}7 \cdot 10^7$ ja jokaisella 56 naapuria.
Muistia kuluu yhden tilan verran riippumatta ongelman koosta, ja se on
paikallisen haun tärkein etu.

## Mäenkiipeily

**Mäenkiipeily** (*hill climbing*) siirtyy aina parhaaseen naapuriin
ja pysähtyy, kun mikään naapuri ei ole nykyistä parempi.

```{.python tiedosto="esimerkit/04-kuningattaret.py" osa="kiipeily"}
```

Algoritmi on ahne, ja siinä on sen heikkous. Se pysähtyy
**paikalliseen minimiin**, tilaan, jonka kaikki naapurit ovat
huonompia, vaikka ratkaisu olisi muutaman siirron päässä harjanteen
takana. **Tasangolla** naapurit ovat yhtä hyviä kuin nykyinen tila,
eikä algoritmi tiedä, mihin suuntaan jatkaa. Kolmesataa satunnaista
alkutilaa:

```{.python tiedosto="esimerkit/04-kuningattaret.py" osa="koe"}
```

```{.tuloste tiedosto="esimerkit/04-kuningattaret.odotettu" rivit="1-4"}
```

Pelkkä kiipeily onnistuu vain 15 prosentissa ajoista, mutta jokainen
ajo kestää keskimäärin kolme askelta. Kun sallitaan sata peräkkäistä
sivuaskelta yhtä hyvään naapuriin, tasangot ylittyvät ja 96 prosenttia
ajoista päätyy ratkaisuun.

## Uudelleenkäynnistys

Halvin lääke paikallisiin minimeihin on yrittää uudestaan toisesta
alkutilasta:

```{.python tiedosto="esimerkit/04-kuningattaret.py" osa="uudelleen"}
```

```{.tuloste tiedosto="esimerkit/04-kuningattaret.odotettu" rivit="5-5"}
```

Jos yksi yritys onnistuu todennäköisyydellä $p$, yritysten määrä
noudattaa geometrista jakaumaa ja sen odotusarvo on $1/p$. Mitatulla
onnistumisosuudella 0,15 odotus on 6,7 yritystä, ja koe antoi 6,9.
Uudelleenkäynnistys tekee kiipeilystä todennäköisyysmielessä
täydellisen: ratkaisu löytyy lopulta todennäköisyydellä 1, jos
sellainen on. Sitä, ettei ratkaisua ole, paikallinen haku ei voi
koskaan todeta.

## Simuloitu jäähdytys

**Simuloitu jäähdytys** (*simulated annealing*) pääsee paikallisesta
minimistä hyväksymällä välillä huonomman siirron. Se arpoo naapurin
ja hyväksyy parannuksen aina. Huononnuksen, joka kasvattaa
kohdefunktiota määrällä $\Delta > 0$, se hyväksyy todennäköisyydellä
$$P(\text{hyväksy}) = e^{-\Delta / T},$$
missä $T$ on **lämpötila**. Kuumana haku kulkee lähes satunnaisesti
ja ylittää harjanteet; lämpötilan laskiessa se muuttuu
mäenkiipeilyksi. Suuri huononnus on aina epätodennäköisempi kuin
pieni.

```{.python tiedosto="esimerkit/04-kuningattaret.py" osa="jaahdytys"}
```

![Sama alkutila kahdella menetelmällä. Mäenkiipeily pysähtyy neljän
askelen jälkeen paikalliseen minimiin. Simuloitu jäähdytys hyväksyy
aluksi huononnuksia ja löytää ratkaisun, kun lämpötila (katkoviiva)
on laskenut.](kuvat/jaahdytys.png){width=58%}

Kokeessa jäähdytys ratkaisi 97 prosenttia tapauksista ilman
uudelleenkäynnistystä, mutta käytti siihen keskimäärin 891 askelta.
Askel on halpa, sillä se arvioi yhden naapurin eikä kaikkia 56:ta.
**Jäähdytysaikataulu** ratkaisee tuloksen: tässä lämpötila kerrotaan
joka askeleella luvulla 0,995. Liian nopea jäähdytys jäätyy
ensimmäiseen kuoppaan, liian hidas tuhlaa aikaa satunnaiskävelyyn.
Alkulämpötilassa 2 yhden parin huononnus hyväksytään
todennäköisyydellä $e^{-1/2} \approx 0{,}61$. Jatkuvien muuttujien
vastine on gradienttimenetelmä, taidon *Koneoppiminen* perustyökalu.

## Käytännössä

- **Valitse naapurusto huolella.** Hyvä naapurusto on pieni ja
  yhdistää koko avaruuden. Laske kohdefunktion muutos, älä koko
  arvoa: askel nopeutuu kertaluokilla.
- **Aloita yksinkertaisimmasta.** Mäenkiipeily sivuaskelilla ja
  uudelleenkäynnistyksillä on usein riittävä.
- **Muista, mitä ei luvata.** Paikallinen haku ei takaa parasta
  ratkaisua eikä osaa osoittaa, ettei ratkaisua ole.

## Itsearviointi

- Osaat muotoilla ongelman paikalliselle haulle: tila, naapurusto ja
  kohdefunktio.
- Osaat selittää paikallisen minimin ja tasangon ja kaksi tapaa
  päästä niistä yli.
- Osaat toteuttaa simuloidun jäähdytyksen ja perustella
  hyväksymistodennäköisyyden ja jäähdytysaikataulun valinnan.
- Osaat arvioida uudelleenkäynnistysten odotetun määrän
  onnistumisosuudesta.
