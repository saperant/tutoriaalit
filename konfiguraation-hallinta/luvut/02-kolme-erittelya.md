# Koodi, konfiguraatio ja salaisuudet

Kolme asiaa, jotka pitää pitää erillään:

| Asia | Muuttuu | Missä säilytetään | Esimerkki |
|------|---------|-------------------|-----------|
| Koodi | kehityksessä | versionhallinta, build | algoritmi, reitti |
| Konfiguraatio | käyttöönotossa/ympäristössä | env, konfiguraatiotiedosto, ConfigMap | portti, aikakatkaisu, loki |
| Salaisuus | harvoin, kierrätettynä | salaisuuksien hallinta (Vault, K8s Secret) | salasana, API-avain |

## Esimerkki

```{.python tiedosto="esimerkit/02-erottelu.py"}
```

```{.tuloste tiedosto="esimerkit/02-erottelu.odotettu"}
```

Huomaa viimeinen rivi: sovellus ei tulosta salaisuutta, vain sen,
onko se asetettu. Salaisuutta ei saa kirjoittaa lokiin eikä
virheilmoitukseen.

## Käytännössä

- Konfiguraatio luetaan aina käynnistyksessä, ei hajautetusti
  koodin keskeltä (`os.environ` yhdessä paikassa).
- Salaisuudet luetaan salaisuuksien hallinnasta (ks. taito
  *Tietoturva kehitystyössä*), ei konfiguraatiotiedostosta.
- "Konfiguraatio" ei tarkoita asetustiedostoa, joka kopioidaan
  käsin — se on osa käyttöönottoa.

## Itsearviointi

- Osaat erottaa koodin, konfiguraation ja salaisuuden ja sanoa, missä
  kutakin säilytetään.
- Osaat lukea konfiguraation yhdessä paikassa käynnistyksessä.
- Osaat selittää, miksi salaisuutta ei saa tulostaa lokiin.
