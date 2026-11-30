# Suunnittelumallit

Toistuvat ratkaisut toistuviin suunnitteluongelmiin: strategia,
tarkkailija, dekorattori, tehdas, komento, adapteri, fasadi ja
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
4. Dekorattori – toiminnallisuus funktion ympärille
5. Tehdas – olioiden luominen avaimen perusteella
6. Komento – toiminto olioksi, peruminen ja uudelleenajo
7. Adapteri ja fasadi – yhteensopimattomat rajapinnat yhteen
8. Yksinäisolio ja moduuli – jaettu tila harkiten
9. Lopuksi – milloin mallia ei käytetä, harjoitustehtävät ja lähteet

## Esimerkit

Hakemistossa `esimerkit/` yksi ajettava esimerkki lukuja kohden
(`02-strategia.py` … `08-yksinolio.py`), jokaisella odotettu tuloste
(`.odotettu`-tiedosto):

```text
make -C suunnittelumallit testaa                  # sama kuin CI
python3 suunnittelumallit/esimerkit/02-strategia.py
```

Lisenssi: CC BY-SA 4.0.
