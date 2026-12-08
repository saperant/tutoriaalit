# Lopuksi {.runko-lahteet}

## Nyrkkisäännöt

- Henkilökohtaiset asetukset (dotfiles) ovat koodia: versioi, commitoi,
  asenna yhdellä komennolla.
- Editori + LSP + formatointi tallennuksessa; asetukset repoon.
- tmux pitää istunnot hengissä; ssh-agent pitää avaimet muistissa.
- Oma toolbox/distrobox -kontti pitää arjen työkalut erillään ja
  uudelleenrakennettavina.
- Kun asetuksia on enemmän kuin skripti jaksaa, oma kone Ansiblella —
  idempotentisti.

## Harjoitustehtävät

1. Luo oma dotfiles-repo: `tmux.conf`, editorin `settings.json` ja
   `asenna.sh`; testaa asennus tyhjään hakemistoon.
2. Kirjoita oma `Containerfile` (vähintään yksi paketti lisää) ja
   rakenna toolbox-kuva `05-rakenna-toolbox.sh`-tyylisillä komennoilla.
3. Lisää `omat.yml`-playbookiin yksi oma tehtävä (esim. paketin
   asennus) ja aja se `--check`-tilassa.

## Lähteet

- tmux: `man tmux`, tmux wiki (github.com/tmux/tmux).
- distrobox: github.com/89luca89/distrobox (asennus, `distrobox.ini`,
  `distrobox assemble`).
- GNU stow: gnu.org/software/stow (dotfiles symbolisilla linkeillä).
- Ansible: docs.ansible.com (playbook, inventory, vault);
  taito *Palvelinympäristöt*, luku 8.
- Dotfiles-yhteisö: github.com/topics/dotfiles.
