# Suunnittelumallit

Toistuvat ratkaisut toistuviin suunnitteluongelmiin: strategia,
tarkkailija, dekoraattori, tehdas, komento, adapteri, fasadi ja
yksinäisolio — ja milloin yksinkertaisempi ratkaisu on parempi. Valmis
dokumentti:
[suunnittelumallit.pdf](https://saperant.github.io/tutoriaalit/materiaalit/suunnittelumallit.pdf),
pikaopas:
[suunnittelumallit-pikaopas.pdf](https://saperant.github.io/tutoriaalit/materiaalit/suunnittelumallit-pikaopas.pdf).

Esitiedot: taito *Python*.

## Sisältö

1. Johdanto – mikä suunnittelumalli on ja mikä ei
2. Strategia – vaihtoehtoiset algoritmit ajonaikaisesti
3. Tarkkailija – yhden-moneen-ilmoitukset
4. Dekoraattori – toiminnallisuus funktion ympärille
5. Tehdas – olioiden luominen avaimen perusteella
6. Komento – toiminto olioksi, peruminen ja uudelleenajo
7. Adapteri ja fasadi – yhteensopimattomat rajapinnat yhteen
8. Yksinäisolio ja moduuli – jaettu tila harkiten
9. Visitor – uusi toiminto oliopuuhun kaksoislähetyksellä
10. State ja memento – tilaolio ja tilan palautus
11. Iterator – oma kokoelma ja generaattorit
12. Template method – algoritmin runko ja koukut
13. Chain of responsibility ja mediator – ketju ja välittäjä
14. Proxy, bridge ja composite – kääre, erotus ja puurakenne
15. Lopuksi – milloin mallia ei käytetä, harjoitustehtävät ja lähteet

## Esimerkit

Hakemistossa `esimerkit/` yksi ajettava esimerkki lukuja kohden
(`02-strategia.py` … `14-composite.py`), jokaisella odotettu tuloste
(`.odotettu`-tiedosto):

```text
make -C suunnittelumallit testaa                  # sama kuin CI
python3 suunnittelumallit/esimerkit/02-strategia.py
```

Lisenssi: CC BY-SA 4.0.
