# Lopuksi {.runko-lahteet}

## Säätöprojektin kulku

Tutoriaalin luvut noudattavat suunnilleen sitä järjestystä, jossa
säätöongelma ratkaistaan. Tiivistettynä:

1. **Määrittele tehtävä.** Mikä suure, mikä tarkkuus, kuinka nopeasti?
   Seuranta vai häiriön kompensointi? Mitkä häiriöt, kuinka suuria?
   Mitä tapahtuu, jos säätö pettää?
2. **Piirrä lohkokaavio** ja merkitse siihen toimilaite rajoineen,
   anturit ja häiriöiden tulokohdat (luku 2).
3. **Hanki malli.** Askelkoe useassa toimintapisteessä; fysiikasta
   johdettu malli, jos laite ei ole vielä olemassa (luku 3).
4. **Valitse rakenne.** Riittääkö yksi silmukka? Voiko häiriön mitata?
   Onko nopeaa välisuuretta? Monta kytkeytynyttä tilaa? (luvut 9–11)
5. **Viritä varovaisesti** ja tarkista varat (luvut 5, 7 ja 8).
6. **Simuloi koko säädin** rajoineen, kohinoineen ja näyteväleineen
   mallilla, joka poikkeaa suunnittelumallista (luvut 6, 12 ja 13).
7. **Toteuta ja testaa** sama koodi simuloitua prosessia vasten,
   sitten laitteessa: ensin käsiajolla, sitten pienin askelin
   automaatilla (luku 12).
8. **Kirjaa ja seuraa.** Viritysarvot perusteluineen talteen; säädön
   laatu kannattaa mitata käytössäkin, koska prosessit muuttuvat.

Useimmat säätöongelmat ratkeavat vaiheissa 1–3. Kun tehtävä on
ymmärretty ja prosessi tunnetaan, säädin on usein PI ja sen viritys
yksi kaava. Kun säätö ei toimi, syy on tavallisemmin toimilaitteessa,
anturissa tai väärin ymmärretyssä tehtävässä kuin säätöalgoritmissa.

## Mitä jäi käsittelemättä

- **Malliprediktiivinen säätö** (MPC) ratkaisee jokaisella näytteellä
  optimointitehtävän, jossa prosessin tuleva käytös ennustetaan
  mallilla ja toimilaitteiden rajat ovat mukana rajoitteina. Se on
  luonteva jatko LQR:lle, kun rajat hallitsevat tai ohjauksia ja
  mittauksia on monta.
- **Kalmanin suodin ja stokastinen säätö** käsittelevät kohinaa ja
  häiriöitä satunnaisprosesseina. Luvun 11 havaitsija on rakenteeltaan
  sama; ero on vahvistuksen laskennassa.
- **Viivekompensointi.** Smithin prediktori käyttää mallia siirtämään
  viiveen silmukan ulkopuolelle. Se auttaa, kun viive hallitsee ja
  malli on hyvä, mutta on herkkä mallivirheelle.
- **Robusti säätö** ($H_\infty$ ja sen sukulaiset) tekee luvun 7
  herkkyysfunktioista suunnittelun lähtökohdan ja käsittelee
  mallivirhettä täsmällisesti.
- **Adaptiivinen säätö** päivittää säätimen parametreja käytön aikana
  mittausten perusteella. Luvun 13 relekoe ja aikataulutus ovat sen
  yksinkertaisimmat ja yleisimmät muodot.
- **Epälineaarinen säätö**: Ljapunovin stabiilisuusteoria,
  takaisinkytkentälinearisointi ja liukuvan tilan säätö.
- **Monimuuttujasäätö.** Kun ohjauksia ja säädettäviä suureita on
  useita ja ne vaikuttavat ristiin, silmukoiden paritus ja
  ristikytkentöjen kumoaminen ovat oma aiheensa. Tilasäätö käsittelee
  tapauksen luontevasti.
- **Järjestelmän tunnistus** laajemmin: herätesignaalin suunnittelu,
  mallin rakenteen valinta ja mallin validointi.

## Jatkotaidot

Säätötekniikka on menetelmä, joka tulee käyttöön jonkin laitteen
yhteydessä. Tutoriaalikokoelmassa siihen liittyvät:

- *Mittaustekniikka*: anturit, mittausepävarmuus ja kohinan suodatus.
  Säätö on korkeintaan niin hyvä kuin mittaus.
- *Mikrokontrollerit ja bare-metal-ohjelmointi* ja
  *Reaaliaikakäyttöjärjestelmät*: ajastimet, AD-muunnin, PWM ja
  jaksolliset tehtävät, joiden päälle luvun 12 säädinohjelma rakennetaan.
- *Lukujen esitys ja kiinteän pilkun aritmetiikka*: säätimen laskenta
  ilman liukulukuja.
- *Digitaalinen signaalinkäsittely*: suotimien suunnittelu ja toteutus,
  joita säädin tarvitsee mittauksen käsittelyyn.
- *Analogiaelektroniikka*: takaisinkytkentä vahvistimissa ja
  teholähteissä, joissa säätöpiiri on toteutettu piirinä.
- *Fysikaalinen mallinnus ja simulointi*: tarkemmat prosessimallit, kun
  siirtofunktio ei riitä.

## Lähteet

- Karl Johan Åström ja Richard M. Murray: *Feedback Systems: An
  Introduction for Scientists and Engineers*, toinen painos. Princeton
  University Press. Kirja on luettavissa vapaasti osoitteessa
  <https://fbswiki.org/>. Kattaa tämän tutoriaalin aiheet syvemmin ja
  on luonteva seuraava askel.
- Karl Johan Åström ja Tore Hägglund: *Advanced PID Control*. ISA –
  The Instrumentation, Systems, and Automation Society. PID-säätimen
  viritys, anti-windup ja automaattiviritys perusteellisesti.
- Sigurd Skogestad: "Simple analytic rules for model reduction and PID
  controller tuning". *Journal of Process Control* 13 (2003), sivut
  291–309. Luvun 5 SIMC-säännöt.
- John G. Ziegler ja Nathaniel B. Nichols: "Optimum settings for
  automatic controllers". *Transactions of the ASME* 64 (1942), sivut
  759–768. Alkuperäiset viritystaulukot.
- Gene F. Franklin, J. David Powell ja Abbas Emami-Naeini: *Feedback
  Control of Dynamic Systems*. Pearson. Laaja perusoppikirja:
  juuriura, taajuustason suunnittelu ja tilasäätö.
- Karl Johan Åström ja Björn Wittenmark: *Computer-Controlled Systems:
  Theory and Design*. Prentice Hall. Digitaalisen säädön perusteos.
- *Control Tutorials for MATLAB and Simulink*,
  <https://ctms.engin.umich.edu/>. Michiganin yliopiston ja Carnegie
  Mellonin avoin esimerkkikokoelma (CC BY-SA 4.0): moottori, heiluri ja
  muita klassisia prosesseja vaihe vaiheelta.
- python-control-kirjaston dokumentaatio,
  <https://python-control.readthedocs.io/>.
- SciPyn signaalinkäsittelymoduulin dokumentaatio,
  <https://docs.scipy.org/doc/scipy/reference/signal.html>.
