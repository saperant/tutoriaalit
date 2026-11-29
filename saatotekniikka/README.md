# Säätötekniikka

Tiivis suomenkielinen tutoriaali takaisinkytketystä säädöstä:
säätöpiirin rakenne, prosessimallit ja niiden tunnistus, PID-säädin ja
sen viritys, stabiilisuusvarat, kompensaattorit, myötäkytkentä ja
kaskadisäätö, tilasäätö ja havaitsija sekä säätimen toteutus ohjelmana.
Simulaatiot ja säätimet kirjoitetaan ensin itse NumPyllä ja SciPyllä ja
tarkistetaan sitten python-control-kirjastolla. Jokaisessa luvussa on
ajettava esimerkki, jonka vasteiden tunnusluvut testit tarkistavat.
Valmiit dokumentit:
[saatotekniikka.pdf](https://saperant.github.io/tutoriaalit/materiaalit/saatotekniikka.pdf)
ja pikaopas
[saatotekniikka-pikaopas.pdf](https://saperant.github.io/tutoriaalit/materiaalit/saatotekniikka-pikaopas.pdf).

Esitiedot ovat *Differentiaaliyhtälöt ja Laplace-muunnos* ja *Signaalit
ja järjestelmät*. Mittaaminen käsitellään taidossa *Mittaustekniikka*.

## Sisältö

1. Johdanto – uunin lämpötila avoimella ohjauksella, P- ja PI-säädöllä
2. Takaisinkytkentä ja säätöpiiri – signaalit, lohkokaaviot, herkkyys
3. Prosessimallit ja tunnistus – perusmallit, askelkoe, moottorin malli
4. PID-säädin – osien vaikutus, tunnusluvut, pysyvä virhe
5. PID-säätimen viritys – Ziegler–Nichols, lambda-viritys, mallivirhe
6. Käytännön PID – derivaatan suodatus, asetusarvon painotus,
   anti-windup, vaihto käsiajolta automaatille
7. Stabiilisuus ja varat – juuriura, Nyquist, vahvistus- ja vaihevara,
   herkkyyshuippu, viive
8. Suunnittelu taajuustasossa – silmukan muokkaus, vaihejohto ja -jättö
9. Säätörakenteet – myötäkytkentä ja kaskadisäätö
10. Tilasäätö – ohjattavuus, napojen sijoittelu, LQR, integraali
11. Havaitsija – havaittavuus, Luenbergerin havaitsija, erotusperiaate
12. Digitaalinen säätö ja toteutus – diskretointi, näyteväli,
    säädinohjelma, kiinteä pilkku
13. Epälineaarisuudet – kaksipistesäätö, relekoe, kuollut alue,
    vahvistuksen aikataulutus
14. Lopuksi – säätöprojektin kulku, jatkotaidot ja lähteet

## Rakentaminen

    make testaa   # ruff, mypy --strict ja esimerkkien tulosteet
    make pdf      # tutoriaali ja pikaopas
    make kuvat    # piirtää kuvat uudelleen (kuvat/piirra.py)

Esimerkit tarvitsevat Pythonin lisäksi NumPyn, SciPyn ja
python-control-kirjaston (`pip install control==0.10.2`). Kirjastot
`esimerkit/03-saatopiiri/saatopiiri.py` (simulointi),
`esimerkit/06-pid/pid.py` (käytännön PID) ja
`esimerkit/10-heiluri/heiluri.py` (käänteinen heiluri) ovat muiden
esimerkkien käytössä.

Esimerkkien avaaminen kehityskontissa ja ajaminen: ks.
[Kehitysympäristöt ja Dev Containers](../kehitysymparistot/), luku 2.

## Lisenssi

Teksti ja esimerkit: Creative Commons Nimeä–JaaSamoin 4.0 (CC BY-SA 4.0).
