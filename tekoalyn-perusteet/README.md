# Tekoälyn perusteet

Tiivis suomenkielinen tutoriaali klassisista tekoälymenetelmistä ja
niiden teoriasta: ongelman muotoilu tila-avaruutena, A\*-haku ja
heuristiikkojen suunnittelu, paikallinen haku, pelipuut ja
alfa–beeta-karsinta, Monte Carlo -puuhaku, rajoiteongelmat, looginen
päättely ja suunnittelu, Bayes-verkot ja suodatus, Markovin
päätösprosessit sekä Q-oppiminen. Jokainen algoritmi toteutetaan
Pythonilla ja sen teho mitataan; keskeiset takuut todistetaan.
Valmiit dokumentit:
[tekoalyn-perusteet.pdf](https://saperant.github.io/tutoriaalit/materiaalit/tekoalyn-perusteet.pdf)
ja pikaopas
[tekoalyn-perusteet-pikaopas.pdf](https://saperant.github.io/tutoriaalit/materiaalit/tekoalyn-perusteet-pikaopas.pdf).

## Sisältö

1. Johdanto – tekoälyn kenttä, agentti ja ympäristö, esitiedot
2. Ongelma tila-avaruutena – muotoilu, hakupuu, sokean haun hinta
3. Informoitu haku ja heuristiikat – A\*, hyväksyttävyys ja
   johdonmukaisuus todistuksineen, relaksointi, painotettu A\*, IDA\*
4. Paikallinen haku – mäenkiipeily, uudelleenkäynnistys, simuloitu
   jäähdytys
5. Pelit ja vastustajahaku – minimax, alfa–beeta, siirtojärjestys,
   syvyysraja ja arviointifunktio
6. Monte Carlo -puuhaku – UCB1, UCT:n neljä vaihetta, tutkimisvakio
7. Rajoitteiden tyydyttäminen – peruuttava haku, eteenpäin tarkistus,
   AC-3, valintaheuristiikat, sudoku
8. Logiikka ja päättely – looginen seuraus, Hornin lausekkeet,
   yhdistäminen, STRIPS-suunnittelu hakuna
9. Päättely epävarmuudessa – Bayes-verkot, d-erotus, luetteleminen,
   otanta, piilo-Markov-mallin suodatus
10. Markovin päätösprosessit – Bellmanin yhtälö, arvo- ja
    politiikkaiteraatio, suppeneminen
11. Vahvistusoppiminen – Q-oppiminen, tutkiminen ja hyödyntäminen
12. Menetelmän valinta ja takuut – sama ongelma kolmella tavalla,
    takuut, haun ja oppimisen yhdistäminen
13. Lopuksi – nyrkkisäännöt, jatkotaidot ja lähteet

## Esimerkit

Esimerkit ovat Python-ohjelmia hakemistossa `esimerkit/`, ja
algoritmit ovat kirjastossa `esimerkit/kirjasto/`. Ne käyttävät vain
standardikirjastoa, ja jokainen satunnaisuutta käyttävä ohjelma
kiinteää siementä. Kaikki tarkistetaan ruffilla ja mypyllä tiukassa
tilassa, ja tulosteita verrataan talletettuihin tulosteisiin:

```text
make testaa    # rakenne, tarkistukset ja esimerkkien ajo
make pdf       # tutoriaali ja pikaopas PDF:ksi
make kuvat     # piirtää kuvat uudelleen (NumPy ja Matplotlib)
```

Kehityskontti: `.devcontainer/tekoalyn-perusteet`.
Esimerkkien avaaminen kehityskontissa ja ajaminen: ks.
[Kehitysympäristöt ja Dev Containers](../kehitysymparistot/), luku 2.

Lisenssi: CC BY-SA 4.0.
