# Mittaustekniikka

Tiivis suomenkielinen tutoriaali luotettavan mittauksen perusteista
mittaajalle ja mittausjärjestelmän suunnittelijalle: suureet, yksiköt ja
jäljitettävyys, mittausepävarmuus GUM-oppaan mukaan, anturit,
mittausketju sillasta AD-muuntimeen, kalibrointi ja linearisointi,
häiriöt ja maadoitus, dynaaminen mittaus sekä mittalaitteiden
erittelyt. Laskut tehdään Pythonilla, NumPylla ja SciPylla,
mittauskytkennät simuloidaan ngspicellä, ja jokainen epävarmuuslaskelma
tarkistetaan Monte Carlo -simuloinnilla. Valmiit dokumentit:
[mittaustekniikka.pdf](https://saperant.github.io/tutoriaalit/materiaalit/mittaustekniikka.pdf)
ja pikaopas
[mittaustekniikka-pikaopas.pdf](https://saperant.github.io/tutoriaalit/materiaalit/mittaustekniikka-pikaopas.pdf).

## Sisältö

1. Johdanto – ensimmäinen mittaus, jonka hajonta on pieni ja virhe
   suuri; mittausketju ja työkalut
2. Suureet, yksiköt ja mittaustulos – SI, jäljitettävyys, harha,
   täsmällisyys ja erottelukyky, tuloksen ilmoittaminen
3. Mittausepävarmuus – mittausmalli, tyypit A ja B, herkkyyskertoimet,
   epävarmuusbudjetti, kattavuuskerroin
4. Monte Carlo ja kasautumislain rajat – jakaumien eteneminen,
   epälineaarinen malli, korreloivat tulosuureet
5. Anturit – Pt100, NTC, termopari ja venymäliuska; itselämpeneminen,
   kuormitus ja hystereesi
6. Mittaussilta ja johdotus – Wheatstonen silta, suhdemittaus, kaksi,
   kolme ja neljä johdinta
7. Vahvistus, suodatus ja AD-muunnos – yhteismuotoinen häiriö,
   erottelukyky ja teholliset bitit, ylinäytteistys, ketjun virhebudjetti
8. Kalibrointi ja linearisointi – yksi ja kaksi pistettä, sovite ja
   jäännökset, Steinhartin ja Hartin yhtälö, hakutaulukko
9. Häiriöt, maadoitus ja suojaus – kytkeytymistavat, maasilmukka,
   hurinan vaimennus integroimalla, lukittu vahvistin
10. Dynaaminen mittaus – aikavakio, seurantavirhe, näytetaajuuden ja
    suodatuksen valinta
11. Aika, taajuus ja mittalaitteet – laskuri, yleismittarin erittely,
    oskilloskoopin mittapää
12. Datankeruu ja tulosten esittäminen – raakadata ja taustatiedot,
    poikkeavat havainnot, virhepalkit, mittauspöytäkirja
13. Lopuksi – nyrkkisäännöt, jatkotaidot ja lähteet

Esitiedot: *Elektroniikan perusteet ja SPICE* ja *Todennäköisyys ja
tilastot*. Laitteita ei tarvita: anturit lasketaan standardien
kaavoista, piirit simuloidaan ja kohina arvotaan kiinteällä
siemenluvulla, joten todellinen arvo tunnetaan ja jokaisen menetelmän
virhe voidaan laskea.

## Rakentaminen

```text
make testaa   # rakenne, ruff, mypy --strict ja esimerkit (vaatii ngspicen)
make pdf      # mittaustekniikka.pdf ja pikaopas
make kuvat    # piirtää kuvat/-hakemiston kuvat uudelleen (schemdraw, Matplotlib)
```

Esimerkit ajetaan esimerkkihakemistossa, esimerkiksi
`python3 03-budjetti.py`. Kehityskontissa (`.devcontainer/mittaustekniikka`)
ngspice ja Python-kirjastot ovat valmiina.

Esimerkkien avaaminen kehityskontissa ja ajaminen: ks. [Kehitysympäristöt ja Dev Containers](../kehitysymparistot/), luku 2.

## Lisenssi

Teksti ja esimerkit: Creative Commons Nimeä–JaaSamoin 4.0 (CC BY-SA 4.0).
