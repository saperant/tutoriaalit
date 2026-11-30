# Linux kehitysalustana

Henkilökohtainen Linux-työasema kehityksessä: editori ja LSP,
terminaali ja tmux, ssh-agent, omat toolbox/distrobox-kontit, dotfiles
Gitissä ja oman koneen ylläpito Ansiblella. Valmis dokumentti:
[linux-kehitysalusta.pdf](https://saperant.github.io/tutoriaalit/materiaalit/linux-kehitysalusta.pdf),
pikaopas:
[linux-kehitysalusta-pikaopas.pdf](https://saperant.github.io/tutoriaalit/materiaalit/linux-kehitysalusta-pikaopas.pdf).

Esitiedot: taito *Komentorivi ja Linux*.

## Sisältö

1. Johdanto – dotfiles ja miksi asetukset ovat koodia
2. Editori – VS Code / Neovim, LSP, asetukset versiohallintaan
3. Terminaali ja tmux – istunnot, ikkunat, jaot
4. ssh-agent ja avainten hallinta
5. Toolbox ja distrobox – oma kontti ja sen rakentaminen
6. Dotfiles Gitissä – repo, rakenne, asennusskripti
7. Oma kone Ansiblella – playbook, idempotenssi, vault
8. Lopuksi – nyrkkisäännöt, harjoitustehtävät ja lähteet

## Esimerkit

Hakemistossa `esimerkit/`: ajettavat shell-skriptit odotetuilla
tulosteilla (`05-rakenna-toolbox.sh`, `06-asenna.sh`) sekä
konfiguraatiot (`Containerfile`, `tmux.conf`, `vscode-settings.json`,
`omat.yml`):

```text
make -C linux-kehitysalusta testaa          # sama kuin CI
bash linux-kehitysalusta/esimerkit/06-asenna.sh /tmp/testikoti
```

Lisenssi: CC BY-SA 4.0.
