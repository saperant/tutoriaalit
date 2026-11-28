# Koneoppiminen

Tiivis suomenkielinen tutoriaali tilastollisen koneoppimisen
perusteista: häviöfunktiot ja empiirisen riskin minimointi, lineaarinen
ja logistinen regressio, gradienttimenetelmä, regularisointi ja
harha–varianssi-hajotelma, luokittimen mittarit ja kalibrointi,
ristiinvalidointi, datavuodot ja jakauman muutos, lähimmät naapurit,
päätöspuut ja metsät, tukivektorikone ja ytimet, klusterointi ja
pääkomponenttianalyysi sekä oppimisen teoria (yleistysrajat,
VC-ulottuvuus, ei ilmaista lounasta). Jokainen menetelmä toteutetaan
ensin itse NumPylla ja sitten scikit-learnilla, ja tuloksia verrataan.
Valmiit dokumentit:
[koneoppiminen.pdf](https://saperant.github.io/tutoriaalit/materiaalit/koneoppiminen.pdf)
ja pikaopas
[koneoppiminen-pikaopas.pdf](https://saperant.github.io/tutoriaalit/materiaalit/koneoppiminen-pikaopas.pdf).

Esitiedot ovat *Todennäköisyys ja tilastot* ja *Differentiaali- ja
integraalilaskenta*. Neuroverkot käsitellään taidossa *Neuroverkot ja
syväoppiminen* ja haku, päättely ja vahvistusoppiminen taidossa
*Tekoälyn perusteet: haku, päättely ja päätöksenteko*.

## Sisältö

1. Johdanto – mitä oppiminen datasta on, työkalut, ulkomuisti ja suora
2. Oppiminen datasta – häviö ja riski, opetus-, validointi- ja
   testijoukko, yli- ja alisovitus
3. Lineaarinen regressio ja piirteet – usean selittäjän malli,
   kertoimien tulkinta, kantafunktiot
4. Gradienttimenetelmä – askelpituus, ehtoluku ja vakiointi,
   stokastinen gradienttimenetelmä
5. Regularisointi ja harha–varianssi – harjanneregressio, lasso,
   virheen hajotelma toistokokeella
6. Luokittelu: logistinen regressio – ristientropia, softmax,
   perseptroni
7. Luokittimen arviointi – mittarit, kynnys ja kustannukset, ROC ja
   AUC, kalibrointi, luokkien epätasapaino
8. Mallin valinta ja arviointi – ristiinvalidointi, datavuoto,
   tuloksen epävarmuus, jakauman muutos
9. Naapurit, puut ja metsät – k-NN, ulottuvuuksien kirous, päätöspuu,
   satunnaismetsä, gradienttitehostus
10. Tukivektorikone ja ytimet – marginaali, duaali ja tukivektorit,
    ydintemppu
11. Ohjaamaton oppiminen – k-means, EM lyhyesti,
    pääkomponenttianalyysi, poikkeamat
12. Oppimisen teoria – Hoeffdingin raja, VC-ulottuvuus, ei ilmaista
    lounasta
13. Työnkulku ja vastuu – putki ja haku, osaryhmät, mallin tekijän
    vastuu
14. Lopuksi – nyrkkisäännöt, menetelmän valinta, jatkotaidot, lähteet

## Rakentaminen

```text
make testaa   # rakenne, ruff, mypy --strict ja esimerkkien tulosteet
make pdf      # koneoppiminen.pdf ja pikaopas
make kuvat    # piirtää kuvat/-hakemiston kuvat uudelleen (matplotlib)
```

Esimerkit tarvitsevat kirjastot NumPy, SciPy ja scikit-learn 1.9.1
(ks. `pyproject.toml`). Aineistot ovat synteettisiä tai scikit-learnin
mukana tulevia, joten verkkoyhteyttä ei tarvita. Kehityskontissa
(`.devcontainer/koneoppiminen`) kaikki työkalut ovat valmiina.

Esimerkkien avaaminen kehityskontissa ja ajaminen: ks.
[Kehitysympäristöt ja Dev Containers](../kehitysymparistot/), luku 2.

## Lisenssi

Teksti ja esimerkit: Creative Commons Nimeä–JaaSamoin 4.0 (CC BY-SA 4.0).
