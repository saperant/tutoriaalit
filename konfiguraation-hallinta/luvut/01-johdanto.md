# Johdanto {.runko-johdanto}

**Konfiguraatio** on kaikki, mikä muuttuu käyttöönotossa tai
ympäristössä mutta ei kuulu ohjelman logiikkaan: portit, osoitteet,
aikakatkaisut, lippujen arvot, lokitaso. Hyvä konfiguraatio voidaan
vaihtaa ilman uudelleenrakentamista — ja väärä konfiguraatio ei saa
kaataa sovellusta salaperäisesti vasta ensimmäisessä käytössä.

Tämä tutoriaali käy läpi sovelluksen konfiguraation hallinnan
käytännöt: konfiguraation erottaminen koodista ja salaisuuksista,
latausjärjestys, validointi käynnistyksessä, ympäristöt sekä
konfiguraation versiointi ja muutosten tarkistus.

## Esitiedot ja rajaus

Tutoriaali olettaa taidot *Taustapalvelut* (konfiguraatio
palvelinpuolella), *Tietoturva kehitystyössä* (salaisuuksien hallinta)
ja *Kontit ja pilvi-infrastruktuuri* (ympäristömuuttujat, ConfigMap ja
Secret). Esimerkit ovat Pythonia.

Rajaukset: **palvelinten** konfiguraationhallinta (Ansible, imageiden
koventaminen) on taidossa *Palvelinympäristöt*. Ominaisuusliput
(feature flags) ja niiden julkaisu ovat taidossa *Jatkuva integraatio
ja toimitus*, luku 7. Tässä keskitytään sovelluksen omaan
konfiguraatioon.

## 12-factor

The Twelve-Factor App -periaatteet (12factor.net) määrittelevät
konfiguraation käytännöt: konfiguraatio säilytetään **ympäristössä**
(env-muuttujat), ei koodissa; salaisuudet eivät kuulu samaan paikkaan
kuin tavallinen konfiguraatio; konfiguraatio voi vaihtua
käyttöönottojen välillä ilman koodimuutoksia.
