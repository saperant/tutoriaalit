# Konfiguraation versiointi ja muutosten tarkistus

Konfiguraatio (paitsi salaisuudet) kuuluu **versionhallintaan** omana
hakemistona tai tiedostona (`config/`, `deploy/`). Silloin muutokset
näkyvät diffissä, ne menevät review'n kautta ja niitä voi palata
takaisin (`git revert`) kuten koodinkin.

```text
$ git diff deploy/tuotanto.env
- PORTTI=8080
+ PORTTI=8090
```

## Käytännössä

- Salaisuudet eivät koskaan versionhallintaan — vain viittaukset
  (esim. `VAULT_ADDR`, avaimen nimi).
- Konfiguraation muutos voi vaatia sovelluksen uudelleenkäynnistyksen
  tai jopa uudelleenrakentamisen — dokumentoi, kumpi.
- Muutokset julkaistaan samalla tavalla kuin koodi: pieni muutos,
  tarkistus, rollout, tarkkailu. Konfiguraatiomuutoksesta voi tehdä
  myös rollbackin ilman uutta julkaisua.
- Salaisuuksien kierto (rotation) ei saa vaatia konfiguraatiomuutoksia
  — sovellus lukee salaisuuden dynaamisesti.

## Itsearviointi

- Osaat selittää, miksi konfiguraatio kuuluu versionhallintaan mutta
  salaisuudet eivät.
- Osaat kuvata konfiguraatiomuutoksen julkaisupolun (diff → review →
  rollout → rollback).
- Osaat erottaa konfiguraation, joka vaatii käynnistyksen, ja sen,
  joka luetaan lennosta.
