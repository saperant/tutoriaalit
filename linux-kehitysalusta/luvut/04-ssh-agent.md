# ssh-agent ja avainten hallinta

**ssh-agent** pitää yksityisen avaimen muistissa, joten salasana
(käyttöavainlauseke, passphrase) kysytään vain kerran istunnossa.

```text
ssh-add ~/.ssh/id_ed25519      # avain agenttiin (salasana kerran)
ssh-add -l                     # avaimet agentissa
ssh user@palvelin              # ei salasanaa enää tälle istunnolle
```

## Käytännössä

- Yksi avain per käyttötarkoitus (työ, harraste, GitHub);
  `~/.ssh/config` nimeää isännät:

```text
Host github-harraste
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519_harraste
```

- Avaimet eivät koskaan versionhallintaan; varmuuskopio salattuun
  paikkaan.
- `ssh-agent` käynnistyy automaattisesti monissa distroissa
  (systemd user -yksikkö); tarkista `echo $SSH_AUTH_SOCK`.
- Palvelimella: `tmux` + agentin uudelleenohjaus
  (`RemoteForward $SSH_AUTH_SOCK`) tai `ssh -A` (vain luotetuille
  koneille).

## Itsearviointi

- Osaat lisätä avaimen agenttiin ja nähdä käytössä olevat avaimet.
- Osaat nimetä isännät `~/.ssh/config`-tiedostossa.
- Osaat selittää, miksi `ssh -A` vain luotetuille palvelimille.
