# Lopuksi {.runko-lahteet}

## Nyrkkisäännöt

- **Muotoile ensin.** Tilan, muuttujien tai mallin valinta ratkaisee
  enemmän kuin algoritmin viritys. Huono muotoilu tekee helposta
  ongelmasta vaikean.
- **Kerro algoritmille, mitä tiedät.** Heuristiikka, siirtojärjestys,
  rajoitteiden rakenne ja riippumattomuudet muuttavat mahdottoman
  haun sekunneiksi vastausta muuttamatta.
- **Tunne takuusi.** Selvitä ennen käyttöä, onko menetelmä
  täydellinen ja optimaalinen ja millä oletuksilla. Hyväksyttävyys,
  kutistuvuus ja ehdot äärettömästä tutkimisesta eivät ole
  muodollisuuksia.
- **Optimaalinen tarkoittaa optimaalista mallille.** Tarkista
  kustannukset, palkkiot ja todennäköisyydet, ennen kuin luotat
  tulokseen.
- **Kiinnitä siemen ja toista.** Satunnaisalgoritmin yksi ajo on
  anekdootti. Testi tarvitsee kiinteän siemenen ja vertailu monta
  siementä.
- **Eksponentti voittaa lopulta.** Jokainen luvun menetelmä siirtää
  rajaa, mutta ei poista sitä. Kun ongelma kasvaa, tarvitaan
  parempaa rakennetta, likiarvoa tai oppimista.

## Yhteenveto menetelmistä

| Kysymys | Menetelmä | Luku |
|---------|-----------|------|
| Mikä toimintojono vie maaliin? | leveyshaku, iteratiivinen syvennys | Tila-avaruus |
| Mikä on halvin polku? | A\*, IDA\*, heuristiikat relaksoimalla | Informoitu haku |
| Mikä asetelma on hyvä? | mäenkiipeily, simuloitu jäähdytys | Paikallinen haku |
| Mikä siirto vastustajaa vastaan? | minimax, alfa–beeta, arviointifunktio | Pelit |
| Entä ilman arviointifunktiota? | Monte Carlo -puuhaku, UCB1 | Monte Carlo -puuhaku |
| Mitkä arvot täyttävät ehdot? | peruutus, eteenpäin tarkistus, AC-3, MRV | Rajoitteet |
| Mitä tiedosta seuraa? | vastaoletus, eteenpäin ketjutus | Logiikka |
| Mikä selittää havainnot? | Bayes-verkko, luettelo, otanta | Epävarmuus |
| Missä tilassa ollaan nyt? | suodatus piilo-Markov-mallissa | Epävarmuus |
| Mikä toimintatapa on paras? | arvo- ja politiikkaiteraatio | Päätösprosessit |
| Entä ilman mallia? | Q-oppiminen, ε-ahne tutkiminen | Vahvistusoppiminen |

## Jatkotaidot

- *Koneoppiminen*: datasta oppivat mallit, häviöfunktiot, optimointi
  ja yleistäminen. Tämän tutoriaalin mallit kirjoitettiin käsin;
  siellä ne sovitetaan aineistoon.
- *Neuroverkot ja syväoppiminen*: monikerroksiset verkot ja niiden
  koulutus, syvä vahvistusoppiminen ja kielimallit yleisellä tasolla.
  Luvun *Menetelmän valinta ja takuut* arvo- ja politiikkaverkot ovat
  sen sovelluksia.
- *Edistyneet algoritmit ja tietorakenteet*: NP-täydellisyys ja
  palautukset, jotka selittävät, miksi tämän tutoriaalin ongelmat ovat
  pahimmassa tapauksessa eksponentiaalisia, sekä haarautuminen ja
  rajaus optimointiongelmiin.
- *Peliohjelmointi*: pelitekoäly käytännössä, reitinhaku ruutukartassa
  ja hahmojen tilakoneet reaaliaikaisessa pelisilmukassa.

## Lähteet ja lisälukemista

- Stuart Russell ja Peter Norvig: *Artificial Intelligence: A Modern
  Approach*, 4. painos. Pearson 2020. Alan vakio-oppikirja; kattaa
  kaikki tämän tutoriaalin aiheet laajemmin.
- David L. Poole ja Alan K. Mackworth: *Artificial Intelligence:
  Foundations of Computational Agents*, 3. painos. Cambridge University
  Press 2023. Luettavissa verkossa (CC BY-NC-ND 4.0).
- Richard S. Sutton ja Andrew G. Barto: *Reinforcement Learning: An
  Introduction*, 2. painos. MIT Press 2018. Luettavissa verkossa
  (CC BY-NC-ND 2.0). Päätösprosessit ja vahvistusoppiminen.
- Peter E. Hart, Nils J. Nilsson ja Bertram Raphael: ”A Formal Basis
  for the Heuristic Determination of Minimum Cost Paths”. *IEEE
  Transactions on Systems Science and Cybernetics* 4(2), 1968.
  A\*-haku ja sen optimaalisuus.
- Richard E. Korf: ”Depth-First Iterative-Deepening: An Optimal
  Admissible Tree Search”. *Artificial Intelligence* 27(1), 1985.
  Iteratiivinen syvennys ja IDA\*.
- Scott Kirkpatrick, C. Daniel Gelatt ja Mario P. Vecchi:
  ”Optimization by Simulated Annealing”. *Science* 220, 1983.
- Donald E. Knuth ja Ronald W. Moore: ”An Analysis of Alpha-Beta
  Pruning”. *Artificial Intelligence* 6(4), 1975. Karsinnan paras ja
  keskimääräinen tapaus.
- Levente Kocsis ja Csaba Szepesvári: ”Bandit Based Monte-Carlo
  Planning”. *ECML* 2006. UCT-algoritmi.
- Peter Auer, Nicolò Cesa-Bianchi ja Paul Fischer: ”Finite-time
  Analysis of the Multiarmed Bandit Problem”. *Machine Learning*
  47, 2002. UCB1-sääntö.
- Alan K. Mackworth: ”Consistency in Networks of Relations”.
  *Artificial Intelligence* 8(1), 1977. AC-3.
- Steven Minton, Mark D. Johnston, Andrew B. Philips ja Philip Laird:
  ”Minimizing Conflicts: A Heuristic Repair Method for Constraint
  Satisfaction and Scheduling Problems”. *Artificial Intelligence*
  58, 1992.
- Richard E. Fikes ja Nils J. Nilsson: ”STRIPS: A New Approach to the
  Application of Theorem Proving to Problem Solving”. *Artificial
  Intelligence* 2, 1971.
- Judea Pearl: *Probabilistic Reasoning in Intelligent Systems*.
  Morgan Kaufmann 1988. Bayes-verkot ja d-erotus.
- Christopher J. C. H. Watkins ja Peter Dayan: ”Q-learning”. *Machine
  Learning* 8, 1992. Algoritmi ja suppenemistodistus.
- David Silver ym.: ”Mastering the Game of Go with Deep Neural
  Networks and Tree Search”. *Nature* 529, 2016, ja ”A General
  Reinforcement Learning Algorithm that Masters Chess, Shogi, and Go
  through Self-Play”. *Science* 362, 2018. Puuhaun ja opittujen
  verkkojen yhdistelmä.

## Lisenssi

Tämä tutoriaali on lisensoitu Creative Commons Nimeä–JaaSamoin 4.0
Kansainvälinen -lisenssillä (CC BY-SA 4.0). Esimerkkikoodi on
vapaasti käytettävissä samoin ehdoin.
