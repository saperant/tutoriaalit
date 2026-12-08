# Iterator

**Iterator** antaa tavan käydä kokoelma läpi alkio kerrallaan niin,
että caller ei tunne kokoelman sisäistä rakennetta (lista, puu,
virta). Pythonissa malli on sisäänrakennettu: mikä tahansa olio,
jolla on `__iter__`, käy läpi `for`-silmukassa.

Käytä aina, kun rakennat oman kokoelman — älä paljasta sisäistä
listoja.

## Esimerkki: oma kokoelma

```{.python tiedosto="esimerkit/11-iterator.py"}
```

```{.tuloste tiedosto="esimerkit/11-iterator.odotettu"}
```

Generaattorifunktio (`yield`) tai generaattorilauseke riittää
usein — `__iter__` voi palauttaa sen suoraan, kuten `Lukualue`.

## Milloin ei käytetä

Jos kokoelma on aina pieni ja rakenne on osa käyttöä (esim.
2D-pisteen `x`, `y`), erillinen iteraattori on turha välikerros.

## Käytännössä

- `__iter__` palauttaa iteraattorin; `__next__` antaa seuraavan
  alkion ja heittää `StopIteration` lopussa.
- Generaattori on iterator, jonka tila (paikalliset muuttujat)
  säilyy kutsujen välillä — käytä sitä aina kun mahdollista.
- `itertools` tarjoaa valmiit yhdistelmät (chain, product, groupby).

## Itsearviointi

- Osaat tehdä omasta luokasta iteroitavan `__iter__`-metodilla.
- Osaat kirjoittaa generaattorifunktion `yield`-sanalla.
- Osaat selittää eron iteraattorin ja iteroitavan välillä.
