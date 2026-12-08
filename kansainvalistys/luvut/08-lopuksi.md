# Lopuksi {.runko-lahteet}

## Nyrkkisäännöt

- Koodissa ei ole käyttöliittymän tekstejä, päivämääriä tai lukuja
  kovakoodattuina — kaikki vaihteleva on luettelossa tai muotoilijassa.
- Teksti on Unicodea; normalisoi rajalla ja käytä `casefold()`
  vertailuun.
- Monikot, päivämäärät, ajat, luvut ja valuutat muotoillaan
  alueen säännöillä (CLDR/ICU), ei käsin.
- Raha käsitellään `Decimal`-tyypillä tai sentteinä, ei liukuluvuilla.
- Kieli neuvotellaan (`Accept-Language`) ja sen saa vaihtaa käsin.

## Harjoitustehtävät

1. Laajenna `03-luettelo.py` niin, että puuttuva avain tuotannossa
   palauttaa oletusviestin, mutta kehityksessä (esim. ympäristömuuttuja
   `KEHITYS=1`) tulostaa varoituksen stderr:iin.
2. Toteuta `05-aika.py`-tyylinen esimerkki, joka tulostaa saman
   UTC-hetken Helsingissä, Lontoossa ja Tokiossa.
3. Kirjoita `07-neuvottelu.py`:n `valitse`-funktiolle testi, joka
   tarkistaa, että `fi-FI` valitsee `fi`-version ja että
   `* ;q=0.1` ei voita `fi;q=0.9`:ää.

## Lähteet

- Unicode-standardi ja `unicodedata`-moduuli (Pythonin dokumentaatio).
- CLDR (Unicode Common Locale Data Repository): monikko- ja
  muotoilusäännöt, `cldr.unicode.org`.
- BCP 47 (RFC 5646): kielitunnisteet, esim. `fi-FI`, `zh-Hant`.
- ICU MessageFormat: monikot ja valinnat yhdessä viestissä.
- IETF: `Accept-Language`-otsake (RFC 9110, luku 12.5.4).
- MDN: `Intl`-rajapinta selaimessa (NumberFormat, DateTimeFormat).
