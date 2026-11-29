# Neuroverkot ja syväoppiminen

Tutoriaali neuroverkkojen matematiikasta ja toiminnasta: takaisinlevitys,
automaattinen derivointi, optimointi, alustus ja normalisointi,
regularisointi, konvoluutioverkot, takaisinkytketyt verkot,
huomiomekanismi ja transformer. Kaikki toteutetaan itse NumPylla ja
testataan: oma käänteisen moodin derivointi, optimoijat, konvoluutio,
itsehuomio ja pieni merkkitason kielimalli. Suuret kielimallit
käsitellään yleisellä tasolla: mistä ne koostuvat, miten ne opetetaan
ja mitä ne eivät voi tietää.

- [Tutoriaali (PDF)](https://saperant.github.io/tutoriaalit/materiaalit/neuroverkot.pdf)
- [Pikaopas (PDF)](https://saperant.github.io/tutoriaalit/materiaalit/neuroverkot-pikaopas.pdf)

Esitiedot: taito *Koneoppiminen* (häviö, logistinen regressio, softmax
ja ristientropia, gradienttimenetelmä, regularisointi, validointi) sekä
*Lineaarialgebra* ja *Differentiaali- ja integraalilaskenta*.

## Sisältö

1. Johdanto
2. Perseptronista monikerrosverkkoon
3. Takaisinlevitys
4. Automaattinen derivointi
5. Optimointi
6. Alustus, normalisointi ja syvät verkot
7. Yleistäminen ja regularisointi
8. Konvoluutioverkot
9. Jonot ja takaisinkytketyt verkot
10. Huomiomekanismi
11. Transformer ja kielimalli
12. Suuret kielimallit
13. Esitysten oppiminen ja generatiiviset mallit
14. Rajat ja vastuullinen käyttö
15. Lopuksi

## Rakentaminen

```text
make testaa    # ruff, mypy --strict ja esimerkkien tulosteiden vertailu
make pdf       # tutoriaali ja pikaopas
make kuvat     # piirtää kuvat uudelleen (kuvat/piirra.py)
```

Esimerkit tarvitsevat Python 3.12:n tai uudemman, NumPyn ja
scikit-learnin (vain numeroaineiston lataamiseen). Kuvien piirtoon
tarvitaan lisäksi Matplotlib. Verkot ovat pieniä: kaikki esimerkit
ajetaan suorittimella muutamassa minuutissa.

Esimerkkien avaaminen kehityskontissa ja ajaminen: ks. [Kehitysympäristöt ja Dev Containers](../kehitysymparistot/), luku 2.

## Lisenssi

Creative Commons Nimeä–JaaSamoin 4.0 Kansainvälinen (CC BY-SA 4.0).
