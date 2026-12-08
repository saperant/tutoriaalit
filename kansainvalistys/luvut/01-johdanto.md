# Johdanto {.runko-johdanto}

**Kansainvälistys** (internationalization, *i18n*) tarkoittaa, että
ohjelma suunnitellaan toimimaan eri kielillä ja alueilla.
**Lokalisaatio** (*l10n*) on sen käytännön toteutus: käännökset,
päivämäärät, luvut ja muut aluekohtaiset yksityiskohdat. Kirjainyhdistelmä
tulee sanoista: i + 18 kirjainta + n.

Tavoitteena ei ole kääntää ohjelmaa 40 kielelle vaan rakentaa niin,
että uuden kielen lisääminen ei vaadi koodin muuttamista — eikä
yksikään kieli riko ohjelmaa (ääkköset, oikealta vasemmalle kirjoittavat
kielet, eri kalenterit).

## Esitiedot ja rajaus

Tutoriaali olettaa taidot *Ohjelmoinnin perusteet (Python)*, *Python*
ja *Tietoverkot* (HTTP-otsakkeet, kuten `Accept-Language`). Esimerkit
ovat Pythonia; selainpuolella vastaavat rajapinnat ovat JavaScriptin
`Intl`-kirjasto. Käännösten tekeminen ja käännöstoimistot eivät kuulu
tähän — tämä on tekninen perusta, jolle käännökset rakennetaan.

Rajaukset: saavutettavuus (mm. kielimääritteet) on taidossa *HTML ja
CSS*; web-kehysten kielikohtaiset kirjastot (react-intl, vue-i18n)
opetellaan kehyksen omasta dokumentaatiosta.

## Missä kansainvälistys näkyy

| Kohde | Esimerkki | Luku |
|-------|-----------|------|
| Merkistö ja teksti | UTF-8, normalisointi, kirjainkoko | 2 |
| Käyttöliittymän tekstit | viestiluettelot, parametrit | 3 |
| Monikot ja sukupuoli | "1 tulos" / "3 tulosta" | 4 |
| Päivämäärät ja ajat | aikavyöhykkeet, kesäaika | 5 |
| Luvut ja raha | desimaalipilkku, valuutta | 6 |
| Kielivalinta | `Accept-Language`, BCP 47 | 7 |

## Periaate

Koodissa ei ole käyttöliittymän tekstejä eikä päivämääriä merkkijonoina
kovakoodattuina. Kaikki vaihteleva menee yhteen paikkaan (luettelo,
muotoilija), ja koodi kysyy muotoilijalta.
