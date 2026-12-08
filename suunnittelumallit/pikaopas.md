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
| Dekoraattori | sama lisätoiminto monessa paikassa | `@`-kääre, `functools.wraps` | `@`-syntaksi |
| Tehdas | luotava olio riippuu avaimesta | rekisteri `dict[str, luokka]` | luokka tai funktio |
| Komento | toiminto pitää perua/jonottaa | olio, jossa `suorita` ja `peru` | ABC + historia |
| Adapteri | rajapinnat eivät sovi yhteen | kääre, joka kääntää kutsun | luokka |
| Fasadi | alijärjestelmä on monimutkainen | yksi yksinkertainen rajapinta | luokka |
| Yksinäisolio | vain yksi ilmentymä sallittu | moduuli ladataan kerran | moduulitason olio |
| Visitor | uusi toiminto oliopuuhun | kaksoislähetys `accept` | protokolla + vierailijaluokka |
| State | käytös vaihtuu tilan mukaan | tilaolio vaihtuu | pieni ABC, ei if-ketjua |
| Memento | tilan voi palauttaa | tila kaapataan olioon | kapseloitu snapshot |
| Iterator | läpikäynti tuntematta rakennetta | `__iter__` / `yield` | generaattori riittää |
| Template method | algoritmin runko kiinteä | abstrakti luokka + koukut | `@abstractmethod` |
| Chain of resp. | käsittelijä ei etukäteen tiedossa | ketju välittää eteenpäin | `seuraava`-viite |
| Mediator | oliot eivät tunne toisiaan | välittäjä jakaa viestit | yksi keskitetty olio |
| Proxy | pääsyä kontrolloidaan | sama rajapinta, lazy | proxy-olio |
| Bridge | abstraktio ja toteutus erillään | yhdistetään rajapinnalla | konstruktorin parametri |
| Composite | lehti ja kooste sama rajapinta | rekursiivinen rakenne | yhteinen ABC |

# Milloin ei käytetä

- Vain kaksi vaihtoehtoa, jotka eivät vaihdu ajossa → ehtolause.
- Toimintoa ei peruta → suora kutsu ilman komento-oliota.
- Yksinäisolio aina kun mahdollista → moduuli tai parametri.

# Nyrkkisäännöt

- Ongelma ensin, malli sen perässä — älä etsi mallia koodiin.
- Kolmas toisto oikeuttaa abstraktion, kaksi ei vielä.
- Refaktoroi kohti mallia äläkä suunnittele sitä etukäteen.
- Malli maksaa aina jotain: luokka, välikerros, epäsuoruus.
