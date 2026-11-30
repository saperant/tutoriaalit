# Visitor

**Visitor** lisää oliorakenteeseen uuden toiminnon niin, että
oliorakenteen luokkia ei tarvitse muuttaa. Toiminto kirjoitetaan
"vierailijaksi", joka käy rakenteen läpi ja saa kunkin solmun
käsiteltäväkseen oman metodinsa kautta (kaksoislähetys, double
dispatch).

Käytä, kun rakenne on vakaa mutta toimintoja tulee paljon ja usein
(esim. syntaksipuu: tarkistus, tulostus, koodingenerointi).

## Esimerkki: lausekkeiden arvo ja tulostus

```{.python tiedosto="esimerkit/09-visitor.py"}
```

```{.tuloste tiedosto="esimerkit/09-visitor.odotettu"}
```

`accept` kutsuu vierailijan oikeaa metodia solmun tyypin mukaan —
tämä on visitor-mallin ydin. Uusi toiminto (esim. tyyppitarkistus)
on uusi luokka, joka toteuttaa `Vieraileva`-protokollan; lausekeluokkia
ei muuteta.

## Milloin ei käytetä

Jos rakenne muuttuu usein, jokainen uusi solmutyyppi pakottaa
muuttamaan kaikkia vierailijoita. Pythonissa `match`-rakenne
luokan yli voi olla kevyempi tapa samaan kuin visitor.

## Käytännössä

- Pythonissa vierailija on usein vain luokka, joka toteuttaa
  protokollan — erillistä "accept"-kutsua ei aina tarvita, jos
  käytetään `match` tai `isinstance`.
- Vierailija voi kerätä tuloksen myös sivuvaikutuksena (esim.
  virhelista), ei vain palautusarvona.
- Pidä vierailijan rajapinta kapeana: vain ne metodit, jotka
  solmutyypit todella tarvitsevat.

## Itsearviointi

- Osaat selittää kaksoislähetyksen ja miksi `accept` tarvitaan.
- Osaat lisätä uuden toiminnon rakenteeseen ilman että muutat
  solmuluokkia.
- Osaat päättää, milloin `match`-rakenne korvaa visitorin.
