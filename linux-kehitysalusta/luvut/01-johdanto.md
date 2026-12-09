# Johdanto {.runko-johdanto}

Kehitystyöasema on työkalu, ja sen asetukset kannattaa pitää **koodina**:
silloin uusi kone tai kontti on konfiguroitu muutamassa minuutissa,
asetukset ovat versiohallinnassa ja näkyvät muutoksina, ja "mikä
eroaa oletuksesta" on aina selvillä. Tätä kutsutaan **dotfilesiksi**.

Tämä tutoriaali käy läpi Linux-työaseman kehityskäytön peruspalikat:
editorin, terminaalin ja tmux:n, ssh-avaimet, henkilökohtaiset
toolbox/distrobox-kontit, dotfiles Gitissä ja oman koneen
ylläpidon Ansiblella.

## Esitiedot ja rajaus

Tutoriaali olettaa taidon *Komentorivi ja Linux* (komentotulkki, tiedostot,
prosessit, oikeudet). Esimerkit ovat shell-skriptejä ja
konfiguraatiotiedostoja.

Rajaukset: toistettava, jaettu kehitysympäristö (Dev Containers,
Codespaces) on taidossa *Kehitysympäristöt ja Dev Containers* — tämä
taito on henkilökohtaisesta työasemasta ja sen arjen työkaluista.
Palvelinten konfiguraationhallinta (Ansible fleetille) on taidossa
*Palvelinympäristöt*, luku 8.

## Miksi tämä maksaa vaivaa

- Uusi kone tai kontti: kloonaa dotfiles, aja asennus — valmis.
- "Toimiiko tämä koneeni" ei ole enää kysymys: asetukset ovat
  tiedostossa, ei päässä.
- Muutos on aina commit: mikä muuttui, milloin ja miksi.
