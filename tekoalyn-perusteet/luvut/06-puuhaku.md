# Monte Carlo -puuhaku

Alfa–beeta-haku tarvitsee kaksi asiaa: hyvän arviointifunktion ja
kohtuullisen haarautumiskertoimen. Gossa ei ollut pitkään kumpaakaan:
siirtoja on asemassa pari sataa, eikä kukaan osannut kirjoittaa
funktiota, joka kertoo keskeneräisestä asemasta, kumpi johtaa. Monte
Carlo -puuhaku (*Monte Carlo tree search*, MCTS) kiertää molemmat
ongelmat. Se arvioi aseman pelaamalla siitä satunnaisia pelejä loppuun
ja kasvattaa hakupuuta vain sinne, missä tulokset näyttävät lupaavilta.

## Arvio simuloimalla

Aseman arvoa voi arvioida ilman pelituntemusta: pelataan asemasta
monta peliä loppuun satunnaisilla siirroilla ja lasketaan voittojen
osuus. Arvio on kohinainen ja harhainen, koska oikeat pelaajat eivät
siirrä satunnaisesti, mutta se erottaa hyvät asemat huonoista
yllättävän usein, ja keskiarvo tarkentuu simulaatioiden määrän
kasvaessa kuten Monte Carlo -menetelmissä yleensä.

Kysymys on, mihin simulaatiot kannattaa käyttää. Jos ne jaetaan
tasan kaikille siirroille, valtaosa kuluu ilmeisen huonojen siirtojen
tutkimiseen. Jos ne keskitetään siihen siirtoon, joka näyttää
parhaalta muutaman simulaation jälkeen, hyvä siirto voi jäädä
löytymättä huonon alun takia. Tämä on **tutkimisen ja hyödyntämisen**
(*exploration*, *exploitation*) ristiriita, ja sama ongelma palaa
luvussa *Vahvistusoppiminen*.

## UCB1

Ristiriidan ratkaisee sääntö **UCB1** (*upper confidence bound*).
Jokaiselle siirrolle lasketaan optimistinen arvio
$$\text{UCB}_i = \frac{w_i}{n_i} + c \sqrt{\frac{\ln N}{n_i}},$$
missä $w_i$ on siirron kautta kertyneet voitot, $n_i$ sen käyntien
määrä, $N$ vanhemman käyntien määrä ja $c$ tutkimisvakio. Ensimmäinen
termi on tähänastinen keskiarvo, toinen epävarmuuslisä. Lisä on suuri
vähän kokeilluilla siirroilla ja pienenee, kun käyntejä kertyy;
logaritmi takaa, että jokaiseen siirtoon palataan lopulta, mutta yhä
harvemmin. Valitaan aina siirto, jonka UCB on suurin.

```{.python tiedosto="esimerkit/kirjasto/pelit.py" osa="solmu"}
```

## Neljä vaihetta

Kun UCB1 valitsee siirron puun jokaisella tasolla, saadaan algoritmi
**UCT** (*upper confidence bounds applied to trees*). Yksi kierros
tekee neljä asiaa:

```{.dot otsikko="Puuhaun yksi kierros (periaatekuva). Puu kasvaa yhdellä solmulla kierrosta kohden."}
digraph {
  rankdir=LR; nodesep=0.3; ranksep=0.3;
  node [shape=box];
  valinta [label="1. valinta\nUCB1 puussa"];
  laajennus [label="2. laajennus\nuusi solmu"];
  simulointi [label="3. simulointi\nsatunnaispeli"];
  paivitys [label="4. päivitys\ntulos polulle"];
  valinta -> laajennus -> simulointi -> paivitys;
  paivitys -> valinta [constraint=false];
}
```

```{.python tiedosto="esimerkit/kirjasto/pelit.py" osa="uct"}
```

Päivityksessä on kohta, jossa on helppo erehtyä: solmun tilastot
kirjataan sen pelaajan näkökulmasta, joka siirsi solmuun, koska juuri
se pelaaja valitsee lasten välillä. Voitto on 1, tasapeli 0,5 ja
tappio 0. Lopuksi pelataan siirto, jossa on eniten käyntejä, ei se,
jonka keskiarvo on suurin: vähän kokeillun siirron keskiarvo voi olla
korkea sattumalta.

Haku on **milloin tahansa keskeytettävä**: jokaisen kierroksen
jälkeen on olemassa paras tähänastinen vastaus, ja lisäaika parantaa
sitä. Kun kierroksia kasvatetaan rajatta, UCT:n valinta lähestyy
minimax-siirtoa, koska käynnit keskittyvät jokaisella tasolla
parhaaseen vastaukseen.

## Käyntien keskittyminen

Koeasemassa vastustajalla on neljän suoran laudalla kolme nappulaa
päällekkäin sarakkeessa 2. Ainoa siirto, joka ei häviä heti, on tukkia
sarake. Puuhaku ei tiedä sääntöä ”torju kolmen suora”; se näkee vain
simulaatioiden tulokset.

```{.python tiedosto="esimerkit/06-puuhaku.py" osa="asema"}
```

```{.tuloste tiedosto="esimerkit/06-puuhaku.odotettu" rivit="1-5"}
```

![Käyntien jakautuminen sarakkeille, kun kierroksia lisätään: 5 000
kierroksen jälkeen 84 prosenttia kohdistuu torjuvaan siirtoon.](kuvat/puuhaku.png){width=52%}

Kahdellakymmenellä kierroksella jokainen siirto on kokeiltu muutaman
kerran eikä eroa näy. Sadalla kierroksella torjuva siirto johtaa, ja
sen jälkeen UCB1 ohjaa sinne yhä suuremman osan työstä.

## Vahvuus ja tutkimisvakio

```{.python tiedosto="esimerkit/06-puuhaku.py" osa="ottelut"}
```

```{.tuloste tiedosto="esimerkit/06-puuhaku.odotettu" rivit="6-9"}
```

Jo kymmenen kierrosta siirtoa kohden voittaa satunnaisen pelaajan
neljä kertaa viidestä, ja 200 kierroksella tappioita tai tasapelejä
ei tule, vaikka ohjelma tuntee vain säännöt.

Tutkimisvakio $c$ säätää tasapainoa. Arvo $\sqrt{2} \approx 1{,}4$ on
teoreettinen lähtökohta, kun tulokset ovat välillä $[0, 1]$:

```{.python tiedosto="esimerkit/06-puuhaku.py" osa="tutkiminen"}
```

```{.tuloste tiedosto="esimerkit/06-puuhaku.odotettu" rivit="10-13"}
```

Vakiolla 0 haku on ahne: se jää ensimmäiseen hyvältä näyttäneeseen
siirtoon ja häviää selvästi. Vakiolla 5 se jakaa käynnit liian
tasaisesti eikä ehdi syventää parasta linjaa. Keskimmäinen rivi on
ohjelma itseään vastaan ja näyttää samalla mittauksen kohinan:
60 pelin ottelussa täsmälleen tasaväkiset pelaajat päätyivät 18
voittoon ja 21 tappioon, joten muutaman voiton eroista ei kannata
päätellä mitään.

## Vahvuudet ja rajat

Puuhaku sopii peleihin, joissa haarautuminen on suurta ja arviointi
vaikeaa, ja suunnitteluongelmiin, joissa ympäristöä voi simuloida.
Sen heikkous ovat kapeat taktiset linjat: jos vain yksi pitkä
siirtosarja pelastaa aseman, satunnaiset simulaatiot eivät löydä
sitä, ja alfa–beeta on parempi.

Satunnainen simulaatio on menetelmän heikoin osa. Sen voi korvata
opitulla mallilla: neuroverkko arvioi aseman simuloimatta ja ehdottaa,
mitä siirtoja kannattaa tutkia ensin. Tähän yhdistelmään palataan
luvussa *Menetelmän valinta ja takuut*.

## Käytännössä

- **Pelaa eniten käyty siirto.** Käyntimäärä on vakaampi mittari kuin
  keskiarvo.
- **Viritä $c$ otteluilla.** Sopiva arvo riippuu pelistä ja
  kierrosten määrästä; kiinnitä testeissä siemen.

## Itsearviointi

- Osaat selittää puuhaun neljä vaihetta ja toteuttaa ne.
- Osaat kirjoittaa UCB1-kaavan ja selittää sen kahden termin
  tehtävän.
- Osaat perustella, miksi tilastot kirjataan siirtäjän näkökulmasta ja
  miksi pelataan eniten käyty siirto.
- Osaat arvioida, milloin puuhaku sopii alfa–beetaa paremmin ja
  milloin huonommin.
