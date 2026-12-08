# Terminaali ja tmux

**tmux** pitää päätteen istunnot hengissä: irrotut (`detach`), palaat
myöhemmin, ja ikkunat ja jaot säilyvät. Se toimii myös ssh:n yli —
palvelimella tmux tarkoittaa, että verkkokatko ei tapa työtä.

## Esimerkki: tmux.conf

```{.conf tiedosto="esimerkit/tmux.conf"}
```

`prefix |` ja `prefix -` jakavat ikkunan kuten nykyaikaiset
terminaalit; hiiri ja historia (50 000 riviä) ovat päällä.

## Käytännössä

- Istunto: `tmux new -s nimi`, irrotus `prefix d`, paluu
  `tmux attach -t nimi`.
- Ikkunat: `prefix c` (uusi), `prefix n`/`p` (seuraava/edellinen),
  `prefix 0-9` (numero).
- Asetustiedosto `~/.tmux.conf` kuuluu dotfilesiin (luku 6).

## Itsearviointi

- Osaat pitää istunnon hengissä irrotuksella ja palata siihen.
- Osaat jakaa ikkunan ja vaihtaa ikkunoiden välillä.
- Osaat selittää, miksi tmux kulkee ssh:n yli mutta ei korvaa sitä.
