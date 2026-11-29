---
title: Tekoälyn perusteet
subtitle: Pikaopas · haku, pelit, rajoitteet, päättely ja päätökset
---

# Hakuongelma

Muotoilu: tilat, alkutila, toiminnot, siirtymämalli ja hinta,
maalitesti. Tila muuttumaton ja mahdollisimman pieni.

| Haku | Laajennetaan | Optimaalinen | Muisti |
|------|--------------|--------------|--------|
| leveyshaku | vanhin solmu | samanhintaisilla askelilla | $O(b^d)$ |
| tasahintainen | pienin $g$ | kyllä | $O(b^d)$ |
| iteratiivinen syvennys | syvyysraja 1, 2, … | samanhintaisilla askelilla | $O(bd)$ |
| ahne | pienin $h$ | ei | $O(b^m)$ |
| A\* | pienin $g + h$ | kun $h$ hyväksyttävä | $O(b^d)$ |
| painotettu A\* | pienin $g + w\,h$ | hinta $\le w\,C^*$ | pienempi |
| IDA\* | $f$-raja nousee | kun $h$ hyväksyttävä | $O(d)$ |

# Heuristiikat

- Hyväksyttävä: $h(n) \le h^*(n)$. Johdonmukainen:
  $h(n) \le c(n, n') + h(n')$ ja $h(\text{maali}) = 0$.
- Johdonmukainen on aina hyväksyttävä; tiloja ei tarvitse avata
  uudelleen.
- Suunnittelu: poista rajoite, ratkaise helpotettu ongelma tarkasti.
- Maksimi kahdesta hyväksyttävästä on hyväksyttävä ja dominoi.
- Maalitesti keosta otettaessa, ei tuotettaessa.

# Paikallinen haku

- Tila = täydellinen ehdokas; naapurusto; kohdefunktio.
- Mäenkiipeily + sivuaskelet + uudelleenkäynnistys ($1/p$ yritystä).
- Simuloitu jäähdytys: huononnus $\Delta$ hyväksytään
  todennäköisyydellä $e^{-\Delta/T}$; $T$ laskee hitaasti.
- Ei täydellinen: ei voi todeta, ettei ratkaisua ole.

# Pelit

| Asia | Sääntö |
|------|--------|
| minimax | MAX ottaa lasten maksimin, MIN minimin |
| alfa–beeta | katkaise, kun $\alpha \ge \beta$; tulos sama kuin minimaxilla |
| paras tapaus | noin $2\,b^{d/2}$ lehteä, kun paras siirto on ensin |
| huonoin tapaus | $b^d$ lehteä |
| syvyysraja | lehden arvo arviointifunktiosta, välillä $(-1, 1)$ |
| UCB1 | $w_i/n_i + c\sqrt{\ln N / n_i}$, $c \approx 1{,}4$ |
| puuhaku | valinta, laajennus, simulointi, päivitys; pelaa eniten käyty |

# Rajoitteet

| Keino | Mitä tekee |
|-------|------------|
| peruuttava haku | yksi muuttuja kerrallaan, peruutus ristiriidasta |
| eteenpäin tarkistus | karsii sijoitetun muuttujan naapurien arvot |
| AC-3 | jokaiselle arvolle tuki naapurissa; $O(c\,d^3)$ |
| MRV + aste | vähiten arvoja ensin; tasatilanteessa eniten naapureita |
| LCV | arvo, joka karsii naapureilta vähiten |
| pienimmät ristiriidat | paikallinen korjaus; nopea, ei täydellinen |

# Logiikka

- $KB \models \alpha$ täsmälleen kun $KB \land \lnot\alpha$ ei toteudu.
- Kysy sekä $\alpha$ että $\lnot\alpha$; ”ei seuraa” ei ole ”epätosi”.
- Ristiriitaisesta kannasta seuraa kaikki.
- Hornin lausekkeet: eteenpäin ketjutus, lineaarinen aika.
- Yhdistäminen: yleisin sijoitus; muista esiintymistarkistus.
- STRIPS: esiehdot, lisäyslista, poistolista; suunnittelu on hakua.

# Epävarmuus

- Bayes-verkko: $P(x_1, \dots, x_n) = \prod_i P(x_i \mid
  \text{vanhemmat}(x_i))$.
- Kysely: $P(X \mid e) = \alpha \sum_y P(X, e, y)$.
- Ketju ja haara: keskisolmun havainto katkaisee. Törmäys: havainto
  avaa (poisselittäminen).
- Hylkäysotanta hukkaa näytteet, kun havainto on harvinainen;
  uskottavuuspainotus kiinnittää havainnot ja painottaa. Virhe
  $\propto 1/\sqrt{n}$.
- Suodatus: ennuste siirtymämallilla, korjaus havainnon
  uskottavuudella, normitus.

# Päätökset

- Bellman: $V^*(s) = \max_a \sum_{s'} P(s' \mid s,a)\,[R(s') +
  \gamma V^*(s')]$.
- Arvoiteraatio: sama yhtälö päivityksenä; virhe $\le \gamma^k \cdot$
  alkuvirhe.
- Politiikkaiteraatio: arvioi, paranna, toista kunnes mikään ei muutu.
- Q-oppiminen: $Q(s,a) \leftarrow Q(s,a) + \alpha\,[r + \gamma
  \max_{a'} Q(s',a') - Q(s,a)]$.
- ε-ahne: satunnainen toiminto todennäköisyydellä $\varepsilon$;
  pienennä ajan myötä.
- Palkkio on määrittely: agentti optimoi sen, mitä palkitaan.

```{.python tiedosto="esimerkit/kirjasto/mdp.py" osa="q-arvo"}
```

# Valinta

| Tarve | Menetelmä |
|-------|-----------|
| halvin polku, malli tunnettu | A\* |
| kelvollinen asetelma, iso ongelma | paikallinen haku |
| todistus, ettei ratkaisua ole | peruuttava haku, SAT |
| vastustaja | alfa–beeta tai puuhaku |
| epävarmat havainnot | Bayes-verkko, suodatus |
| epävarmat seuraukset, malli tunnettu | arvoiteraatio |
| mallia ei ole, simulaattori on | Q-oppiminen |
| syöte kuvaa, ääntä tai tekstiä | koneoppiminen; haku varmistaa |
