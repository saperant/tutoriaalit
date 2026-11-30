# Proxy, bridge ja composite

Kolme rakennemallia, jotka kaikki käärivät olioita:

- **Proxy** kontrolloi pääsyä toiseen olioon (lazy loading, välimuisti,
  oikeustarkistus, etäolio).
- **Bridge** erottaa abstraktion sen toteutuksesta, jotta molemmat
  voivat vaihdella itsenäisesti.
- **Composite** käsittelee yksittäistä oliota ja oliokoostetta
  samalla rajapinnalla (esim. tiedostojärjestelmä, käyttöliittymäpuu).

## Esimerkki: lazy proxy

```{.python tiedosto="esimerkit/14-proxy.py"}
```

```{.tuloste tiedosto="esimerkit/14-proxy.odotettu"}
```

Proxy toteuttaa saman protokollan kuin oikea olio, mutta luo sen vasta
ensimmäisellä käyttökerralla.

## Esimerkki: bridge

```{.python tiedosto="esimerkit/14-bridge.py"}
```

```{.tuloste tiedosto="esimerkit/14-bridge.odotettu"}
```

`Kaukosadin` (abstraktio) toimii minkä tahansa `Laite`-toteutuksen
kanssa — abstraktio ja toteutus eivät tunne toistensa luokkia.

## Esimerkki: composite

```{.python tiedosto="esimerkit/14-composite.py"}
```

```{.tuloste tiedosto="esimerkit/14-composite.odotettu"}
```

`Tiedosto` ja `Hakemisto` toteuttavat saman `Solmu`-rajapinnan, joten
koko lasketaan rekursiivisesti ilman että kutsuja tietää, onko solmu
lehti vai oksa.

## Milloin ei käytetä

Proxy ilman todellista tarvetta (lataus, suojaus) on turha välikerros.
Bridge kahdella luokalla on pelkkä rajapinta. Composite ilman
rekursiivista rakennetta on turha.

## Käytännössä

- Proxy: sama rajapinta kuin kohteella; ero näkyy vain
  suorituskyvyssä tai oikeuksissa.
- Bridge: mieti ensin, tarvitseeko abstraktio todella vaihtua
  ajossa — usein pelkkä rajapinta riittää.
- Composite: anna koosteelle samat metodit kuin yksittäiselle
  oliolle; lisää tarvittaessa koostekohtaiset (lisää, poista).

## Itsearviointi

- Osaat toteuttaa lazy-loading-proxyn, joka luo kohteen vasta
  tarvittaessa.
- Osaat erottaa bridge- ja adapterimallin (bridge suunnitellaan
  etukäteen, adapteri sovittaa jälkikäteen).
- Osaat rakentaa puurakenteen, jossa lehti ja kooste ovat samaa
  tyyppiä.
