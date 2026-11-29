---
title: Mittaustekniikka
subtitle: Pikaopas · epävarmuus, anturit, mittausketju ja häiriöt
---

# Mittaustulos ja epävarmuus

| Asia | Kaava tai sääntö |
|------|------------------|
| tulos | arvo ± laajennettu epävarmuus, yksikkö ja $k$: $(150{,}00 \pm 0{,}58)$ °C, $k = 2$ |
| pyöristys | epävarmuus 2 merkitsevää numeroa, arvo samaan desimaaliin |
| tyyppi A | $n$ lukemaa: $u = s/\sqrt{n}$ (riippumattomat lukemat, ei ryömintää) |
| rajat $\pm a$ (datalehti) | suorakaide: $u = a/\sqrt{3}$ |
| rajat $\pm a$, kasautuu keskelle | kolmio: $u = a/\sqrt{6}$ |
| näytön askel $q$ | $u = q/\sqrt{12}$ |
| kalibrointitodistus $U$, $k$ | $u = U/k$ |
| herkkyyskerroin | $c_i = \partial f/\partial x_i$ |
| kasautumislaki | $u_c^2 = \sum (c_i u_i)^2$ (riippumattomat suureet) |
| summa ja erotus | absoluuttiset epävarmuudet neliöllisesti |
| tulo ja osamäärä | suhteelliset epävarmuudet neliöllisesti |
| laajennettu epävarmuus | $U = k\,u_c$; $k = 2$ on noin 95 %, kun jakauma on normaali |
| vapausasteet | $\nu_\text{eff} = u_c^4 / \sum ((c_i u_i)^4/\nu_i)$ |
| yhteinen virhelähde | oma tulosuure malliin; kumoutuu suhteessa ja erotuksessa |
| Monte Carlo | arvo tulosuureet jakaumistaan, laske malli, lue hajonta ja prosenttipisteet |

Monte Carloa tarvitaan, kun malli kaartuu epävarmuuden alueella
(neliöjuuri, itseisarvo, jako lähellä nollaa), tulos on lähellä
fysikaalista rajaa tai yksi ei-normaali suure hallitsee.

```{.python tiedosto="esimerkit/epavarmuus.py" osa="montecarlo"}
```

# Käsitteet

| Käsite | Merkitys |
|--------|----------|
| harha | keskiarvon poikkeama vertailuarvosta; ei näy hajonnassa |
| täsmällisyys | lukemien keskinäinen yhtäpitävyys |
| erottelukyky | pienin näkyvä muutos; ei kerro oikeellisuudesta |
| jäljitettävyys | katkeamaton kalibrointien ketju SI-yksikköön |
| kalibrointi / viritys | poikkeaman selvitys / laitteen muuttaminen |

# Anturit ja kytkennät

| Asia | Kaava tai sääntö |
|------|------------------|
| Pt100 | $R = R_0(1 + At + Bt^2)$, $A = 3{,}9083 \cdot 10^{-3}$, $B = -5{,}775 \cdot 10^{-7}$; 0,39 Ω/°C |
| Pt100, luokat | A: $\pm(0{,}15 + 0{,}002\,\lvert t\rvert)$ °C; B: $\pm(0{,}30 + 0{,}005\,\lvert t\rvert)$ °C |
| NTC, beeta-malli | $R = R_{25}\exp(B(1/T - 1/298{,}15))$; noin −4 %/°C |
| Steinhart–Hart | $1/T = a + b\ln R + c(\ln R)^3$, kolme kalibrointipistettä |
| NTC jännitteenjaossa | sarjavastus = termistorin resistanssi alueen keskellä |
| termopari K | noin 41 µV/°C; mittaa eroa kylmäliitokseen |
| venymäliuska | $\Delta R/R = k\varepsilon$, $k \approx 2$ |
| itselämpeneminen | $P = I^2R$; Pt100:lle enintään 1 mA |
| kuormitus | virhe $-R_s/(R_s + R_\text{in})$; $R_\text{in} \ge 100\,R_s$ |
| neljännessilta | $U = U_\text{ex}\,x/(2(2 + x)) \approx U_\text{ex}\,x/4$, $x = \Delta R/R$ |
| puoli- ja kokosilta | $U_\text{ex}\,x/2$ ja $U_\text{ex}\,x$, lineaarisia |
| suhdemittaus | AD-muuntimen referenssi herätteestä: herätteen muutos kumoutuu |
| johtimet | 2: johtimet mukana; 3: vain johtimien ero; 4: ei vaikutusta |

# Mittausketju

| Asia | Kaava tai sääntö |
|------|------------------|
| yhteismuotoinen vaimennus | CMRR = $20\log(A_d/A_{cm})$; erovahvistin enintään $(1 + G)/\text{toleranssi}$ |
| askel | LSB = $U_\text{ref}/2^N$ |
| kvantisointikohina | LSB$/\sqrt{12}$ |
| teholliset bitit | ENOB = (SINAD − 1,76 dB)/6,02 dB |
| keskiarvoistus | virhe $\propto 1/\sqrt{N}$, jos kohinaa on vähintään puoli askelta; harha jää |
| kahden pisteen kalibrointi | poistaa nolla- ja vahvistusvirheen; epälineaarisuus jää |
| sovite | jäännöskuvio paljastaa väärän mallin; ei käyttöä alueen ulkopuolella |
| hakutaulukko | interpolointivirhe $\propto$ askel$^2$ |

# Häiriöt

| Asia | Kaava tai sääntö |
|------|------------------|
| kapasitiivinen | $U \approx U_h\,\omega C_k R$ pienellä $R$; suojavaippa, pieni impedanssi |
| induktiivinen | $U = \omega B A$; kierretty pari, pieni silmukka |
| maasilmukka | maadoitus yhdestä pisteestä, differentiaalinen mittaus tai erotus |
| integrointi | vaimennus $\lvert\sin(\pi fT)/(\pi fT)\rvert$; nolla, kun $fT$ on kokonaisluku |
| verkkohurina | $T$ = 20 ms (50 Hz) tai 100 ms (50 ja 60 Hz) |
| lukittu vahvistin | kerro referenssin sinillä ja kosinilla, keskiarvoista; kohina $\propto 1/\sqrt{T}$ |

# Dynamiikka ja mittalaitteet

| Asia | Kaava tai sääntö |
|------|------------------|
| askelvaste | jäljellä $e^{-t/\tau}$: 37 % ($\tau$), 10 % (2,3 $\tau$), 1 % (4,6 $\tau$), 0,1 % (6,9 $\tau$) |
| seurantavirhe | $\tau \cdot$ muutosnopeus |
| anturin kaista | $1/(2\pi\tau)$ |
| näytetaajuus | vähintään 10 × kiinnostava taajuus; suodin tai integrointi ennen näytteenottoa |
| laskostunut hurina | näkyy taajuudella $\lvert f - k f_s\rvert$, voi olla vakiovirhe |
| suora laskenta | erottelukyky $1/T_\text{portti}$ (±1 pulssi) |
| käänteinen laskenta | suhteellinen erottelukyky $1/(f_\text{kello} T)$ |
| yleismittari | raja = % lukemasta + numerot × askel; pienin sopiva alue |
| keskiarvomittari | kanttiaalto +11 %, kolmioaalto −4 % |
| oskilloskooppi | $t_r \approx 0{,}35/f_\text{kaista}$; näytetty $\sqrt{t_s^2 + t_o^2}$ |
| 10:1-mittapää | kompensoitu, kun $R_1C_1 = R_2C_2$; kuorma 10 MΩ ja noin 11 pF |

# Tarkistuslista

- Mittaussuure on määritelty: mistä kohdasta, missä oloissa ja minkä
  ajan keskiarvona.
- Mittausmallissa on kaikki virhelähteet: anturi, kytkentä, mittalaite,
  ympäristö, laskenta ja asennus.
- Budjetti on laskettu, ja suurin osuus on tunnistettu.
- Yhteiset virhelähteet on mallinnettu omina suureinaan.
- Raakadata on katsottu kuvaajana: ei piikkejä, ryömintää eikä
  säännöllistä heilahtelua.
- Asettumista on odotettu vähintään viisi aikavakiota.
- Näytteenottoa edeltää suodin tai integrointi verkkojakson yli.
- Mittalaitteiden kalibrointi on voimassa ja alueet on kirjattu.
- Raakadata, yksiköt, UTC-aikaleimat ja taustatiedot on tallennettu.
- Tulos on ilmoitettu epävarmuuden ja kattavuuskertoimen kanssa.
