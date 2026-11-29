# Lopuksi {.runko-lahteet}

Tutoriaali alkoi mittauksesta, jonka lukemat olivat sadasosa-asteen
sisällä toisistaan ja yli asteen pielessä. Sen jälkeen käytiin läpi
kaikki, mitä tuon virheen löytämiseen ja hallintaan tarvitaan:
käsitteet, epävarmuuslaskenta, anturien ja mittausketjun virhelähteet,
kalibrointi, häiriöt ja dynamiikka. Yhteinen ajatus on, että mittaustulos
on väite, ja väitteelle pitää olla perustelu. Perustelu on
epävarmuusbudjetti, jossa jokainen virhelähde on nimetty ja arvioitu.

Kolme periaatetta toistui luvusta toiseen:

- Toistuvuus ei todista oikeellisuutta. Systemaattiset virheet löytyvät
  vain tuntemalla mittausketjun ja vertaamalla tunnettuun.
- Yhteinen virhe kumoutuu suhteessa ja erotuksessa. Silta,
  suhdemittaus, nelijohdinkytkentä, differentiaalinen mittaus ja
  kalibrointi ovat saman ajatuksen sovelluksia.
- Budjetti kertoo, mihin työ kannattaa kohdistaa. Suurin osuus hallitsee,
  ja muiden parantaminen on hukkaan heitettyä.

## Nyrkkisäännöt

| Asia | Nyrkkisääntö |
|------------------|----------------------------------------------------|
| tulos | arvo, epävarmuus, yksikkö ja kattavuuskerroin |
| pyöristys | epävarmuus kahdella merkitsevällä numerolla, arvo samaan desimaaliin |
| datalehden raja $\pm a$ | standardiepävarmuus $a/\sqrt{3}$ |
| näytön askel $q$ | standardiepävarmuus $q/\sqrt{12}$ |
| keskiarvo | epävarmuus $s/\sqrt{n}$, jos lukemat ovat riippumattomia eikä ryömintää ole |
| yhdistäminen | neliöllinen summa; kolmasosa suurimmasta lisää 5 % |
| laajennettu epävarmuus | $k = 2$ vastaa noin 95 %:a, kun jakauma on likimain normaali |
| vertailumittari | epävarmuus enintään neljäsosa kalibroitavasta |
| Pt100 | 0,39 Ω/°C; mittausvirta enintään 1 mA; neljä johdinta |
| NTC-jako | sarjavastus = termistorin resistanssi alueen keskellä |
| termopari K | noin 41 µV/°C; kylmäliitos mitattava |
| neljännessilta | lähtö $U_\text{ex}\,x/4$, epälineaarisuus $x/2$ |
| kuormitus | mittarin tuloresistanssi vähintään satakertainen lähteeseen nähden |
| erovahvistin | CMRR enintään $(1 + G)/\text{toleranssi}$ |
| keskiarvoistus | 4 × näytteitä = 1 bitti, jos kohinaa on vähintään puoli askelta |
| verkkohurina | integrointiaika verkkojakson monikerta: 20 ms tai 100 ms |
| asettuminen | 1 % vaatii 4,6 ja 0,1 % vaatii 6,9 aikavakiota |
| seurantavirhe | aikavakio kertaa muutosnopeus |
| näytetaajuus | vähintään kymmenkertainen kiinnostavaan taajuuteen nähden, ja suodin ennen muunninta |
| laskuri | suora laskenta ±1 pulssi; käänteinen laskenta $1/(f_\text{kello} T)$ |
| yleismittari | pienin alue, jolle lukema mahtuu |
| oskilloskooppi | $t_r \approx 0{,}35/f_\text{kaista}$; kaista 3–5 × signaalin kaista |

## Jatkotaidot

Mittaus on harvoin päämäärä sinänsä. Mittaustulosta käytetään
päätöksentekoon, ja tavallisin automaattinen päätöksentekijä on säädin.
Taito *Säätötekniikka* jatkaa tästä: mittaus on säätöpiirin
takaisinkytkentä, ja tämän tutoriaalin aikavakio, kohina ja
näytteenotto ovat siellä säädön suorituskyvyn rajoja.

Muita läheisiä taitoja:

- *Analogiaelektroniikka*: instrumentointivahvistimen, suotimien ja
  AD-muuntimien piiritekniikka sekä kohinabudjetti, joihin luvussa 7
  viitattiin.
- *Digitaalinen signaalinkäsittely*: digitaaliset suotimet,
  spektrianalyysi ja näytetaajuuden muunnos lukujen 9 ja 10 jatkoksi.
- *Mikrokontrollerit ja bare-metal-ohjelmointi* ja *Oheislaiteväylät*:
  AD-muuntimen ohjaus ajastimella, sieppaustoiminto taajuuden
  mittaukseen ja digitaalisten anturien lukeminen.
- *Lukujen esitys ja kiinteän pilkun aritmetiikka*: luvun 8
  linearisoinnin ja suodatuksen toteutus ilman liukulukuja.
- *Koneoppiminen*: kalibrointi ja anturien yhdistäminen
  datasta opittuina malleina; mittausepävarmuus on siellä opetusdatan
  kohinaa.

Mittaustekniikkaa oppii mittaamalla. Yleismittari, muutama vastus ja
termistori riittävät luvun 3 budjetin tekemiseen oikealle mittaukselle,
ja jo se opettaa lukemaan datalehtiä toisin silmin.

## Lähteet

- JCGM 100:2008. *Evaluation of measurement data: Guide to the
  expression of uncertainty in measurement* (GUM). Lukujen 3 ja 4
  menetelmä. <https://www.bipm.org/en/committees/jc/jcgm/publications>
- JCGM 101:2008. *Supplement 1 to the GUM: Propagation of distributions
  using a Monte Carlo method*. Luvun 4 Monte Carlo -menetelmä.
- JCGM 200:2012. *International vocabulary of metrology: Basic and
  general concepts and associated terms* (VIM). Luvun 2 käsitteet.
- BIPM. *The International System of Units (SI)*. 9. painos, 2019.
- IEC 60751. *Industrial platinum resistance thermometers and platinum
  temperature sensors*. Platinavastuksen ominaiskäyrä ja toleranssiluokat.
- IEC 60584-1. *Thermocouples: EMF specifications and tolerances*.
  Termoparien jännitetaulukot.
- Steinhart, J. S. ja Hart, S. R. "Calibration curves for thermistors".
  *Deep-Sea Research* 15(4), 1968.
- Horowitz, P. ja Hill, W. *The Art of Electronics*. 3. painos.
  Cambridge University Press, 2015. Mittausvahvistimet, häiriöt ja
  maadoitus.
- Morrison, R. *Grounding and Shielding: Circuits and
  Interference*, 6. painos. Wiley, 2016.
- Ott, H. W. *Electromagnetic Compatibility Engineering*. Wiley, 2009.
  Kytkeytymistavat ja suojaus.
- Kester, W. (toim.) *The Data Conversion Handbook*. Analog
  Devices, 2005. AD-muuntimien erittelyt ja ylinäytteistys.
- Taylor, J. R. *An Introduction to Error Analysis*, 2. painos.
  University Science Books, 1997.
- ngspice-projekti. *Ngspice User's Manual*. <https://ngspice.sourceforge.io/>
- Taitopuun muut tutoriaalit: *Todennäköisyys ja tilastot*,
  *Elektroniikan perusteet ja SPICE*, *Analogiaelektroniikka*,
  *Signaalit ja järjestelmät* ja *Säätötekniikka*.
