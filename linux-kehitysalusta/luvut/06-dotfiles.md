# Dotfiles versionhallinnassa

**Dotfiles** on oma repositorio (esim. `github.com/mina/dotfiles`),
jossa on kaikki henkilökohtaiset asetukset: `tmux.conf`,
editorin asetukset, komentotulkin aliakset, asennusskripti. Uudella koneella:

```text
git clone https://github.com/mina/dotfiles ~/dotfiles
~/dotfiles/asenna.sh ~
```

## Esimerkki: asennusskripti

```{.bash tiedosto="esimerkit/06-asenna.sh"}
```

Ajo argumentilla `kohde`:

```{.tuloste tiedosto="esimerkit/06-asenna.odotettu"}
```

GNU stow on vaihtoehto: `stow -t ~ dotfiles/` luo symboliset linkit
automaattisesti hakemistorakenteen perusteella.

## Käytännössä

- Repositorion rakenne peilaa kohdetta: `tmux.conf` → `~/.tmux.conf`,
  `vscode/settings.json` → `~/.config/Code/User/settings.json`.
- Älä commitoi salaisuuksia, historiaa tai konekohtaisia polkuja —
  käytä `.gitignore` ja template-tiedostoja (`.tmux.conf.example`).
- Muutos tehdään aina committina: "lisäsin hiiren tmux:ään" on
  historiassa.
- Testaa asennus puhtaaseen kohteeseen (esim. toolbox-konttiin)
  ennen kuin luotat siihen.

## Itsearviointi

- Osaat pitää asetukset yhdessä versioidussa repossa.
- Osaat asentaa ne uuteen koneeseen yhdellä komennolla.
- Osaat pitää salaisuudet ja konekohtaiset tiedot pois repoista.
