# State ja memento

**State** siirtää tilasta riippuvan käytöksen omiin luokkiinsa: olio
vaihtaa tilaolioaan, ja kutsut ohjautuvat eri tavalla eri tilassa.
**Memento** kaappaa olion sisäisen tilan niin, että sen voi palauttaa
myöhemmin (esim. peruminen).

Käytä statea, kun olio käyttäytyy eri tavalla eri tilanteissa ja
tiloja on rajallinen joukko (esim. tilaus: luotu, maksettu,
toimitettu). Käytä mementoa, kun tarvitset palautuspisteen.

## Esimerkki: dokumentin tila

```{.python tiedosto="esimerkit/10-state.py"}
```

```{.tuloste tiedosto="esimerkit/10-state.odotettu"}
```

`Dokumentti` ei sisällä if-ketjua tiloista — tilaolio päättää, mitä
`julkaise` tekee.

## Esimerkki: tilan palautus

```{.python tiedosto="esimerkit/10-memento.py"}
```

```{.tuloste tiedosto="esimerkit/10-memento.odotettu"}
```

Memento-olio (`Tila`) kapseloi tilan niin, ettei sitä voi muokata
ulkopuolelta — Pythonissa tämä on sopimus, ei pakotus.

## Milloin ei käytetä

Jos tiloja on vain kaksi ja siirtymät ovat yksinkertaisia, boolean tai
enum riittää. Memento voi kuluttaa muistia — rajoita tallennettujen
tilojen määrä (esim. vain N viimeistä).

## Käytännössä

- State-luokat voivat olla pieniä ja tilattomia; olio viittaa
  kulloiseenkin tilaan.
- Memento ei saa paljastaa oliota, jonka tilan se kaappasi —
  kapselointi on mallin ydin.
- `06-komento`-luku näytti toisen tavan perumiseen: komento tietää
  itse, miten se perutaan.

## Itsearviointi

- Osaat korvata tilojen if-ketjun state-olioilla.
- Osaat toteuttaa yksinkertaisen memento-palautuksen.
- Osaat valita komennon ja mementon välillä perumiseen.
