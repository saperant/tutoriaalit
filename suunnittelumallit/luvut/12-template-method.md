# Template method

**Template method** määrittelee algoritmin rungon (kiinteät vaiheet)
abstraktissa luokassa ja jättää osan vaiheista aliluokkien
täydennettäväksi. Aliluokka ei voi muuttaa rungon järjestystä, vain
yksittäisiä vaiheita.

Käytä, kun monta luokkaa jakaa saman algoritmin mutta eroaa
yksityiskohdissa (esim. raportin muoto).

## Esimerkki: raportin muoto

```{.python tiedosto="esimerkit/12-template.py"}
```

```{.tuloste tiedosto="esimerkit/12-template.odotettu"}
```

`luo` on template method: se kutsuu `otsikko()`- ja `loppu()`-metodeja,
joista `otsikko` on abstrakti ja `loppu` voi jäädä oletukseksi.

## Milloin ei käytetä

Pythonissa composing (funktiot parametreina, dekoraattorit) on usein
kevyempi kuin perintähierarkia. Käytä template methodia, kun vaiheet
ovat aidosti yhteinen runko, ei vain yksi koukku.

## Käytännössä

- Merkitse pakolliset vaiheet `@abstractmethod`-dekoraattorilla.
- Anna vapaaehtoisille vaiheille oletustoteutus, jonka voi ylikirjoittaa.
- Älä anna aliluokan kutsua "takaisin" runkoon — pidä ohjaus
  ylhäältä alas.

## Itsearviointi

- Osaat kirjoittaa template methodin abstraktilla luokalla.
- Osaat erottaa pakollisen vaiheen (`@abstractmethod`) ja
  koukun (oletusmetodi).
- Osaat päättää, milloin funktio parametrina korvaa perinnän.
