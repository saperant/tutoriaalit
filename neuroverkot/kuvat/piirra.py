"""Piirtää tutoriaalin kuvat samalla koodilla, joka näkyy tekstissä.

Käyttö: python3 kuvat/piirra.py [kohdehakemisto] [kuvan nimi ...]

Jokainen kuva lasketaan esimerkkitiedostojen funktioilla, joten kuvien
luvut ovat samat kuin testatuissa tulosteissa. Kuvat ovat versionhallinnassa;
ne tuotetaan uudelleen komennolla `make kuvat`."""

from __future__ import annotations

import importlib.util
import sys
from collections.abc import Callable
from pathlib import Path
from types import ModuleType

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.axes import Axes  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402
from matplotlib.figure import Figure  # noqa: E402

JUURI = Path(__file__).resolve().parent.parent
ESIMERKIT = JUURI / "esimerkit"
sys.path.insert(0, str(ESIMERKIT / "04-pienverkko"))
sys.path.insert(0, str(ESIMERKIT / "11-kielimalli"))

from aineistot import jaa, kaaret, numerot  # noqa: E402

KOROSTUS = "#8C2F8C"
TOINEN = "#C98A1B"
KOLMAS = "#2F7F8C"
HARMAA = "#5B6B70"
VAALEA = "#B8C4C8"
KARTTA = LinearSegmentedColormap.from_list("alue", ["#FFFFFF", KOROSTUS])
KAKSI = LinearSegmentedColormap.from_list(
    "kaksi", [TOINEN, "#FFFFFF", KOROSTUS])

plt.rcParams.update({
    "font.family": ["Inter", "DejaVu Sans"],
    "font.size": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.titlesize": 9,
    "legend.frameon": False,
})
METATIEDOT = {"Software": None}


def esimerkki(nimi: str) -> ModuleType:
    """Lataa esimerkkitiedoston moduulina."""
    polku = ESIMERKIT / nimi
    spec = importlib.util.spec_from_file_location(
        polku.stem.replace("-", "_"), polku)
    assert spec is not None and spec.loader is not None
    moduuli = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(moduuli)
    return moduuli


def uusi(leveys: float, korkeus: float) -> Figure:
    return Figure(figsize=(leveys, korkeus), dpi=200, layout="constrained")


def tallenna(fig: Figure, polku: Path) -> None:
    fig.savefig(polku, metadata=METATIEDOT)


def pisteet(ax: Axes, x: np.ndarray, y: np.ndarray) -> None:
    for luokka, vari, merkki in ((0, TOINEN, "o"), (1, KOROSTUS, "s")):
        valitut = x[y == luokka]
        ax.scatter(valitut[:, 0], valitut[:, 1], s=9, color=vari,
                   marker=merkki, linewidths=0)


def hila(x: np.ndarray, n: int = 200) -> tuple[np.ndarray, ...]:
    x0 = np.linspace(x[:, 0].min() - 0.3, x[:, 0].max() + 0.3, n)
    x1 = np.linspace(x[:, 1].min() - 0.3, x[:, 1].max() + 0.3, n)
    g0, g1 = np.meshgrid(x0, x1)
    return g0, g1, np.column_stack([g0.ravel(), g1.ravel()])


# --- Luku 1 -----------------------------------------------------------

def ensimmainen(polku: Path) -> None:
    m = esimerkki("01-ensimmainen.py")
    x, y, _, _ = m.aineisto()
    w, b = m.opeta_lineaarinen(x, y, askel=0.5, kierrokset=2000)
    p = m.opeta_verkko(x, y, piilo=8, askel=0.5, kierrokset=2000,
                       rng=np.random.default_rng(2))
    g0, g1, pist = hila(x)
    fig = uusi(6.2, 2.7)
    akselit = fig.subplots(1, 2, sharey=True)
    for ax, arvot, otsikko in (
            (akselit[0], m.sigmoidi(pist @ w + b), "Logistinen regressio"),
            (akselit[1], m.ennusta(pist, p), "Verkko, 8 piiloneuronia")):
        ax.contourf(g0, g1, arvot.reshape(g0.shape), levels=[0, 0.5, 1],
                    colors=["#F6E9CF", "#EBD6EB"])
        ax.contour(g0, g1, arvot.reshape(g0.shape), levels=[0.5],
                   colors=HARMAA, linewidths=1.0)
        pisteet(ax, x, y.astype(int))
        ax.set_title(otsikko)
        ax.set_xlabel("$x_1$")
    akselit[0].set_ylabel("$x_2$")
    tallenna(fig, polku)


# --- Luku 2 -----------------------------------------------------------

def aktivoinnit(polku: Path) -> None:
    z = np.linspace(-4, 4, 400)
    s = 1 / (1 + np.exp(-z))
    fig = uusi(6.2, 2.4)
    a, d = fig.subplots(1, 2)
    for ax, kayrat, otsikko in (
            (a, (s, np.tanh(z), np.maximum(z, 0)), "Aktivointifunktio"),
            (d, (s * (1 - s), 1 - np.tanh(z) ** 2, (z > 0).astype(float)),
             "Derivaatta")):
        for arvot, vari, nimi in zip(kayrat, (TOINEN, KOROSTUS, KOLMAS),
                                     ("sigmoidi", "tanh", "ReLU"),
                                     strict=True):
            ax.plot(z, arvot, color=vari, label=nimi, linewidth=1.4)
        ax.axhline(0, color=VAALEA, linewidth=0.6)
        ax.set_xlabel("$z$")
        ax.set_title(otsikko)
    a.set_ylim(-1.2, 2.2)
    d.set_ylim(-0.1, 1.2)
    a.legend(loc="upper left")
    tallenna(fig, polku)


def xor(polku: Path) -> None:
    m = esimerkki("02-xor.py")
    h, _ = m.verkko(m.X)
    fig = uusi(5.8, 2.5)
    vasen, oikea = fig.subplots(1, 2, width_ratios=[1.8, 2.8])
    for ax, p, nimet in ((vasen, m.X, ("$x_1$", "$x_2$")),
                         (oikea, h, ("$h_1$", "$h_2$"))):
        for luokka, vari, merkki in ((0, TOINEN, "o"), (1, KOROSTUS, "s")):
            valinta = luokka == m.Y
            ax.scatter(p[valinta, 0], p[valinta, 1], s=60, color=vari,
                       marker=merkki, zorder=3)
        ax.set_xlabel(nimet[0])
        ax.set_ylabel(nimet[1])
        ax.set_xlim(-0.4, 2.4 if ax is oikea else 1.4)
        ax.set_ylim(-0.4, 1.4)
        ax.set_aspect("equal")
    vasen.set_title("Syöte: ei erotu suoralla")
    oikea.set_title("Piilokerroksen jälkeen: erottuu")
    t = np.linspace(-0.4, 2.4, 2)
    oikea.plot(t, (t - 0.5) / 2, color=HARMAA, linewidth=1.0,
               linestyle="--")
    oikea.annotate("(0,1) ja (1,0)", (1, 0), (1.0, 0.45), fontsize=7,
                   color=HARMAA, ha="center",
                   arrowprops={"arrowstyle": "-", "color": HARMAA,
                               "linewidth": 0.6})
    tallenna(fig, polku)


def approksimaatio(polku: Path) -> None:
    m = esimerkki("02-approksimaatio.py")
    x = np.linspace(-1.5, 2.0, 700)
    fig = uusi(6.2, 2.6)
    ax = fig.subplots()
    ax.axvspan(-1, 1, color="#F3EEF3", zorder=0)
    ax.plot(x, m.kohde(x), color="black", linewidth=1.0, label="kohde")
    for leveys, vari in ((4, VAALEA), (16, TOINEN), (64, KOROSTUS)):
        w, b, c = m.sovita(leveys, np.random.default_rng(3))
        ax.plot(x, m.piilokerros(x, w, b) @ c, color=vari, linewidth=1.3,
                label=f"{leveys} neuronia")
    ax.set_ylim(-3.5, 3.5)
    ax.set_xlabel("$x$")
    ax.text(0.0, 3.0, "sovitusväli", ha="center", fontsize=7.5,
            color=HARMAA)
    ax.legend(ncols=4, loc="lower left", fontsize=7.5)
    tallenna(fig, polku)


# --- Luku 3 -----------------------------------------------------------

def takaisinlevitys(polku: Path) -> None:
    m = esimerkki("03-takaisinlevitys.py")
    x, y = kaaret(400, 0.15, np.random.default_rng(1))
    verkko = m.Verkko([2, 16, 16, 2], np.random.default_rng(2))
    kayra = m.opeta(verkko, x[:300], y[:300], askel=0.3, epookit=200,
                    era=32, rng=np.random.default_rng(3))
    g0, g1, pist = hila(x)
    fig = uusi(6.2, 2.6)
    vasen, oikea = fig.subplots(1, 2)
    vasen.plot(range(1, 201), kayra, color=KOROSTUS, linewidth=1.3)
    vasen.set_xlabel("epookki")
    vasen.set_ylabel("häviö (opetus)")
    vasen.set_yscale("log")
    p = verkko.eteen(pist)[-1][:, 1].reshape(g0.shape)
    oikea.contourf(g0, g1, p, levels=np.linspace(0, 1, 11), cmap=KAKSI,
                   alpha=0.55)
    oikea.contour(g0, g1, p, levels=[0.5], colors=HARMAA, linewidths=1.0)
    pisteet(oikea, x[:300], y[:300])
    oikea.set_xlabel("$x_1$")
    oikea.set_ylabel("$x_2$")
    tallenna(fig, polku)


# --- Luku 5 -----------------------------------------------------------

def laakso(polku: Path) -> None:
    m = esimerkki("05-optimoijat.py")
    tulokset = m.laaksokokeet()
    g0, g1 = np.meshgrid(np.linspace(-4.5, 1.5, 200),
                         np.linspace(-1.3, 1.3, 200))
    f = 0.5 * (g0 ** 2 + 100 * g1 ** 2)
    fig = uusi(6.2, 2.8)
    ax = fig.subplots()
    ax.contour(g0, g1, f, levels=[0.5, 2, 8, 20, 50, 100], colors=VAALEA,
               linewidths=0.6)
    for (nimi, (askelia, reitti)), vari in zip(
            tulokset.items(), (HARMAA, TOINEN, KOROSTUS), strict=True):
        r = np.array(reitti[:60])
        ax.plot(r[:, 0], r[:, 1], color=vari, linewidth=1.0, marker="o",
                markersize=1.8,
                label=f"{nimi.replace('.', ',')} ({askelia} askelta)")
    ax.plot(0, 0, marker="x", color="black", markersize=5)
    ax.set_xlabel("$w_1$")
    ax.set_ylabel("$w_2$")
    fig.legend(loc="outside lower center", ncols=3, fontsize=7.5)
    tallenna(fig, polku)


def aikataulu(polku: Path) -> None:
    m = esimerkki("05-aikataulu.py")
    fig = uusi(6.2, 2.5)
    vasen, oikea = fig.subplots(1, 2)
    askelia = 15 * 43
    vasen.plot([m.kosini(a, askelia, 0.3, askelia // 20)
                for a in range(askelia)], color=KOROSTUS, linewidth=1.3)
    vasen.axhline(0.3, color=TOINEN, linewidth=1.0, linestyle="--")
    vasen.set_xlabel("askel")
    vasen.set_ylabel("askelpituus $\\eta$")
    vasen.set_title("Lämmittely ja kosini")
    for huippu, aikataulutettu, vari, nimi in (
            (0.3, False, TOINEN, "vakio 0,3"),
            (0.3, True, KOROSTUS, "aikataulu, huippu 0,3")):
        haviot, _, _ = m.opeta(huippu, aikataulutettu)
        liukuva = np.convolve(haviot, np.ones(20) / 20, mode="valid")
        oikea.plot(liukuva, color=vari, linewidth=1.1, label=nimi)
    oikea.set_yscale("log")
    oikea.set_xlabel("askel")
    oikea.set_ylabel("erän häviö (liukuva keskiarvo)")
    oikea.legend(fontsize=7.5)
    tallenna(fig, polku)


def optimoijat(polku: Path) -> None:
    m = esimerkki("05-optimoijat.py")
    fig = uusi(4.6, 2.5)
    ax = fig.subplots()
    for nimi, vari in (("SGD", HARMAA), ("momentti 0.9", TOINEN),
                       ("Adam", KOROSTUS)):
        ax.plot(range(1, 11), m.opeta(nimi), color=vari, marker="o",
                markersize=3, linewidth=1.2, label=nimi.replace(".", ","))
    ax.set_yscale("log")
    ax.set_xlabel("epookki")
    ax.set_ylabel("häviö (opetus)")
    ax.legend()
    tallenna(fig, polku)


# --- Luku 6 -----------------------------------------------------------

def alustus(polku: Path) -> None:
    m = esimerkki("06-alustus.py")
    fig = uusi(6.2, 2.7)
    vasen, oikea = fig.subplots(1, 2)
    kerrokset = range(1, m.SYVYYS + 1)
    for aktivointi, kerroin, nimi, vari, tyyli in (
            ("tanh", 0.5, "tanh, 0,5/n", TOINEN, ":"),
            ("tanh", 1.0, "tanh, 1/n (Xavier)", TOINEN, "-"),
            ("relu", 1.0, "ReLU, 1/n", KOROSTUS, ":"),
            ("relu", 2.0, "ReLU, 2/n (He)", KOROSTUS, "-"),
            ("relu", 4.0, "ReLU, 4/n", KOROSTUS, "--")):
        h, g = m.mittaa(aktivointi, kerroin)
        vasen.plot(kerrokset, h, color=vari, linestyle=tyyli, linewidth=1.2,
                   label=nimi)
        oikea.plot(kerrokset, g, color=vari, linestyle=tyyli, linewidth=1.2)
    for ax, otsikko in ((vasen, "Aktivaatioiden hajonta (eteenpäin)"),
                        (oikea, "Gradientin normi (taaksepäin)")):
        ax.set_yscale("log")
        ax.set_xlabel("kerros")
        ax.set_title(otsikko)
    fig.legend(loc="outside lower center", ncols=5, fontsize=6.5,
               handlelength=1.8, columnspacing=1.2)
    tallenna(fig, polku)


def syva(polku: Path) -> None:
    m = esimerkki("06-syva.py")
    x, y = numerot()
    opetus, _ = jaa(len(y), 0.75, np.random.default_rng(0))
    fig = uusi(6.2, 2.6)
    vasen, oikea = fig.subplots(1, 2)
    for nimi, normalisointi, jaannos, vari, tyyli in (
            ("sellaisenaan", False, False, HARMAA, "-"),
            ("normalisointi", True, False, HARMAA, ":"),
            ("jäännöskytkentä", False, True, TOINEN, "-"),
            ("molemmat", True, True, KOROSTUS, "-")):
        verkko = m.SyvaVerkko(30, normalisointi, jaannos,
                              np.random.default_rng(1))
        kasvu = m.hairion_kasvu(verkko, x[opetus[:200]])
        vasen.plot(range(len(kasvu)), kasvu, color=vari, linestyle=tyyli,
                   linewidth=1.3, label=nimi)
        _, _, kayra, _ = m.koe(30, normalisointi, jaannos)
        oikea.plot(range(1, len(kayra) + 1), kayra, color=vari,
                   linestyle=tyyli, marker="o", markersize=3,
                   linewidth=1.2)
    vasen.set_yscale("log")
    vasen.set_xlabel("kerros")
    vasen.set_title("Häiriön suhteellinen kasvu ennen opetusta")
    oikea.set_yscale("log")
    oikea.set_xlabel("epookki")
    oikea.set_title("Häviö (opetus), askel 0,005")
    oikea.set_xticks(range(1, 6))
    fig.legend(loc="outside lower center", ncols=4, fontsize=7.5)
    tallenna(fig, polku)


# --- Luku 7 -----------------------------------------------------------

def ylisovitus(polku: Path) -> None:
    m = esimerkki("07-ylisovitus.py")
    loki = m.opeta()
    paras = m.pysaytys(loki["validointi"], karsivallisyys=20)
    fig = uusi(6.2, 2.6)
    vasen, oikea = fig.subplots(1, 2)
    epookit = range(1, len(loki["opetus"]) + 1)
    vasen.plot(epookit, loki["opetus"], color=TOINEN, linewidth=1.2,
               label="opetus")
    vasen.plot(epookit, loki["validointi"], color=KOROSTUS, linewidth=1.2,
               label="validointi")
    vasen.axvline(paras + 1, color=HARMAA, linewidth=0.8, linestyle="--")
    vasen.text(paras + 4, 1.9, "aikainen\npysäytys", fontsize=7,
               color=HARMAA, va="top")
    vasen.set_xlabel("epookki")
    vasen.set_ylabel("häviö")
    vasen.set_ylim(0, 2)
    vasen.legend(loc="upper right")
    oikea.plot(epookit, loki["osuvuus"], color=KOROSTUS, linewidth=1.2)
    oikea.axvline(paras + 1, color=HARMAA, linewidth=0.8, linestyle="--")
    oikea.set_xlabel("epookki")
    oikea.set_ylabel("osuvuus (validointi)")
    tallenna(fig, polku)


# --- Luku 8 -----------------------------------------------------------

def numerokuvat(polku: Path) -> None:
    x, y = numerot()
    fig = uusi(6.2, 1.5)
    akselit = fig.subplots(2, 10)
    for sarake in range(10):
        for rivi, kuva in enumerate(x[y == sarake][:2]):
            ax = akselit[rivi, sarake]
            ax.imshow(kuva.reshape(8, 8), cmap="gray_r", vmin=0, vmax=1)
            ax.set_axis_off()
    tallenna(fig, polku)


def suotimet(polku: Path) -> None:
    m = esimerkki("08-numerot.py")
    x, y, x_testi, _ = m.aineisto()
    malli = m.Konvoluutioverkko(np.random.default_rng(1))
    m.opeta(malli, x, y)
    kuva = x_testi[:1]
    kartat = malli.piirteet(kuva).arvo[0]
    fig = uusi(6.2, 2.1)
    akselit = fig.subplots(2, 9, width_ratios=[1.4] + [1] * 8)
    akselit[0, 0].imshow(kuva.reshape(8, 8), cmap="gray_r", vmin=0, vmax=1)
    akselit[0, 0].set_title("syöte", fontsize=7.5)
    akselit[1, 0].set_axis_off()
    akselit[0, 0].set_xticks([])
    akselit[0, 0].set_yticks([])
    akselit[0, 0].spines[:].set_visible(False)
    raja = float(np.abs(malli.suotimet[0].arvo).max())
    for k in range(8):
        ylempi, alempi = akselit[0, k + 1], akselit[1, k + 1]
        ylempi.imshow(malli.suotimet[0].arvo[k, 0], cmap=KAKSI, vmin=-raja,
                      vmax=raja)
        alempi.imshow(kartat[k], cmap=KARTTA, vmin=0)
        for ax in (ylempi, alempi):
            ax.set_xticks([])
            ax.set_yticks([])
            ax.spines[:].set_visible(True)
            ax.spines[:].set_color(VAALEA)
    akselit[0, 1].set_ylabel("suodin", fontsize=7.5)
    akselit[1, 1].set_ylabel("piirrekartta", fontsize=7.5)
    tallenna(fig, polku)


# --- Luku 9 -----------------------------------------------------------

def gradientti_ajassa(polku: Path) -> None:
    m = esimerkki("09-rnn.py")
    fig = uusi(4.8, 2.5)
    ax = fig.subplots()
    for nimi, luokka, vari in (
            ("takaisinkytketty", m.Takaisinkytketty, TOINEN),
            ("portitettu (GRU)", m.Portitettu, KOROSTUS)):
        g = m.gradientti_ajassa(luokka(np.random.default_rng(1)), 30)
        ax.plot(range(1, 31), g, color=vari, linewidth=1.3, label=nimi)
    ax.set_yscale("log")
    ax.set_xlabel("aika-askel $t$")
    ax.set_ylabel("gradientin normi tilan $h_t$ suhteen")
    ax.legend()
    tallenna(fig, polku)


# --- Luku 10 ----------------------------------------------------------

def huomio(polku: Path) -> None:
    m = esimerkki("10-kaanto.py")
    malli, _ = m.opeta(paikat=True)
    painot = m.huomiopainot(malli)
    h = esimerkki("10-huomio.py")
    koodi = h.paikkakoodaus(50, 32)
    fig = uusi(6.2, 2.7)
    vasen, oikea = fig.subplots(1, 2, width_ratios=[1, 1.5])
    vasen.imshow(painot, cmap=KARTTA, vmin=0, vmax=1)
    vasen.set_xlabel("syötteen paikka (avain)")
    vasen.set_ylabel("tulosteen paikka (kysely)")
    vasen.set_title("Huomiopainot: jonon kääntö")
    vasen.spines[:].set_visible(False)
    oikea.imshow(koodi.T, cmap=KAKSI, aspect="auto", vmin=-1, vmax=1)
    oikea.set_xlabel("paikka jonossa")
    oikea.set_ylabel("koodin ulottuvuus")
    oikea.set_title("Sinimuotoinen paikkakoodaus")
    oikea.spines[:].set_visible(False)
    tallenna(fig, polku)


# --- Luvut 11 ja 12 ---------------------------------------------------

_KIELIMALLI: dict[str, object] = {}


def _kielimallikoe() -> dict[str, object]:
    """Opettaa kielimallin kerran ja kirjaa häviöt 50 askeleen välein.
    Sama satunnaislukujono kuin esimerkissä, joten malli on sama."""
    if _KIELIMALLI:
        return _KIELIMALLI
    spec = importlib.util.spec_from_file_location(
        "kielimalli_main", ESIMERKIT / "11-kielimalli" / "main.py")
    assert spec is not None and spec.loader is not None
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    import kielimalli as km
    koe = m.Koe()
    askeleet, opetus, validointi = [0], [], []
    o, v = koe.haviot()
    opetus.append(o)
    validointi.append(v)
    for askel in range(50, 1201, 50):
        koe.opeta(50)
        o, v = koe.haviot()
        askeleet.append(askel)
        opetus.append(o)
        validointi.append(v)
        if askel == 300:
            lause = "lintu laulaa koivun oksalla."
            jono = km.koodaa(lause, koe.merkisto)
            koe.malli(jono[None, :])
            _KIELIMALLI["huomio"] = koe.malli.lohkot[0].huomio.painot[0]
            _KIELIMALLI["lause"] = lause
            alku = km.koodaa("lintu l", koe.merkisto)
            _KIELIMALLI["jakaumat"] = {
                t: km.seuraavan_jakauma(koe.malli, alku, t)
                for t in (0.3, 0.8, 1.5)}
            _KIELIMALLI["merkisto"] = koe.merkisto
    _KIELIMALLI.update(askeleet=askeleet, opetus=opetus,
                       validointi=validointi,
                       bigrammi=m.bigrammin_havio(
                           koe.opetus, koe.validointi, len(koe.merkisto)))
    return _KIELIMALLI


def kielimalli(polku: Path) -> None:
    k = _kielimallikoe()
    fig = uusi(6.2, 2.7)
    vasen, oikea = fig.subplots(1, 2, width_ratios=[1.25, 1])
    vasen.plot(k["askeleet"], k["opetus"], color=TOINEN, linewidth=1.3,
               label="opetus")
    vasen.plot(k["askeleet"], k["validointi"], color=KOROSTUS,
               linewidth=1.3, label="validointi")
    vasen.axhline(float(k["bigrammi"]), color=HARMAA,  # type: ignore[arg-type]
                  linewidth=0.8, linestyle="--")
    vasen.text(1200, float(k["bigrammi"]) - 0.06,  # type: ignore[arg-type]
               "bigrammi", fontsize=7, color=HARMAA, ha="right", va="top")
    vasen.axvline(300, color=VAALEA, linewidth=0.8)
    vasen.set_xlabel("opetusaskel")
    vasen.set_ylabel("häviö (nattia / merkki)")
    vasen.set_ylim(0, 3.4)
    vasen.legend(loc="lower left", fontsize=7.5)
    lause = str(k["lause"])
    oikea.imshow(k["huomio"], cmap=KARTTA, vmin=0, vmax=1)
    oikea.set_xticks(range(len(lause)), list(lause), fontsize=5.5)
    oikea.set_yticks(range(len(lause)), list(lause), fontsize=5.5)
    oikea.set_xlabel("avain", fontsize=7.5)
    oikea.set_ylabel("kysely", fontsize=7.5)
    oikea.spines[:].set_visible(False)
    tallenna(fig, polku)


def lampotila(polku: Path) -> None:
    k = _kielimallikoe()
    merkisto: list[str] = k["merkisto"]  # type: ignore[assignment]
    jakaumat: dict[float, np.ndarray] = k["jakaumat"]  # type: ignore[assignment]
    parhaat = np.argsort(jakaumat[1.5])[::-1][:8]
    nimet = [merkisto[i].replace(" ", "␣").replace("\n", "↵")
             for i in parhaat]
    fig = uusi(6.2, 2.0)
    akselit = fig.subplots(1, 3, sharey=True)
    for ax, (t, p) in zip(akselit, jakaumat.items(), strict=True):
        ax.bar(range(len(parhaat)), p[parhaat], color=KOROSTUS)
        ax.set_xticks(range(len(parhaat)), nimet)
        ax.set_title(f"lämpötila {str(t).replace('.', ',')}")
    akselit[0].set_ylabel("todennäköisyys")
    tallenna(fig, polku)


# --- Luku 13 ----------------------------------------------------------

def autoenkooderi(polku: Path) -> None:
    m = esimerkki("13-autoenkooderi.py")
    x, y, x_testi, y_testi = m.aineisto()
    malli = m.opeta(x)
    koodi_pca, _ = m.pca(x, x_testi, 2)
    koodi_ae = malli.koodi(x_testi).arvo
    fig = uusi(6.2, 2.9)
    akselit = fig.subplots(1, 2)
    varit = plt.get_cmap("tab10")
    for ax, koodi, otsikko in ((akselit[0], koodi_pca, "PCA"),
                               (akselit[1], koodi_ae, "Autoenkooderi")):
        for numero in range(10):
            valinta = y_testi == numero
            ax.scatter(koodi[valinta, 0], koodi[valinta, 1], s=5,
                       color=varit(numero), linewidths=0)
            keski = koodi[valinta].mean(axis=0)
            ax.text(keski[0], keski[1], str(numero), fontsize=9,
                    fontweight="bold", ha="center", va="center",
                    bbox={"boxstyle": "round,pad=0.15", "fc": "white",
                          "ec": "none", "alpha": 0.75})
        ax.set_title(otsikko)
        ax.set_xlabel("koodin 1. luku")
    akselit[0].set_ylabel("koodin 2. luku")
    tallenna(fig, polku)


# --- Luku 14 ----------------------------------------------------------

def vastakkainen(polku: Path) -> None:
    m = esimerkki("14-vastakkainen.py")
    verkko, x, y = m.opetettu()
    eps = 0.1
    muutettu = m.vastakkainen(verkko, x, y, eps)
    ennen = verkko(x).arvo.argmax(axis=1)
    jalkeen = verkko(muutettu).arvo.argmax(axis=1)
    valitut = np.flatnonzero((ennen == y) & (jalkeen != y))[:4]
    fig = uusi(6.2, 2.6)
    akselit = fig.subplots(3, 5, width_ratios=[0.9, 1, 1, 1, 1])
    for rivi, nimi in enumerate(("alkuperäinen", "muutos", "muutettu")):
        akselit[rivi, 0].text(1.0, 0.5, nimi, ha="right", va="center",
                              fontsize=8)
        akselit[rivi, 0].set_axis_off()
    for sarake, i in enumerate(valitut, start=1):
        kuvat = (x[i], muutettu[i] - x[i], muutettu[i])
        for rivi, kuva in enumerate(kuvat):
            ax = akselit[rivi, sarake]
            if rivi == 1:
                ax.imshow(kuva.reshape(8, 8), cmap=KAKSI, vmin=-eps,
                          vmax=eps)
            else:
                ax.imshow(kuva.reshape(8, 8), cmap="gray_r", vmin=0,
                          vmax=1)
            ax.set_xticks([])
            ax.set_yticks([])
            ax.spines[:].set_visible(True)
            ax.spines[:].set_color(VAALEA)
        akselit[0, sarake].set_title(f"verkko: {ennen[i]}", fontsize=8)
        akselit[2, sarake].set_xlabel(f"verkko: {jalkeen[i]}", fontsize=8)
    tallenna(fig, polku)


KUVAT: dict[str, Callable[[Path], None]] = {
    "ensimmainen": ensimmainen,
    "aktivoinnit": aktivoinnit,
    "xor": xor,
    "approksimaatio": approksimaatio,
    "takaisinlevitys": takaisinlevitys,
    "laakso": laakso,
    "optimoijat": optimoijat,
    "aikataulu": aikataulu,
    "alustus": alustus,
    "syva": syva,
    "ylisovitus": ylisovitus,
    "numerokuvat": numerokuvat,
    "suotimet": suotimet,
    "gradientti-ajassa": gradientti_ajassa,
    "huomio": huomio,
    "kielimalli": kielimalli,
    "lampotila": lampotila,
    "autoenkooderi": autoenkooderi,
    "vastakkainen": vastakkainen,
}


def main() -> None:
    kohde = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("kuvat")
    kohde.mkdir(parents=True, exist_ok=True)
    nimet = sys.argv[2:] or list(KUVAT)
    for nimi in nimet:
        KUVAT[nimi](kohde / f"{nimi}.png")
        print(f"{nimi}.png")


if __name__ == "__main__":
    main()
