---
title: Sovelluksen konfiguraation hallinta
subtitle: Pikaopas · 12-factor · latausjärjestys · validointi · ympäristöt
---

# Kolme erittelyä

| Asia | Säilytys | Esimerkki |
|------|----------|-----------|
| Koodi | versionhallinta + build | algoritmi, reitti |
| Konfiguraatio | env-muuttujat, tiedosto, ConfigMap | portti, aikakatkaisu, loki |
| Salaisuus | salaisuuksien hallinta, ei koskaan git | salasana, API-avain |

# Latausjärjestys (heikoin → vahvin)

1. oletusarvo koodissa
2. konfiguraatiotiedosto (`config.json`, kehityksessä `.env`)
3. ympäristömuuttuja (`KONFIG_PORTTI=8080`)
4. komentoriviargumentti (`portti=9000`)

# Validointi

- Validoi **käynnistyksessä**, fail fast: `SystemExit` virheellä.
- Virheilmoituksessa kentän nimi ja viallinen arvo.
- Skeema (pydantic / JSON Schema), ei if-ketju koodissa.

# Ympäristöt

- Ympäristö konfiguraatiosta (`KONFIG_YMPARISTO`), ei koodihaarasta.
- Sama build kaikkiin ympäristöihin; konfiguraatio vaihtuu
  käyttöönotossa.
- Ominaisuusliput erikseen (jatkuva toimitus, luku 7).

# Versiointi

- Konfiguraatio (ei salaisuudet) versionhallintaan: diff, review,
  rollout, rollback kuten koodissa.
- Salaisuuksien kierto ei saa vaatia konfiguraatiomuutoksia.
