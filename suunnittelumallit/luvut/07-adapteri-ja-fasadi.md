# Adapteri ja fasadi

**Adapteri** muuntaa yhden luokan rajapinnan toisen odottamaksi, jotta
yhteensopimattomat osat toimivat yhdessä. **Fasadi** tarjoaa
yksinkertaisen rajapinnan monimutkaisen alijärjestelmän päälle.

Käytä adapteria, kun käytät kirjastoa tai vanhaa koodia, jonka
rajapintaa et voi (tai halua) muuttaa. Käytä fasadia, kun
käyttäjän ei tarvitse tuntea alijärjestelmän osia.

## Esimerkki: vanha maksurajapinta

```{.python tiedosto="esimerkit/07-adapteri.py"}
```

```{.tuloste tiedosto="esimerkit/07-adapteri.odotettu"}
```

Adapteri kääntää uuden `maksa(summa: float)` -kutsun vanhaksi
`maksa_vanha(eurot, sentit)` -kutsuksi. Vanhaa koodia ei muutettu.

## Esimerkki: tilausfasadi

```{.python tiedosto="esimerkit/07-fasadi.py"}
```

```{.tuloste tiedosto="esimerkit/07-fasadi.odotettu"}
```

`TilausFasadi` piilottaa varaston, maksuliikenteen ja ilmoitukset
yhden `tilaa`-metodin taakse.

## Milloin ei käytetä

Adapteri ilman todellista yhteensopimattomuutta on turha välikerros.
Fasadi, joka vain välittää kaikki kutsut eteenpäin, ei yksinkertaista
mitään.

## Käytännössä

- Adapteri voi kääriä myös kokonaisen protokollan (esim. vanha
  tietokantaolio uuden kyselyrajapinnan taakse).
- Fasadi ei estä pääsyä alijärjestelmään — se vain tarjoaa oikotien.
- Älä piilota fasadin taakse niin paljon, että virheiden syy häviää.

## Itsearviointi

- Osaat kirjoittaa adapterin, joka sovittaa vanhan rajapinnan uuteen.
- Osaat rakentaa fasadin, joka piilottaa alijärjestelmän mutta ei
  sen virheitä.
- Osaat erottaa adapterin ja dekoraattorin: dekoraattori lisää
  toiminnallisuutta, adapteri muuttaa rajapintaa.
