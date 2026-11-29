---
title: Neuroverkot ja syväoppiminen
subtitle: Pikaopas · takaisinlevitys, optimointi, rakenteet ja vianetsintä
---

# Verkko ja takaisinlevitys

| Käsite | Kaava tai sisältö |
|-------------------|------------------------------------------------|
| kerros | $Z = A_{\text{ed}} W + \mathbf{b}$, $A = g(Z)$; rivit havaintoja |
| lähtö | viimeinen kerros lineaarinen; softmax häviön yhteydessä |
| lähtökerroksen virhe | $\Delta = (P - Y)/n$ (softmax + ristientropia) |
| aktivoinnin läpi | $\Delta = \partial L/\partial A \odot g'(Z)$ |
| painot | $\partial L/\partial W = A_{\text{ed}}^T \Delta$ |
| vakiotermi | $\partial L/\partial \mathbf{b} =$ $\Delta$:n sarakesummat |
| edelliselle kerrokselle | $\partial L/\partial A_{\text{ed}} = \Delta W^T$ |
| tarkistus | $(L(\theta+\varepsilon) - L(\theta-\varepsilon))/2\varepsilon$, $\varepsilon = 10^{-6}$; suht. virhe $< 10^{-6}$ |
| automaattinen derivointi | graafi eteenpäin, derivaatat käänteisessä topologisessa järjestyksessä; derivaatat summataan |

# Aktivointifunktiot

| Funktio | Derivaatta | Käyttö | Alustus (varianssi) |
|-------------|------------------|---------------------------|---------------|
| ReLU $\max(0,z)$ | 0 tai 1 | piilokerrosten oletus | He: $2/n$ |
| tanh | $1 - a^2$ | takaisinkytkentä, pienet verkot | Xavier: $1/n$ |
| sigmoidi | $a(1-a) \le 0{,}25$ | portit, todennäköisyys | Xavier: $1/n$ |

# Optimointi

| Menetelmä | Päivitys | Huomio |
|-------------|--------------------------------------|----------------------|
| SGD | $\theta \leftarrow \theta - \eta g$ | erän kohina $\propto 1/\sqrt{B}$ |
| momentti | $v \leftarrow \beta v - \eta g$; $\theta \leftarrow \theta + v$ | $\beta = 0{,}9$; tehollinen askel $\eta/(1-\beta)$ |
| Adam | $m \leftarrow \beta_1 m + (1-\beta_1) g$; $v \leftarrow \beta_2 v + (1-\beta_2) g^2$; $\theta \leftarrow \theta - \eta\, \hat m/(\sqrt{\hat v}+\varepsilon)$ | $\hat m = m/(1-\beta_1^t)$; askel $\approx \eta$ / parametri |
| AdamW | Adam + $\theta \leftarrow \theta - \eta\lambda\theta$ | vaimennus erillään gradientista |
| aikataulu | lämmittely + kosini kohti nollaa | suuri askel alussa, pieni lopussa |
| leikkaus | skaalaa $g$, jos $\lVert g \rVert >$ raja | räjähtävä gradientti |

# Syvä verkko

| Keino | Kaava | Vaikutus |
|-------------------|--------------------------------|---------------------------|
| alustus | $\mathrm{Var}(z) = n\sigma^2 \mathrm{E}[a^2]$, kerroin 1 | signaali säilyy alussa |
| kerrosnormalisointi | $\gamma \odot (\mathbf{x}-\mu)/\sqrt{\sigma^2+\varepsilon} + \beta$, havainnoittain | mittakaava säilyy; ei riipu erästä; jäännöshaaran sisään |
| eränormalisointi | sama piirteittäin erän yli | eri toiminta opetuksessa ja käytössä |
| jäännöskytkentä | $\mathbf{h} + f(\mathbf{h})$; derivaatta $I + \partial f/\partial \mathbf{h}$ | gradientilla suora reitti |

# Regularisointi

| Keino | Sisältö | Lähtöarvo |
|-------------------|------------------------------------------|---------------|
| aikainen pysäytys | paras malli validointihäviön mukaan | kärsivällisyys 10–20 |
| painojen vaimennus | $\mathbf{w} \leftarrow (1-\eta\lambda)\mathbf{w} - \eta\nabla L$ | 0,01–0,1 |
| dropout | nollaa osuuden $p$, jakaa loput $1-p$:llä; pois arvioinnissa | 0,1–0,5 |
| datan lisäys | luokan säilyttävät muunnokset | tehtävän mukaan |

# Rakenteet

| Rakenne | Ydin | Ominaisuus |
|-----------------|--------------------------------------------|--------------------------|
| konvoluutio | $S_{ij} = \sum_{u,v} K_{uv} X_{i+u,j+v}$; koko $\lfloor (H+2p-k)/s \rfloor + 1$ | painot jaettu paikassa; siirtoekvivariantti |
| poolaus | lohkon maksimi | pienentää karttaa; sietää pieniä siirtoja |
| takaisinkytkentä | $\mathbf{h}_t = \tanh(\mathbf{x}_t W_x + \mathbf{h}_{t-1} W_h + \mathbf{b})$ | painot jaettu ajassa; gradientti katoaa |
| GRU | $\mathbf{h}_t = (1-\mathbf{z}) \odot \mathbf{h}_{t-1} + \mathbf{z} \odot \tilde{\mathbf{h}}_t$ | portti säilyttää tilan |
| huomio | $\mathrm{softmax}(QK^T/\sqrt{d})\,V$ | etäisyys 1; työ $\propto T^2$; ei näe järjestystä |
| paikkakoodaus | opittu taulukko tai sini- ja kosiniaallot | lisätään upotukseen |
| transformer-lohko | $x \mathrel{+}= \mathrm{huomio}(\mathrm{LN}(x))$; $x \mathrel{+}= \mathrm{MLP}(\mathrm{LN}(x))$ | pinotaan; kausaalimaski kielimallissa |

# Kielimalli

| Käsite | Sisältö |
|-------------------|------------------------------------------------|
| tehtävä | $P(x_{t+1} \mid x_1 \dots x_t)$; häviö ristientropia; alussa $\ln V$ |
| perpleksiteetti | $e^{L}$: yhtä todennäköisten vaihtoehtojen määrä |
| token | sananosa (tavuparien yhdistäminen); malli ei näe kirjaimia |
| lämpötila | $p_i \propto e^{z_i/T}$; pieni $T$ terävöittää, suuri tasoittaa |
| konteksti-ikkuna | ainoa muisti; painot eivät muutu käytössä |
| parametrit | $\approx 12 d^2$ / lohko $+\ 2Vd$ (upotus ja lähtö) |
| rajat | todennäköinen ≠ tosi; katkaisupäivä; datan vinoumat; voi toistaa dataa |

# Opetussilmukka ja vianetsintä

```{.python tiedosto="esimerkit/04-pienverkko/main.py" osa="silmukka"}
```

Järjestys: gradientit nolliksi · eteenpäin · taaksepäin · askel.

| Oire | Syy | Kokeile |
|--------------------------|--------------------------|-----------------------------|
| häviö ei muutu | gradientti nolla | gradientin tarkistus, alustus |
| häviö kasvaa tai `nan` | askel liian suuri | pienempi $\eta$, lämmittely, leikkaus |
| häviö jää arvoon $\ln K$ | signaali ei kulje | alustus, normalisointi, jäännöskytkentä |
| opetus laskee, validointi nousee | ylisovitus | data, lisäys, vaimennus, dropout, pysäytys |
| molemmat korkeat | alisovitus tai datavirhe | suurempi malli, tarkista luokat |
| hyvä testi, huono käytössä | jakauman siirtymä, vuoto | vertaa käytön dataa opetusdataan |

Ennen opetusta: vertailumalli · häviön alkuarvo $\ln K$ · yhden erän
ylisovitus · askelpituuden haku logaritmisella asteikolla.
