# Oma kone Ansiblella

Kun dotfiles kasvaa tai konetta konfiguroidaan enemmän (paketit,
palvelut, käyttäjät), pelkkä asennusskripti ei riitä. **Ansible**
kuvaa halutun tilan deklaratiivisesti: playbook sanoo *mikä* pitää
olla, Ansible päättää *miten* sinne päästään — ja ajaa vain muutokset.

## Esimerkki: oma työasema

```{.yaml tiedosto="esimerkit/omat.yml"}
```

Ajo:

```text
ansible-playbook -i localhost, -c local omat.yml --ask-become-pass
```

Idempotenssi tarkoittaa, että saman playbookin voi ajaa uudelleen ja
uudelleen: jos kaikki on jo kunnossa, ei tapahdu mitään.

## Käytännössä

- `hosts: localhost` + `connection: local` ajaa omalla koneella ilman
  ssh:ta.
- `--check` (dry run) näyttää mitä muuttuisi; `--diff` näyttää diffit.
- Playbook kuuluu dotfiles-repoon; salaisuudet Ansible Vaultiin
  (`ansible-vault`), ei repoon.
- Palvelinten laajamittainen hallinta (Ansible fleetille, inventory,
  roolit) on taidossa *Palvelinympäristöt*, luku 8.

## Itsearviointi

- Osaat kirjoittaa playbookin, joka asentaa paketit ja kopioi
  dotfilesit.
- Osaat ajaa playbookin paikallisesti `--check` ensin.
- Osaat selittää idempotenssin ja miksi sama ajo kahdesti on turvallinen.
