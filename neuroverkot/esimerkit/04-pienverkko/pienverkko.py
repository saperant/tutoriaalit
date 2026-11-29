"""pienverkko: pieni neuroverkkokirjasto opetuskäyttöön.

Kirjastossa on kolme osaa, jotka rakennetaan tutoriaalin luvuissa 4–8:

1. Tensori: taulukko, joka muistaa, mistä se on laskettu, ja osaa
   levittää derivaatan takaisin (automaattinen derivointi).
2. Kerrokset ja häviöt, jotka on koottu tensorin operaatioista.
3. Optimoijat, jotka päivittävät parametreja gradientin avulla.

Kaikki laskenta on NumPya ja 64-bittisiä liukulukuja. Tavoite on
luettavuus, ei nopeus."""

from __future__ import annotations

from collections.abc import Callable, Iterator, Sequence
from typing import Any

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]
Indeksit = npt.NDArray[np.intp]


# @alku supista
def _supista(g: Taulukko, muoto: tuple[int, ...]) -> Taulukko:
    """Yleislähetyksen (broadcasting) käänteistoimi: jos operaatio
    monisti arvon usealle alkiolle, niiden derivaatat lasketaan yhteen."""
    while g.ndim > len(muoto):
        g = g.sum(axis=0)
    for akseli, koko in enumerate(muoto):
        if koko == 1 and g.shape[akseli] != 1:
            g = g.sum(axis=akseli, keepdims=True)
    return g
# @loppu supista


# @alku tensori
class Tensori:
    """Laskentagraafin solmu: arvo, häviön derivaatta arvon suhteen
    (grad) ja tieto siitä, mistä solmuista arvo laskettiin."""

    def __init__(self, arvo: npt.ArrayLike,
                 vanhemmat: Sequence[Tensori] = (),
                 taakse: Callable[[Taulukko], None] | None = None,
                 nimi: str = "") -> None:
        self.arvo: Taulukko = np.asarray(arvo, dtype=np.float64)
        self.grad: Taulukko = np.zeros_like(self.arvo)
        self.vanhemmat = tuple(vanhemmat)
        self._taakse = taakse
        self.nimi = nimi

    @property
    def muoto(self) -> tuple[int, ...]:
        return self.arvo.shape

    def jarjestys(self) -> list[Tensori]:
        """Solmut topologisessa järjestyksessä: jokainen solmu tulee
        vasta kaikkien niiden solmujen jälkeen, joista se on laskettu."""
        tulos: list[Tensori] = []
        nahty: set[int] = set()
        pino: list[tuple[Tensori, bool]] = [(self, False)]
        while pino:
            solmu, valmis = pino.pop()
            if valmis:
                tulos.append(solmu)
            elif id(solmu) not in nahty:
                nahty.add(id(solmu))
                pino.append((solmu, True))
                pino.extend((v, False) for v in solmu.vanhemmat
                            if id(v) not in nahty)
        return tulos

    def taaksepain(self) -> None:
        """Levittää derivaatan tästä solmusta (häviöstä) kaikkiin
        solmuihin, joista se riippuu. Jokainen solmu käsitellään kerran,
        käänteisessä laskentajärjestyksessä."""
        self.grad = np.ones_like(self.arvo)
        for solmu in reversed(self.jarjestys()):
            if solmu._taakse is not None:
                solmu._taakse(solmu.grad)
# @loppu tensori

    # @alku aritmetiikka
    def __add__(self, toinen: Tensori | float) -> Tensori:
        b = _tensoriksi(toinen)

        def taakse(g: Taulukko) -> None:
            self.grad += _supista(g, self.muoto)
            b.grad += _supista(g, b.muoto)
        return Tensori(self.arvo + b.arvo, (self, b), taakse)

    def __mul__(self, toinen: Tensori | float) -> Tensori:
        b = _tensoriksi(toinen)

        def taakse(g: Taulukko) -> None:
            self.grad += _supista(g * b.arvo, self.muoto)
            b.grad += _supista(g * self.arvo, b.muoto)
        return Tensori(self.arvo * b.arvo, (self, b), taakse)

    def __matmul__(self, b: Tensori) -> Tensori:
        def taakse(g: Taulukko) -> None:
            self.grad += _supista(g @ np.swapaxes(b.arvo, -1, -2),
                                  self.muoto)
            b.grad += _supista(np.swapaxes(self.arvo, -1, -2) @ g,
                               b.muoto)
        return Tensori(self.arvo @ b.arvo, (self, b), taakse)
    # @loppu aritmetiikka

    def __pow__(self, eksponentti: float) -> Tensori:
        def taakse(g: Taulukko) -> None:
            self.grad += g * eksponentti * self.arvo ** (eksponentti - 1)
        return Tensori(self.arvo ** eksponentti, (self,), taakse)

    def __neg__(self) -> Tensori:
        return self * -1.0

    def __sub__(self, toinen: Tensori | float) -> Tensori:
        return self + (-_tensoriksi(toinen))

    def __truediv__(self, toinen: Tensori | float) -> Tensori:
        return self * _tensoriksi(toinen) ** -1.0

    def __radd__(self, toinen: float) -> Tensori:
        return self + toinen

    def __rmul__(self, toinen: float) -> Tensori:
        return self * toinen

    def __rsub__(self, toinen: float) -> Tensori:
        return -self + toinen

    # @alku funktiot
    def tanh(self) -> Tensori:
        t = np.tanh(self.arvo)

        def taakse(g: Taulukko) -> None:
            self.grad += g * (1.0 - t * t)
        return Tensori(t, (self,), taakse)

    def relu(self) -> Tensori:
        def taakse(g: Taulukko) -> None:
            self.grad += g * (self.arvo > 0.0)
        return Tensori(np.maximum(self.arvo, 0.0), (self,), taakse)

    def sigmoidi(self) -> Tensori:
        s = 1.0 / (1.0 + np.exp(-self.arvo))

        def taakse(g: Taulukko) -> None:
            self.grad += g * s * (1.0 - s)
        return Tensori(s, (self,), taakse)
    # @loppu funktiot

    def exp(self) -> Tensori:
        e = np.exp(self.arvo)

        def taakse(g: Taulukko) -> None:
            self.grad += g * e
        return Tensori(e, (self,), taakse)

    def log(self) -> Tensori:
        def taakse(g: Taulukko) -> None:
            self.grad += g / self.arvo
        return Tensori(np.log(self.arvo), (self,), taakse)

    # @alku muoto
    def summa(self, akseli: int | None = None,
              sailyta: bool = False) -> Tensori:
        if akseli is None:
            arvo: Taulukko = np.asarray(self.arvo.sum())
        else:
            arvo = self.arvo.sum(axis=akseli, keepdims=True)
            if not sailyta:
                arvo = arvo.squeeze(akseli)

        def taakse(g: Taulukko) -> None:
            if akseli is not None and not sailyta:
                g = np.expand_dims(g, akseli)
            self.grad += np.broadcast_to(g, self.muoto)
        return Tensori(arvo, (self,), taakse)

    def keskiarvo(self, akseli: int | None = None,
                  sailyta: bool = False) -> Tensori:
        maara = (self.arvo.size if akseli is None
                 else self.arvo.shape[akseli])
        return self.summa(akseli, sailyta) * (1.0 / maara)

    def muotoile(self, *muoto: int) -> Tensori:
        def taakse(g: Taulukko) -> None:
            self.grad += g.reshape(self.muoto)
        return Tensori(self.arvo.reshape(muoto), (self,), taakse)

    def vaihda(self, a: int, b: int) -> Tensori:
        def taakse(g: Taulukko) -> None:
            self.grad += np.swapaxes(g, a, b)
        return Tensori(np.swapaxes(self.arvo, a, b), (self,), taakse)

    def __getitem__(self, indeksi: Any) -> Tensori:
        """Poiminta. Sama alkio voi tulla poimituksi monta kertaa
        (upotustaulukon rivi), joten derivaatat lisätään add.at:lla."""
        def taakse(g: Taulukko) -> None:
            np.add.at(self.grad, indeksi, g)
        return Tensori(self.arvo[indeksi], (self,), taakse)
    # @loppu muoto


def _tensoriksi(x: Tensori | float | Taulukko) -> Tensori:
    return x if isinstance(x, Tensori) else Tensori(x)


# @alku softmax
def softmax(z: Tensori) -> Tensori:
    """Softmax viimeisen akselin yli. Jakobiaani on diag(s) - s s^T,
    joten taaksepäin kulkee s * (g - sum(g * s))."""
    e = np.exp(z.arvo - z.arvo.max(axis=-1, keepdims=True))
    s = np.asarray(e / e.sum(axis=-1, keepdims=True))

    def taakse(g: Taulukko) -> None:
        z.grad += s * (g - (g * s).sum(axis=-1, keepdims=True))
    return Tensori(s, (z,), taakse)


def ristientropia(logitit: Tensori, luokat: Indeksit) -> Tensori:
    """Keskimääräinen ristientropia. Softmax ja logaritmi lasketaan
    yhdessä: se on numeerisesti vakaa, ja derivaatta logittien suhteen
    on yksinkertaisesti (todennäköisyydet - oikea luokka) / n."""
    z = logitit.arvo.reshape(-1, logitit.muoto[-1])
    oikeat = luokat.reshape(-1)
    z = z - z.max(axis=1, keepdims=True)
    logp = z - np.log(np.exp(z).sum(axis=1, keepdims=True))
    n = len(oikeat)

    def taakse(g: Taulukko) -> None:
        d = np.exp(logp)
        d[np.arange(n), oikeat] -= 1.0
        logitit.grad += (g * d / n).reshape(logitit.muoto)
    return Tensori(-logp[np.arange(n), oikeat].mean(), (logitit,), taakse)
# @loppu softmax


def neliovirhe(ennuste: Tensori, kohde: Taulukko) -> Tensori:
    """Keskimääräinen neliövirhe."""
    ero = ennuste - Tensori(kohde)
    return (ero * ero).keskiarvo()


# @alku kerros
def alusta(rng: np.random.Generator, sisaan: int, ulos: int,
           tapa: str = "he") -> Taulukko:
    """Painomatriisin alkuarvot. Hajonta valitaan niin, että signaalin
    varianssi säilyy kerroksesta toiseen (luku 6)."""
    hajonta = {"he": np.sqrt(2.0 / sisaan),
               "xavier": np.sqrt(1.0 / sisaan)}[tapa]
    return np.asarray(rng.normal(0.0, hajonta, (sisaan, ulos)))


class Lineaarinen:
    """Täysin kytketty kerros: x W + b. Syötteen rivit ovat havaintoja."""

    def __init__(self, sisaan: int, ulos: int, rng: np.random.Generator,
                 tapa: str = "he") -> None:
        self.w = Tensori(alusta(rng, sisaan, ulos, tapa))
        self.b = Tensori(np.zeros(ulos))

    def __call__(self, x: Tensori) -> Tensori:
        return x @ self.w + self.b

    def parametrit(self) -> list[Tensori]:
        return [self.w, self.b]


class Verkko:
    """Monikerrosverkko: lineaariset kerrokset ja niiden välissä
    aktivointifunktio. Viimeisen kerroksen tulos jätetään
    aktivoimatta (logitit tai regressioarvo)."""

    def __init__(self, koot: Sequence[int], rng: np.random.Generator,
                 aktivointi: str = "relu") -> None:
        tapa = "he" if aktivointi == "relu" else "xavier"
        self.kerrokset = [Lineaarinen(a, b, rng, tapa)
                          for a, b in zip(koot, koot[1:], strict=False)]
        self.aktivointi = aktivointi

    def __call__(self, x: Tensori | Taulukko) -> Tensori:
        h = _tensoriksi(x)
        for kerros in self.kerrokset[:-1]:
            z = kerros(h)
            h = z.relu() if self.aktivointi == "relu" else z.tanh()
        return self.kerrokset[-1](h)

    def parametrit(self) -> list[Tensori]:
        return [p for k in self.kerrokset for p in k.parametrit()]
# @loppu kerros


# @alku tarkistus
def gradientin_tarkistus(havio: Callable[[], Tensori],
                         parametrit: Sequence[Tensori],
                         eps: float = 1e-6) -> float:
    """Vertaa takaisinlevityksen gradienttia keskeisdifferenssiin
    jokaiselle parametrin alkiolle. Palauttaa suurimman suhteellisen
    virheen; oikein toteutetulle operaatiolle se on luokkaa 1e-8."""
    for p in parametrit:
        p.grad = np.zeros_like(p.arvo)
    havio().taaksepain()
    pahin = 0.0
    for p in parametrit:
        analyyttinen = p.grad.copy()
        for i in np.ndindex(*p.muoto):
            alkuperainen = float(p.arvo[i])
            p.arvo[i] = alkuperainen + eps
            ylos = float(havio().arvo)
            p.arvo[i] = alkuperainen - eps
            alas = float(havio().arvo)
            p.arvo[i] = alkuperainen
            numeerinen = (ylos - alas) / (2 * eps)
            ero = abs(numeerinen - float(analyyttinen[i]))
            mitta = max(abs(numeerinen), abs(float(analyyttinen[i])), 1e-8)
            pahin = max(pahin, ero / mitta)
    return pahin
# @loppu tarkistus


# @alku erat
def erat(n: int, koko: int, rng: np.random.Generator) -> Iterator[Indeksit]:
    """Yhden epookin mini-erät: havainnot sekoitetaan ja jaetaan
    koko-kokoisiin paloihin. Jokainen havainto on mukana kerran."""
    jarjestys = rng.permutation(n)
    for alku in range(0, n, koko):
        yield jarjestys[alku:alku + koko]
# @loppu erat


def osuvuus(logitit: Tensori, luokat: Indeksit) -> float:
    """Oikein luokiteltujen osuus."""
    return float(np.mean(logitit.arvo.argmax(axis=-1) == luokat))


# @alku sgd
class SGD:
    """Stokastinen gradienttimenetelmä, valinnaisesti momentilla.
    vaimennus on painojen vaimennus (L2-sakko gradienttiin lisättynä)."""

    def __init__(self, parametrit: Sequence[Tensori], askel: float,
                 momentti: float = 0.0, vaimennus: float = 0.0) -> None:
        self.parametrit = list(parametrit)
        self.askel = askel
        self.momentti = momentti
        self.vaimennus = vaimennus
        self.nopeus = [np.zeros_like(p.arvo) for p in self.parametrit]

    def nollaa(self) -> None:
        for p in self.parametrit:
            p.grad = np.zeros_like(p.arvo)

    def paivita(self) -> None:
        for p, v in zip(self.parametrit, self.nopeus, strict=True):
            g = p.grad + self.vaimennus * p.arvo
            v *= self.momentti
            v -= self.askel * g
            p.arvo += v
# @loppu sgd


# @alku adam
class Adam:
    """Adam: gradientin liukuva keskiarvo (m) jaettuna gradientin
    neliön liukuvan keskiarvon neliöjuurella (v). Jokainen parametri saa
    oman askelpituutensa. Painojen vaimennus tehdään erillään
    gradientista (AdamW)."""

    def __init__(self, parametrit: Sequence[Tensori], askel: float = 1e-3,
                 b1: float = 0.9, b2: float = 0.999, eps: float = 1e-8,
                 vaimennus: float = 0.0) -> None:
        self.parametrit = list(parametrit)
        self.askel, self.b1, self.b2, self.eps = askel, b1, b2, eps
        self.vaimennus = vaimennus
        self.m = [np.zeros_like(p.arvo) for p in self.parametrit]
        self.v = [np.zeros_like(p.arvo) for p in self.parametrit]
        self.t = 0

    def nollaa(self) -> None:
        for p in self.parametrit:
            p.grad = np.zeros_like(p.arvo)

    def paivita(self) -> None:
        self.t += 1
        for p, m, v in zip(self.parametrit, self.m, self.v, strict=True):
            m *= self.b1
            m += (1 - self.b1) * p.grad
            v *= self.b2
            v += (1 - self.b2) * p.grad ** 2
            # Alussa m ja v ovat nollia, joten keskiarvot ovat liian
            # pieniä. Jako korjaa harhan.
            m_korjattu = m / (1 - self.b1 ** self.t)
            v_korjattu = v / (1 - self.b2 ** self.t)
            p.arvo -= self.askel * (m_korjattu / (np.sqrt(v_korjattu)
                                                  + self.eps)
                                    + self.vaimennus * p.arvo)
# @loppu adam


# @alku normalisointi
def kerrosnormalisointi(x: Tensori, kerroin: Tensori, siirto: Tensori,
                        eps: float = 1e-5) -> Tensori:
    """Vakioi jokaisen havainnon piirteet (viimeinen akseli) nollaan
    keskiarvoon ja yksikkövarianssiin ja skaalaa ne sitten opittavilla
    parametreilla. Koottu tensorin operaatioista, joten derivaatta
    tulee automaattisesti."""
    keskitetty = x - x.keskiarvo(-1, sailyta=True)
    varianssi = (keskitetty * keskitetty).keskiarvo(-1, sailyta=True)
    return keskitetty * (varianssi + eps) ** -0.5 * kerroin + siirto
# @loppu normalisointi


# @alku pudotus
def pudotus(x: Tensori, osuus: float, rng: np.random.Generator,
            opetus: bool) -> Tensori:
    """Dropout: opetuksessa nollaa satunnaisen osuuden arvoista ja
    skaalaa loput, jotta odotusarvo säilyy. Ennustettaessa ei tee
    mitään."""
    if not opetus or osuus == 0.0:
        return x
    maski = (rng.random(x.muoto) >= osuus) / (1.0 - osuus)
    return x * Tensori(maski)
# @loppu pudotus


# @alku konvoluutio
def konvoluutio(x: Tensori, w: Tensori) -> Tensori:
    """Kaksiulotteinen konvoluutio ilman täytettä, askel 1.
    x: (kuvia, kanavia, korkeus, leveys), w: (suotimia, kanavia, kk, kl).
    Jokainen lähdön arvo on suotimen ja kuvan ikkunan pistetulo."""
    kk, kl = w.muoto[2], w.muoto[3]
    ikkunat = np.lib.stride_tricks.sliding_window_view(
        x.arvo, (kk, kl), axis=(2, 3))     # (n, c, H, L, kk, kl)
    korkeus, leveys = ikkunat.shape[2], ikkunat.shape[3]
    tulos = np.tensordot(ikkunat, w.arvo, axes=([1, 4, 5], [1, 2, 3]))

    def taakse(g: Taulukko) -> None:       # g: (n, suotimia, H, L)
        w.grad += np.tensordot(g, ikkunat, axes=([0, 2, 3], [0, 2, 3]))
        for i in range(kk):
            for j in range(kl):
                osa = np.tensordot(g, w.arvo[:, :, i, j], axes=([1], [0]))
                x.grad[:, :, i:i + korkeus, j:j + leveys] += (
                    osa.transpose(0, 3, 1, 2))
    return Tensori(tulos.transpose(0, 3, 1, 2), (x, w), taakse)


def poolaus(x: Tensori) -> Tensori:
    """2 x 2 -maksimipoolaus: jokaisesta neljän pikselin lohkosta jää
    suurin arvo. Derivaatta kulkee vain sille pikselille, joka voitti."""
    n, c, korkeus, leveys = x.muoto
    lohkot = (x.arvo.reshape(n, c, korkeus // 2, 2, leveys // 2, 2)
              .transpose(0, 1, 2, 4, 3, 5)
              .reshape(n, c, korkeus // 2, leveys // 2, 4))
    voittaja = lohkot.argmax(axis=-1)[..., None]

    def taakse(g: Taulukko) -> None:
        hajautettu = np.zeros_like(lohkot)
        np.put_along_axis(hajautettu, voittaja, g[..., None], axis=-1)
        x.grad += (hajautettu
                   .reshape(n, c, korkeus // 2, leveys // 2, 2, 2)
                   .transpose(0, 1, 2, 4, 3, 5)
                   .reshape(x.muoto))
    return Tensori(np.take_along_axis(lohkot, voittaja, axis=-1)[..., 0],
                   (x,), taakse)
# @loppu konvoluutio


# @alku huomio
class Itsehuomio:
    """Yhden pään itsehuomio. Jokainen jonon paikka muodostaa kyselyn,
    vertaa sitä kaikkien paikkojen avaimiin ja kokoaa arvoista
    painotetun keskiarvon."""

    def __init__(self, d: int, rng: np.random.Generator) -> None:
        self.kysely = Lineaarinen(d, d, rng, "xavier")
        self.avain = Lineaarinen(d, d, rng, "xavier")
        self.arvo = Lineaarinen(d, d, rng, "xavier")
        self.ulos = Lineaarinen(d, d, rng, "xavier")
        self.skaala = 1.0 / np.sqrt(d)
        self.painot: Taulukko = np.zeros(0)

    def __call__(self, x: Tensori, maski: Taulukko | None = None) -> Tensori:
        """x: (jonoja, pituus, d). maski: (pituus, pituus), jossa
        kielletyissä kohdissa on suuri negatiivinen luku."""
        q, k, v = self.kysely(x), self.avain(x), self.arvo(x)
        pisteet = (q @ k.vaihda(-1, -2)) * self.skaala
        if maski is not None:
            pisteet = pisteet + Tensori(maski)
        painot = softmax(pisteet)          # (jonoja, pituus, pituus)
        self.painot = painot.arvo          # talteen kuvia varten
        return self.ulos(painot @ v)

    def parametrit(self) -> list[Tensori]:
        return [p for osa in (self.kysely, self.avain, self.arvo, self.ulos)
                for p in osa.parametrit()]
# @loppu huomio


# @alku lohko
class Lohko:
    """Transformer-lohko: itsehuomio ja pieni täysin kytketty verkko,
    kummankin edellä kerrosnormalisointi ja ympärillä jäännöskytkentä."""

    def __init__(self, d: int, rng: np.random.Generator) -> None:
        self.huomio = Itsehuomio(d, rng)
        self.laajennus = Lineaarinen(d, 4 * d, rng, "he")
        self.supistus = Lineaarinen(4 * d, d, rng, "xavier")
        self.normit = [Tensori(np.ones(d)), Tensori(np.zeros(d)),
                       Tensori(np.ones(d)), Tensori(np.zeros(d))]

    def __call__(self, x: Tensori, maski: Taulukko | None = None) -> Tensori:
        k1, s1, k2, s2 = self.normit
        x = x + self.huomio(kerrosnormalisointi(x, k1, s1), maski)
        h = self.laajennus(kerrosnormalisointi(x, k2, s2)).relu()
        return x + self.supistus(h)

    def parametrit(self) -> list[Tensori]:
        return [*self.huomio.parametrit(), *self.laajennus.parametrit(),
                *self.supistus.parametrit(), *self.normit]


def kausaalimaski(pituus: int) -> Taulukko:
    """Maski, joka estää paikkaa näkemästä itseään myöhempiä paikkoja."""
    return np.triu(np.full((pituus, pituus), -1e9), k=1)
# @loppu lohko
