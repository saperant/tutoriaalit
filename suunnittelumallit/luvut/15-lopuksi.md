# Lopuksi {.runko-lahteet}

## Milloin mallia ei käytetä

Mallin tunnistaa toistuvasta ongelmasta, ei päinvastoin. Jos
kirjoitat koodia ja huomaat etsiväsi sopivaa mallia, ongelma ei
todennäköisesti ole toistuva — älä pakota mallia.

- **YAGNI**: älä toteuta "mahdollista tulevaa tarvetta" varten.
- **Kaksi kertaa ei vielä ole toistuva**: kolmas kerta vasta
  oikeuttaa abstraktion.
- **Yksinkertaisin ratkaisu, joka toimii**, voittaa elegantin mutta
  raskaan rakenteen.

## Nyrkkisäännöt

- Nimeä ongelma ensin; malli tulee sen perässä, ei ennen sitä.
- Malli maksaa aina jotain (luokka, välikerros, indirection) —
  vertaa hintaa ongelman toistuvuuteen.
- Pythonissa funktiot, moduulit ja dekoraattorit korvaavat usein
  olio-pohjaisen mallin kevyemmin.
- Refaktoroi kohti mallia: kun sama rakenne toistuu, nosta se
  näkyväksi — älä suunnittele sitä etukäteen.

## Harjoitustehtävät

1. Toteuta `Välimuisti`-dekoraattori, joka palauttaa välimuistista
   saman argumentin kutsut ja laskee, montako kertaa funktio oikeasti
   ajettiin.
2. Lisää `06-komento.py`-editoriin `Redo`-toiminto: peru-komennon voi
   kumota, kunnes uusi komento katkaisee ketjun.
3. Kirjoita tehdas, joka luo lokittajia (teksti/tiedosto/json) merkkijonon
   perusteella, ja testaa, että tuntematon muoto heittää
   `ValueError`-virheen.
4. Lisää `09-visitor.py`-lausekkeisiin `Kertolasku`-solmu ja kaksi
   vierailijaa (laskija ja tulostaja), jotka osaavat sen.

## Lähteet

- Gamma, Helm, Johnson, Vlissides: *Design Patterns: Elements of
  Reusable Object-Oriented Software* (1994), "Gang of Four".
- Fowler: *Patterns of Enterprise Application Architecture* (2002).
- Freeman & Freeman: *Head First Design Patterns* (päivitetty painos).
- Pythonin dokumentaatio: `functools.wraps`, `typing.Protocol`,
  moduulien välimuisti (`sys.modules`).
