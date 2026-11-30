# Monikot ja kielikohtaiset säännöt

"1 result, 3 results" ei käänny suomeksi "1 tulos, 3 tulosta"
säännöllisesti: suomessa ja monessa kielessä on enemmän kuin kaksi
muotoa (yksi / muut / nolla), ja arabian kielessä kuusi. Säännöt ovat
**CLDR**-standardissa (Unicode Common Locale Data Repository).

## Esimerkki: yksinkertainen monikkosääntö

```{.python tiedosto="esimerkit/04-monikko.py"}
```

```{.tuloste tiedosto="esimerkit/04-monikko.odotettu"}
```

Esimerkki on yksinkertaistettu: CLDR:ssä suomen `one`- ja `other`-muodot
ovat "1 tuloste" ja "{määrä} tulostetta" (partitiivi), ja arabian
`zero`/`one`/`two`/`few`/`many`/`other` kattavat kuusi muotoa.

## Käytännössä

- Älä rakenna monikkoa merkkijonomanipulaatiolla (`+ "a"`, `+ "s"`)
  — käytä alustan viestiä, jossa on monikkomuodot (ICU MessageFormat:
  `{maara, plural, one {# tulos} other {# tulostetta}}`).
- Monikkomuoto pitää valita **kielikohtaisesti**, ei määrän
  merkkijonomuodosta.
- Myös sukupuoli voi vaikuttaa viestiin (CLDR `select`); käytä sitä
  vain kun se on tarpeen.

## Itsearviointi

- Osaat selittää, miksi monikko ei ole merkkijonojen liittämistä.
- Osaat nimetä CLDR:n monikkomuodot ja käyttää oikeaa kieltä.
- Osaat valita viestin, jossa määrä ja substantiivi ovat samassa
  viestissä, ei erillisissä.
