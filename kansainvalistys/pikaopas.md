---
title: Kansainvälistys ja lokalisaatio
subtitle: Pikaopas · i18n/l10n · Unicode · CLDR · ajat ja raha · kielineuvottelu
---

# Periaate

Koodissa ei ole käyttöliittymän tekstejä, päivämääriä tai lukuja
kovakoodattuina. Kaikki vaihteleva on luettelossa tai muotoilijassa.

# Pikaohjeet

| Asia | Tee näin | Älä tee näin |
|------|----------|--------------|
| Merkistö | UTF-8, normalisoi NFC rajalla | tavujen käsittely, `lower()` vertailuun |
| Vertailu | `casefold()` | `lower()` käyttäjän syötteelle |
| Tekstit | viestiluettelo avaimilla + parametrit | teksti avaimena, kielioppi parametreissa |
| Monikko | CLDR/ICU `plural` | `+"s"` / `+"a"` |
| Päivämäärä | ISO 8601 + aikavyöhyke, UTC tallenna | `f"{p}.{k}.{v}"` |
| Raha | `Decimal` tai sentit | `float` rahalle |
| Muotoilu | `Intl.NumberFormat` / ICU | käsin koottu muoto |
| Kieli | neuvottele `Accept-Language`, salli vaihto | arvaus IP:stä |

# Avainkäsitteet

- **i18n** = suunnittelu niin, että kielet ja alueet toimivat;
  **l10n** = käännökset ja aluekohtaiset yksityiskohdat.
- **NFC/NFD**: sama merkki voi olla eri koodattu — normalisoi ennen
  vertailua.
- **CLDR**: monikko- ja muotoilusäännöt kielikohtaisesti.
- **BCP 47**: kielitunnisteet (`fi`, `fi-FI`, `zh-Hant`).
- **Accept-Language**: `fi-FI,fi;q=0.9,en;q=0.8` — q-arvo on painoarvo.
