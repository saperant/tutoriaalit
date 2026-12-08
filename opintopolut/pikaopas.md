---
title: Opintopolut
subtitle: Pikaopas · taitopuu, roolit ja tuotantosuunnitelma
---

# Taitopuu yhdellä silmäyksellä

- Jokainen **taitopuu**n solmu on yksi taito; jokaisella valmiilla
  taidolla on oma tutoriaalipakettinsa (hakemisto, PDF, testatut
  esimerkit, kehityskontti).
- `edellyttaa` luettelee vain välittömät esitiedot; polku etenee aina
  tunnetulta pohjalta.
- Valmis taito näkyy kartalla ja taulukoissa merkillä ✓ ja linkittää
  pakettiin; **suunniteltu** taito on olemassa mutta pakettia ei vielä
  ole.

# Rooli valmiiksi

1. Valitse rooli (esim. *web-kehittäjä*) taitopuukartalta.
2. Roolin polku = tavoitteet + kaikkien niiden esitietojen joukko.
3. Valinnaiset syvennykset (esim. *web-sovelluskehykset*) ovat
   vapaaehtoisia.
4. Jaa polku linkkinä tiimille.

# Mistä materiaalit löytyvät

| Mitä | Mistä |
|------|-------|
| Taitopuukartta (interaktiivinen) | https://saperant.github.io/tutoriaalit/ |
| Tutoriaalin PDF | `materiaalit/<paketti>.pdf` samassa osoitteessa |
| Pikaopas (kokeneelle) | `materiaalit/<paketti>-pikaopas.pdf` |
| Esimerkit zip-pakettina + kontti | kartan taitosivulta |
| Lähdekoodi | github.com/saperant/tutoriaalit, hakemisto `<paketti>/` |

# Paikallinen työskentely

```text
make -C opintopolut testaa    # taitopuun tarkistin + README ajan tasalla
make -C opintopolut readme    # generoi README.md taitopuu.toml:sta
make -C opintopolut pdf       # opintopolut.pdf ja opintopolut-pikaopas.pdf
python3 ../yhteiset/taitopuu.py tarkista taitopuu.toml
```

# Muokkaaminen

- Uusi taito tai muutos: muokkaa `taitopuu.toml` (kentät: id, nimi,
  alue, kuvaus, edellyttaa, aiheet, laajuus, testaus, roadmap, amk,
  valmiilla myös tutoriaali), aja `make readme`.
- Tarkistin hylkää syklit, tarpeettomat esitietokaaret, roolittomat
  taidot ja puuttuvat pakettihakemistot.
- Uusi paketti: hakemisto `luvut/`, `esimerkit/`, `metadata.yaml`,
  `Makefile`, `pikaopas.md`, `README.md` ja
  `.devcontainer/<paketti>/devcontainer.json`; ks. `../yhteiset/KIELIPAKETTI.md`.
