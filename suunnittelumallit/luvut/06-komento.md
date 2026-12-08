# Komento

**Komento** kapseloi pyynnön tai toiminnon olioksi. Olio voidaan
tallentaa, välittää, jonottaa, suorittaa uudelleen ja **perua**.

Käytä, kun toimintoja pitää perua (undo), ajastaa, jonottaa tai
kirjata lokiin (esim. tekstieditori, tehtäväjono, makrot).

## Esimerkki: editori ja peruminen

```{.python tiedosto="esimerkit/06-komento.py"}
```

```{.tuloste tiedosto="esimerkit/06-komento.odotettu"}
```

Jokainen `Komento` tietää sekä `suorita`- että `peru`-toiminnon.
Historia on vain lista komentoja, joten peruminen on `pop` ja
uusiminen (redo) vastaava lista toiseen suuntaan.

## Milloin ei käytetä

Jos toimintoa ei koskaan peruta eikä toisteta, komento-olio on
turha välikerros — suora kutsu riittää.

## Käytännössä

- Komennon pitää olla **pieni ja täydellinen**: sen on tiedettävä
  kaikki, mitä perumiseen tarvitaan (kuten `Poista`-luokan
  `poistettu`-kenttä).
- Sarjallistettava komento (esim. lokiin tai verkkoon) tarvitsee
  myös tilan muodon, ei pelkkiä metodeja.
- Yhdistelmäkomento (makro) koostaa monta komentoa yhdeksi.

## Itsearviointi

- Osaat toteuttaa komennon, joka osaa sekä suorittaa että perua.
- Osaat rakentaa historian, jolla voi perua ja tehdä uudelleen.
- Osaat selittää, miksi peruminen ei voi aina olla "tee vastakohta"
  vaan tarvitsee tallennetun tilan.
