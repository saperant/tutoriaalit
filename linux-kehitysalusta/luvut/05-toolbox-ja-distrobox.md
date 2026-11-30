# Toolbox ja distrobox: oma kontti arkeen

**Toolbox/distrobox** on henkilökohtainen kontti, joka jakaa kotihakemiston
ja käyttäjän — mutta pitää asennetut paketit ja konfiguraatiot
erillään pääjärjestelmästä. Kontti ei sotke konetta, ja sen voi
rakentaa uudelleen milloin vain omasta `Containerfile`:stä.

## Oman kuvan rakentaminen

```{.dockerfile tiedosto="esimerkit/Containerfile"}
```

Rakennus ja käyttö (skripti tulostaa komennot):

```{.bash tiedosto="esimerkit/05-rakenna-toolbox.sh"}
```

```{.tuloste tiedosto="esimerkit/05-rakenna-toolbox.odotettu"}
```

## Käytännössä

- Kontin sisältä näet saman kotihakemiston kuin isäntäkoneelta —
  projektit ja dotfiles ovat käytössä molemmin puolin.
- `distrobox assemble` luo kontit `distrobox.ini`-tiedostosta —
  kuuluu dotfilesiin.
- Oma kuva (`Containerfile`) versioidaan; kontin voi aina rakentaa
  uudelleen: `distrobox rm --force oma && distrobox create ...`.
- Älä aja kontissa pääkäyttäjän oikeuksia; `sudo` toimii
  kontissa normaalisti toolboxissa.

## Itsearviointi

- Osaat rakentaa oman toolbox-kuvan Containerfile:stä.
- Osaat luoda, poistaa ja palata konttiin.
- Osaat selittää, mitä kontti jakaa isäntäkoneen kanssa ja mitä ei.
