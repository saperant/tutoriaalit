---
title: Linux kehitysalustana
subtitle: Pikaopas · editori · tmux · ssh-agent · toolbox/distrobox · dotfiles · Ansible
---

# Periaate

Henkilökohtaiset asetukset ovat koodia: dotfiles-repo versioi ne,
asenna.sh vie ne koneelle, uusi kone on valmis yhdellä komennolla.

# Pikaohjeet

| Asia | Komento / tiedosto |
|------|--------------------|
| Editori | VS Code tai Neovim; LSP päälle; `formatOnSave`; asetukset repoon |
| tmux | `tmux new -s x`, irrotus `prefix d`, paluu `tmux a -t x`; jako `prefix \|` / `prefix -` |
| ssh-agent | `ssh-add ~/.ssh/id_ed25519`, `ssh-add -l`; isännät `~/.ssh/config` |
| Toolbox | `podman build -t oma -f Containerfile .`, `distrobox create --name oma -i oma`, `distrobox assemble` |
| Dotfiles | `git clone ... ~/dotfiles && ~/dotfiles/asenna.sh ~` (tai `stow`) |
| Oma kone Ansiblella | `ansible-playbook -i localhost, -c local omat.yml --check` |

# Muista

- Salaisuudet ja konekohtaiset polut pois reposta (`.gitignore`,
  `.example`-templatet, Ansible Vault).
- Testaa asennus puhtaaseen kohteeseen (toolbox-kontti) ensin.
- Muutos on aina commit — "mikä eroaa oletuksesta" on aina selvillä.
