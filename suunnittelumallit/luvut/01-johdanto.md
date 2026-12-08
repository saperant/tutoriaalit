# Johdanto {.runko-johdanto}

**Suunnittelumalli** on toistuva ratkaisu toistuvaan
suunnitteluongelmaan: nimi, milloin sitä käytetään, mitä se maksaa ja
miten se toteutetaan. Malli ei ole valmis luokka kopioitavaksi vaan
ajattelun työkalu: kun tunnistaa ongelman, tietää jo, mitä kysymyksiä
kannattaa kysyä ja mitä vaihtoehtoja on.

Tämä tutoriaali käy läpi yleisimmät oliopohjaiset suunnittelumallit
käyttäytymis-, rakenne- ja luontimallien luokista. Tavoite ei ole
luetella malleja vaan opettaa tunnistamaan tilanteet, joissa malli
auttaa, ja — yhtä tärkeää — tilanteet, joissa yksinkertaisempi ratkaisu
on parempi.

## Esitiedot ja rajaus

Tutoriaali olettaa taidot *Ohjelmoinnin perusteet (Python)* ja *Python*
(luokat, protokollat, dekoraattorit, moduulit). Esimerkit ovat
Pythonia, mutta mallit ovat kieliriippumattomia; kielikohtaiset
idiomit opetetaan kunkin kielen omassa paketissa.

Rajaukset: laajemmat arkkitehtuurimallit (kerrokset, mikropalvelut)
käsitellään taidoissa *Palveluarkkitehtuurit* ja *Skaalautuvien
järjestelmien suunnittelu*. Mallien väärinkäyttö ja milloin niitä ei
pidä käyttää on luvussa 9.

## Malliluokat

| Luokka | Ongelma | Esimerkkejä tässä tutoriaalissa |
|--------|---------|----------------------------------|
| Käyttäytymismallit | vastuut ja algoritmit olioiden välillä | strategia, tarkkailija, komento, dekoraattori |
| Rakennemallit | olioiden ja luokkien kokoonpano | adapteri, fasadi |
| Luontimallit | olioiden luominen | tehdas, yksinäisolio |

## Historia

Mallit popularisoi "Gang of Four" -kirja *Design Patterns* (Gamma,
Helm, Johnson, Vlissides, 1994), joka luetteloi 23 mallia. Kirjan
mallit on kirjoitettu C++:lla ja Smalltalkilla, mutta ideat ovat
kieliriippumattomia. Myöhemmin on julkaistu myös muita kokoelmia
(esim. *Patterns of Enterprise Application Architecture*, Fowler 2002),
joka keskittyy sovellusarkkitehtuuriin.

## Mikä malli ei ole

Mallilla on kolme osaa, ja pelkkä nimi ei riitä:

1. **Ongelma** toistuvassa muodossa (ei kerran tapahtuva virhe).
2. **Ratkaisun ydin**, ei valmista koodia.
3. **Seuraukset**: mitä malli maksaa (esim. lisääkö se luokan tai
   välittävän kerroksen) ja mitä se mahdollistaa.

Jos ratkaisu ei sovi ongelmaan, se on vain monimutkaisuutta.
