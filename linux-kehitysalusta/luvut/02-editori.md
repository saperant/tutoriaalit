# Editori

Editori on kehityksen pää työkalu. Kaksi yleistä valintaa ovat VS Code
(graafinen, laajennukset, oma konttipohjainen kehitys) ja Neovim
(päätteessä, nopea, konfiguroitava Lua:lla). Molemmat käyttävät
**LSP:tä** (language server protocol): kääntäjä- ja analyysipalvelin
antaa täydennykset, hypyt määrittelyyn ja virheet reaaliajassa —
olipa editori mikä tahansa.

## Asetukset versiohallintaan

Editorin asetukset kuuluvan dotfiles-repoon, jotta ne seuraavat
konetta. VS Coden asetustiedosto:

```{.json tiedosto="esimerkit/vscode-settings.json"}
```

Neovimin sama asia on `~/.config/nvim/init.lua`.

## Käytännössä

- Formatointi tallennuksessa (`formatOnSave`) ja shellcheck editorissa:
  virheet näkyvät heti, ei vasta CI:ssä.
- Projektikohtaiset asetukset (`.vscode/settings.json` projektin
  juureen) voittavat käyttäjäkohtaiset.
- Älä laita salaisuuksia tai konekohtaisia polkuja versiohallintaan.

## Itsearviointi

- Osaat valita editorin ja perustella valinnan (pääte vs. graafinen).
- Osaat pitää editorin asetukset versiohallinnassa.
- Osaat selittää, mitä LSP tuo editorille.
