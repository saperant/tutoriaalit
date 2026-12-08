# Lopuksi {.runko-lahteet}

## Nyrkkisäännöt

- Konfiguraatio erotetaan koodista ja salaisuuksista; salaisuudet eivät
  koskaan versionhallintaan.
- Latausjärjestys on kiinteä: oletus < tiedosto < ympäristömuuttuja <
  argumentti.
- Validoi käynnistyksessä (fail fast) ja kerro virheessä kenttä ja arvo.
- Ympäristö vaikuttaa konfiguraatioon, ei koodihaaroihin; sama build
  kulkee kaikkiin ympäristöihin.
- Konfiguraatio versioidaan ja muutokset tarkistetaan kuten koodi.

## Harjoitustehtävät

1. Lisää `03-lataus.py`-esimerkkiin uusi kenttä `aikakatkaisu_ms`
   (oletus 5000) ja sen ympäristömuuttujatuki `KONFIG_AIKAKATKAISU_MS`.
2. Kirjoita `04-validointi.py`-tyylinen skeema, joka vaatii
   pakollisen kentän `tietokanta_osoite` ja pysäyttää käynnistyksen,
   jos se puuttuu.
3. Tee konfiguraatiotiedostot `config/kehitys.json` ja
   `config/tuotanto.json` omaan esimerkkisovellukseesi ja aja
   sovelluksen käynnistys molemmilla.

## Lähteet

- 12factor.net, III Config: konfiguraatio ympäristössä.
- The Twelve-Factor App -kirja (Adam Wiggins ym.).
- `python-dotenv` (kehityksen `.env`-lataus), pydantic / JSON Schema
  (skeemavalidointi).
- Taito *Tietoturva kehitystyössä*, luku 3 (salaisuuksien hallinta).
- Taito *Palvelinympäristöt*, luku 8 (Ansible palvelinten
  konfiguraationhallinnassa).
