---
title: Suunnittelumallit
subtitle: Pikaopas · mallit ja milloin niitä ei käytetä
---

# Mikä malli on

Toistuva ratkaisu toistuvaan ongelmaan: nimi, käyttötilanne, hinta.
Ei valmista koodia kopioitavaksi.

# Mallit yhdellä silmäyksellä

| Malli | Ongelma | Ydin | Pythonissa |
|-------|---------|------|-----------|
| Strategia | algoritmi vaihtuu tilanteen mukaan | yhteinen protokolla, valinta ajossa | funktio riittää usein |
| Tarkkailija | muutos pitää ilmoittaa monelle | lista kuuntelijoita | pelkkä funktio riittää |
| Dekorattori | sama lisätoiminto monessa paikassa | `@`-kääre, `functools.wraps` | `@`-syntaksi |
| Tehdas | luotava olio riippuu avaimesta | rekisteri `dict[str, luokka]` | luokka tai funktio |
| Komento | toiminto pitää perua/jonottaa | olio, jossa `suorita` ja `peru` | ABC + historia |
| Adapteri | rajapinnat eivät sovi yhteen | kääre, joka kääntää kutsun | luokka |
| Fasadi | alijärjestelmä on monimutkainen | yksi yksinkertainen rajapinta | luokka |
| Yksinäisolio | vain yksi ilmentymä sallittu | moduuli ladataan kerran | moduulitason olio |

# Milloin ei käytetä

- Vain kaksi vaihtoehtoa, jotka eivät vaihdu ajossa → ehtolause.
- Toimintoa ei peruta → suora kutsu ilman komento-oliota.
- Yksinäisolio aina kun mahdollista → moduuli tai parametri.

# Nyrkkisäännöt

- Ongelma ensin, malli sen perässä — älä etsi mallia koodiin.
- Kolmas toisto oikeuttaa abstraktion, kaksi ei vielä.
- Refaktoroi kohti mallia äläkä suunnittele sitä etukäteen.
- Malli maksaa aina jotain: luokka, välikerros, epäsuoruus.
