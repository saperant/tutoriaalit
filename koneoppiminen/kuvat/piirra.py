"""Piirtää tutoriaalin kuvat. Käyttö: python3 kuvat/piirra.py KOHDE

Kuvat commitoidaan, joten tätä ei ajeta testeissä. Kuvien data ja
mallit tulevat suoraan lukujen testatuista esimerkeistä: esimerkkitiedosto
ladataan moduulina ja sen funktioita kutsutaan samoilla siemenillä.
"""

import importlib.util
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

import numpy as np
import numpy.typing as npt
from matplotlib import rcParams
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from sklearn.linear_model import LogisticRegression

KOROSTUS = "#8C2F8C"
TOINEN = "#C98A1B"
HARMAA = "#5B6B70"
VAALEA = "#B8C4C8"
rcParams["font.family"] = ["Inter", "DejaVu Sans"]
rcParams["font.size"] = 9
rcParams["axes.spines.top"] = False
rcParams["axes.spines.right"] = False
METATIEDOT = {"Software": None}
Taulukko = npt.NDArray[np.float64]
ESIMERKIT = Path(__file__).resolve().parent.parent / "esimerkit"


def esimerkki(nimi: str) -> Any:
    """Lataa esimerkkitiedoston moduulina (nimessä on väliviiva, joten
    tavallinen import ei käy)."""
    maarittely = importlib.util.spec_from_file_location(
        nimi.replace("-", "_"), ESIMERKIT / f"{nimi}.py")
    assert maarittely is not None and maarittely.loader is not None
    moduuli: ModuleType = importlib.util.module_from_spec(maarittely)
    maarittely.loader.exec_module(moduuli)
    return moduuli


def tallenna(fig: Figure, polku: Path) -> None:
    fig.savefig(polku, metadata=METATIEDOT)


def uusi(leveys: float = 4.6, korkeus: float = 2.8) -> Figure:
    return Figure(figsize=(leveys, korkeus), dpi=200, layout="constrained")


def selite(ax: Axes, **asetukset: Any) -> None:
    ax.legend(frameon=False, fontsize=7.5, **asetukset)


def ensimmainen(polku: Path) -> None:
    """Ulkomuisti ja suora: 40 asuntoa ja kummankin mallin ennuste."""
    m = esimerkki("01-ensimmainen")
    rng = np.random.default_rng(1)
    ala, vuokra = m.asunnot(40, rng)
    x = np.linspace(20, 90, 1401)
    fig = uusi(4.6, 2.7)
    ax = fig.add_subplot()
    ax.plot(x, m.ulkomuisti(ala, vuokra, x), color=VAALEA, linewidth=1,
            label="ulkomuisti")
    ax.plot(x, m.suora(ala, vuokra, x), color=KOROSTUS, linewidth=1.4,
            label="suora")
    ax.plot(x, 300 + 14 * x, color="black", linewidth=0.8, linestyle="--",
            label="todellinen riippuvuus")
    ax.plot(ala, vuokra, "o", color=HARMAA, markersize=3,
            label="opetusaineisto")
    ax.set(xlabel="pinta-ala (m²)", ylabel="vuokra (€/kk)")
    selite(ax, loc="upper left")
    tallenna(fig, polku)


def asteet(polku: Path) -> None:
    """Polynomisovitukset ja virhe asteen funktiona."""
    m = esimerkki("02-asteet")
    rng = np.random.default_rng(7)
    x, y = m.aineisto(100, rng)
    opetus, validointi, _ = m.jaa(len(x), (0.4, 0.3, 0.3), rng)
    fig = uusi(6.2, 2.7)
    vasen, oikea = fig.subplots(1, 2)
    t = np.linspace(-2, 2, 801)
    vasen.plot(x[opetus], y[opetus], "o", color=HARMAA, markersize=2.5,
               label="opetusaineisto")
    vasen.plot(t, m.kohde(t), color="black", linewidth=0.8, linestyle="--",
               label="kohde")
    for aste, vari in ((1, VAALEA), (9, KOROSTUS), (20, TOINEN)):
        vasen.plot(t, m.sovita(x[opetus], y[opetus], aste)(t), color=vari,
                   linewidth=1.2, label=f"aste {aste}")
    vasen.set(xlabel="x", ylabel="y", ylim=(-2.6, 2.6))
    selite(vasen, loc="upper left", ncols=2)
    lista = list(range(1, 21))
    e_opetus = [m.rmse(m.sovita(x[opetus], y[opetus], a), x[opetus],
                       y[opetus]) for a in lista]
    e_val = [m.rmse(m.sovita(x[opetus], y[opetus], a), x[validointi],
                    y[validointi]) for a in lista]
    oikea.plot(lista, e_opetus, "o-", color=HARMAA, markersize=2.5,
               linewidth=1, label="opetusvirhe")
    oikea.plot(lista, e_val, "o-", color=KOROSTUS, markersize=2.5,
               linewidth=1, label="validointivirhe")
    oikea.axhline(0.3, color="black", linewidth=0.6, linestyle=":")
    oikea.text(20, 0.285, "kohina", fontsize=7.5, va="top", ha="right")
    oikea.set(xlabel="polynomin aste", ylabel="RMSE", ylim=(0, 1.2),
              xticks=[1, 5, 10, 15, 20])
    selite(oikea, loc="upper center")
    tallenna(fig, polku)


def kantafunktiot(polku: Path) -> None:
    """Sähkönkulutus vuodenpäivän funktiona: suora ja jaksollinen malli."""
    m = esimerkki("03-kantafunktiot")
    rng = np.random.default_rng(5)
    paiva, viikonloppu, y = m.kulutus(300, rng)
    fig = uusi(4.8, 2.7)
    ax = fig.add_subplot()
    arki = viikonloppu == 0
    ax.plot(paiva[arki], y[arki], "o", color=HARMAA, markersize=2.2,
            label="arkipäivä")
    ax.plot(paiva[~arki], y[~arki], "o", color=VAALEA, markersize=2.2,
            label="viikonloppu")
    t = np.linspace(0, 364, 365)
    nolla = np.zeros(len(t))
    for piirteet, vari, nimi in (
            (m.suorat_piirteet, "black", "päivä sellaisenaan"),
            (m.jaksolliset_piirteet, KOROSTUS, "sini ja kosini")):
        w = np.linalg.lstsq(piirteet(paiva, viikonloppu), y, rcond=None)[0]
        ax.plot(t, piirteet(t, nolla) @ w, color=vari, linewidth=1.3,
                label=nimi + " (arki)")
    ax.set(xlabel="vuodenpäivä", ylabel="kulutus (kWh)", ylim=(-60, 580))
    selite(ax, loc="lower center", ncols=2)
    tallenna(fig, polku)


def gradientti(polku: Path) -> None:
    """Gradienttimenetelmän polku häviön tasa-arvokäyrillä ennen ja
    jälkeen piirteiden vakioinnin (vakiotermi eliminoitu keskittämällä)."""
    m = esimerkki("04-gradientti")
    rng = np.random.default_rng(11)
    x, y = m.aineisto(rng)
    yk = y - y.mean()
    keskitetty = x - x.mean(axis=0)
    # Vasemmalla vain huoneluku on venytetty, jotta kuva pysyy luettavana.
    osittain = keskitetty / np.array([x[:, 0].std() / 4, x[:, 1].std()])
    vakioitu = keskitetty / x.std(axis=0)
    fig = uusi(6.2, 2.8)
    akselit = fig.subplots(1, 2)
    for ax, a, otsikko in ((akselit[0], osittain, "piirteet eri mittakaavassa"),
                           (akselit[1], vakioitu, "vakioidut piirteet")):
        paras = np.linalg.lstsq(a, yk, rcond=None)[0]
        askel = 0.8 * m.suurin_askel(a)
        w = np.zeros(2)
        polku_w = [w]
        for _ in range(30):
            w = w - askel * m.gradientti(a, yk, w)
            polku_w.append(w)
        p = np.array(polku_w)
        sade = 1.25 * float(np.max(np.abs(p - paras)))
        u = np.linspace(paras[0] - sade, paras[0] + sade, 161)
        v = np.linspace(paras[1] - sade, paras[1] + sade, 161)
        uu, vv = np.meshgrid(u, v)
        ww = np.stack([uu.ravel(), vv.ravel()], axis=1)
        h = (np.mean((ww @ a.T - yk) ** 2, axis=1) / 2).reshape(uu.shape)
        tasot = h.min() + (h.max() - h.min()) * np.linspace(0.02, 1, 9) ** 2
        ax.contour(uu, vv, h, levels=tasot, colors=VAALEA, linewidths=0.7)
        ax.plot(p[:, 0], p[:, 1], "o-", color=KOROSTUS, markersize=2.2,
                linewidth=0.9)
        ax.plot(*paras, "+", color="black", markersize=8)
        ax.set(xlabel="pinta-alan kerroin", ylabel="huoneluvun kerroin",
               title=otsikko)
        ax.title.set_fontsize(9)
    tallenna(fig, polku)


def sgd(polku: Path) -> None:
    """Häviö päivitysten funktiona eri eräkoilla (sama data ja
    askelsääntö kuin esimerkissä, häviö kirjattu useammin)."""
    m = esimerkki("04-sgd")
    rng = np.random.default_rng(21)
    a, y = m.aineisto(2000, rng)
    paras = m.havio(a, y, np.linalg.lstsq(a, y, rcond=None)[0])
    fig = uusi(4.8, 2.7)
    ax = fig.add_subplot()
    for eran_koko, askel0, vari in ((2000, 0.5, HARMAA), (32, 0.1, KOROSTUS),
                                    (1, 0.02, TOINEN)):
        arpa = np.random.default_rng(1)
        w = np.zeros(a.shape[1])
        kasitelty, paivitys = [], 0
        haviot = []
        for _ in range(5):
            jarjestys = arpa.permutation(len(y))
            for alku in range(0, len(y), eran_koko):
                era = jarjestys[alku:alku + eran_koko]
                g = a[era].T @ (a[era] @ w - y[era]) / len(era)
                paivitys += 1
                w = w - askel0 / (1 + 0.01 * paivitys) * g
                if eran_koko > 1 or paivitys % 8 == 0:
                    kasitelty.append(paivitys * eran_koko / len(y))
                    haviot.append(m.havio(a, y, w) - paras)
        ax.semilogy(kasitelty, haviot, color=vari, linewidth=0.9,
                    marker="o" if eran_koko == 2000 else None, markersize=3,
                    label=f"erän koko {eran_koko}")
    ax.set(xlabel="läpikäyntejä (epookkeja)",
           ylabel="häviö − pienin häviö", ylim=(1e-5, 30))
    selite(ax, loc="upper right")
    tallenna(fig, polku)


def ridge(polku: Path) -> None:
    """Harjanneregression sovitus kolmella lambdalla ja virhe lambdan
    funktiona."""
    m = esimerkki("05-ridge")
    rng = np.random.default_rng(4)
    x, y = m.aineisto(25, rng)
    x_val, y_val = m.aineisto(500, rng)
    a, a_val = m.piirteet(x), m.piirteet(x_val)
    fig = uusi(6.2, 2.7)
    vasen, oikea = fig.subplots(1, 2)
    t = np.linspace(-1, 1, 401)
    vasen.plot(x, y, "o", color=HARMAA, markersize=3, label="opetusaineisto")
    for lam, vari in ((1e-8, VAALEA), (1e-2, KOROSTUS), (100.0, TOINEN)):
        b, w = m.harjanne(a, y, lam)
        nimi = "λ ≈ 0" if lam < 1e-6 else f"λ = {lam:g}"
        vasen.plot(t, b + m.piirteet(t) @ w, color=vari, linewidth=1.2,
                   label=nimi)
    vasen.set(xlabel="x", ylabel="y", ylim=(-1.8, 1.8))
    selite(vasen, loc="lower right")
    lambdat = np.logspace(-8, 3, 45)
    opetus, val = [], []
    for lam in lambdat:
        b, w = m.harjanne(a, y, float(lam))
        opetus.append(np.sqrt(np.mean((b + a @ w - y) ** 2)))
        val.append(np.sqrt(np.mean((b + a_val @ w - y_val) ** 2)))
    oikea.loglog(lambdat, opetus, color=HARMAA, linewidth=1,
                 label="opetusvirhe")
    oikea.loglog(lambdat, val, color=KOROSTUS, linewidth=1.2,
                 label="validointivirhe")
    oikea.set(xlabel="regularisointikerroin λ", ylabel="RMSE")
    selite(oikea, loc="upper center")
    tallenna(fig, polku)


def lasso(polku: Path) -> None:
    """Kertoimien polut lambdan funktiona: ridge kutistaa, lasso nollaa."""
    m = esimerkki("05-lasso")
    rng = np.random.default_rng(8)
    x, y = m.aineisto(rng)
    n, d = x.shape
    fig = uusi(6.2, 2.6)
    vasen, oikea = fig.subplots(1, 2, sharey=True)
    oikeat = (0, 5, 12)
    l_ridge = np.logspace(-2, 4, 40)
    polut = np.array([np.linalg.solve(x.T @ x / n + lam * np.eye(d),
                                      x.T @ y / n) for lam in l_ridge])
    l_lasso = np.logspace(-2, 0.6, 40)
    polut_l = np.array([m.lasso(x, y, float(lam), 100) for lam in l_lasso])
    for ax, lam, p, nimi in ((vasen, l_ridge, polut, "harjanne (L2)"),
                             (oikea, l_lasso, polut_l, "lasso (L1)")):
        for j in range(d):
            tosi = j in oikeat
            ax.semilogx(lam, p[:, j], color=KOROSTUS if tosi else VAALEA,
                        linewidth=1.3 if tosi else 0.6,
                        zorder=3 if tosi else 2)
        ax.set(xlabel="regularisointikerroin λ", title=nimi)
        ax.title.set_fontsize(9)
    vasen.set_ylabel("kerroin")
    tallenna(fig, polku)


def harha_varianssi(polku: Path) -> None:
    """Harhan neliö, varianssi ja kokonaisvirhe polynomin asteen mukaan."""
    m = esimerkki("05-harha-varianssi")
    rng = np.random.default_rng(13)
    lista = list(range(1, 15))
    tulokset = np.array([m.hajotelma(aste, 500, rng) for aste in lista])
    fig = uusi(4.6, 2.7)
    ax = fig.add_subplot()
    ax.plot(lista, tulokset[:, 0], "o-", color=HARMAA, markersize=2.5,
            linewidth=1, label="harha²")
    ax.plot(lista, tulokset[:, 1], "o-", color=TOINEN, markersize=2.5,
            linewidth=1, label="varianssi")
    ax.plot(lista, tulokset[:, 2], "o-", color=KOROSTUS, markersize=2.5,
            linewidth=1.3, label="virhe uudella datalla")
    ax.axhline(m.KOHINA ** 2, color="black", linewidth=0.6, linestyle=":")
    ax.text(14, m.KOHINA ** 2 - 0.008, "kohina", fontsize=7.5, va="top",
            ha="right")
    ax.set(xlabel="polynomin aste", ylabel="keskineliövirhe",
           ylim=(0, 0.65))
    selite(ax, loc="upper center")
    tallenna(fig, polku)


def logistinen(polku: Path) -> None:
    """Pumppuaineisto, sigmoidi ja päätösrajat."""
    m = esimerkki("06-logistinen")
    rng = np.random.default_rng(6)
    x, y = m.pumput(400, rng)
    ka, haj = x.mean(axis=0), x.std(axis=0)
    a = np.column_stack([np.ones(len(x)), (x - ka) / haj])
    w = m.opeta(a, y)
    k = w[1:] / haj
    vakio = w[0] - float(ka @ k)
    fig = uusi(6.2, 2.7)
    vasen, oikea = fig.subplots(1, 2, width_ratios=(1, 1.25))
    z = np.linspace(-6, 6, 241)
    vasen.plot(z, m.sigmoidi(z), color=KOROSTUS, linewidth=1.4)
    vasen.axhline(0.5, color=VAALEA, linewidth=0.6)
    vasen.axvline(0.0, color=VAALEA, linewidth=0.6)
    vasen.set(xlabel="z = w · x + b", ylabel="σ(z) = P(vika)")
    ehja = y == 0
    oikea.plot(x[ehja, 0], x[ehja, 1], "o", color=VAALEA, markersize=2.2,
               label="ei vikaa")
    oikea.plot(x[~ehja, 0], x[~ehja, 1], "o", color=KOROSTUS, markersize=2.6,
               label="vika")
    t = np.array([38.0, 84.0])
    for p, tyyli in ((0.1, ":"), (0.5, "-"), (0.9, "--")):
        logit = np.log(p / (1 - p))
        oikea.plot(t, (logit - vakio - k[0] * t) / k[1], color="black",
                   linewidth=0.9, linestyle=tyyli, label=f"P = {p}")
    oikea.set(xlabel="lämpötila (°C)", ylabel="tärinä (mm/s)",
              ylim=(-0.5, 9.5), xlim=(38, 84))
    selite(oikea, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncols=3,
           columnspacing=1.0, handlelength=1.4)
    tallenna(fig, polku)


def roc(polku: Path) -> None:
    """Pisteiden jakaumat luokittain ja ROC-käyrä."""
    m = esimerkki("07-roc")
    rng = np.random.default_rng(17)
    pisteet, petos = m.tapahtumat(20_000, rng)
    fpr, tpr = m.roc(pisteet, petos)
    fig = uusi(6.2, 2.7)
    vasen, oikea = fig.subplots(1, 2)
    lokerot = np.linspace(0, 1, 41)
    vasen.hist(pisteet[petos == 0], bins=lokerot, density=True,
               color=VAALEA, label="tavallinen")
    vasen.hist(pisteet[petos == 1], bins=lokerot, density=True,
               color=KOROSTUS, alpha=0.75, label="väärinkäytös")
    for kynnys in (0.3, 0.5, 0.7):
        vasen.axvline(kynnys, color="black", linewidth=0.6, linestyle=":")
    vasen.set(xlabel="mallin pisteet", ylabel="tiheys (luokan sisällä)")
    selite(vasen, loc="upper right")
    oikea.plot(fpr, tpr, color=KOROSTUS, linewidth=1.4, label="malli")
    oikea.plot([0, 1], [0, 1], color=HARMAA, linewidth=0.7, linestyle="--",
               label="arvaus")
    for kynnys, siirto in ((0.3, (0.03, -0.09)), (0.5, (0.03, -0.07)),
                           (0.7, (0.04, -0.03))):
        hal = pisteet >= kynnys
        fx = float(np.mean(hal[petos == 0]))
        ty = float(np.mean(hal[petos == 1]))
        oikea.plot(fx, ty, "o", color="black", markersize=3)
        oikea.annotate(f"kynnys {kynnys}", (fx, ty),
                       (fx + siirto[0], ty + siirto[1]), fontsize=7.5)
    oikea.set(xlabel="väärien positiivisten osuus", ylabel="saanti",
              xlim=(-0.02, 1), ylim=(0, 1.03))
    selite(oikea, loc="lower right")
    tallenna(fig, polku)


def kalibrointi(polku: Path) -> None:
    """Luotettavuuskäyrät: kalibroitu, tasapainotettu ja korjattu malli."""
    m = esimerkki("07-kalibrointi")
    rng = np.random.default_rng(23)
    x, y = m.asiakkaat(20_000, rng)
    x_testi, y_testi = m.asiakkaat(20_000, rng)
    malli = LogisticRegression().fit(x, y)
    pos = np.flatnonzero(y == 1)
    neg = rng.choice(np.flatnonzero(y == 0), len(pos), replace=False)
    valitut = np.concatenate([pos, neg])
    tasattu = LogisticRegression().fit(x[valitut], y[valitut])
    p_tasattu = np.asarray(tasattu.predict_proba(x_testi)[:, 1])
    sarjat = (
        ("koko aineistolla opetettu", malli.predict_proba(x_testi)[:, 1],
         HARMAA, "o"),
        ("tasapainotetulla otoksella", p_tasattu, TOINEN, "s"),
        ("sama osuuskorjauksen jälkeen",
         m.korjaa_osuus(p_tasattu, 0.5, float(y.mean())), KOROSTUS, "^"))
    fig = uusi(4.2, 3.2)
    ax = fig.add_subplot()
    ax.plot([0, 1], [0, 1], color="black", linewidth=0.6, linestyle="--")
    rajat = np.linspace(0, 1, 11)
    for nimi, p, vari, merkki in sarjat:
        xs, ys = [], []
        for ala, yla in zip(rajat[:-1], rajat[1:], strict=True):
            lokero = (p >= ala) & (p < yla)
            if lokero.sum() >= 50:
                xs.append(float(p[lokero].mean()))
                ys.append(float(y_testi[lokero].mean()))
        ax.plot(xs, ys, marker=merkki, color=vari, markersize=3.5,
                linewidth=1, label=nimi)
    ax.set(xlabel="ennustettu todennäköisyys", ylabel="toteutunut osuus",
           xlim=(0, 1), ylim=(0, 1), aspect="equal")
    selite(ax, loc="upper left")
    tallenna(fig, polku)


def ristiinvalidointi(polku: Path) -> None:
    """Ristiinvalidointivirhe ja testivirhe lambdan funktiona."""
    m = esimerkki("08-ristiinvalidointi")
    rng = np.random.default_rng(31)
    x, y = m.aineisto(100, rng)
    x_testi, y_testi = m.aineisto(5000, rng)
    lambdat = np.logspace(-2, 3, 26)
    keski, hajonta, testi = [], [], []
    for lam in lambdat:
        ka, haj = m.ristiinvalidoi(x, y, float(lam), 5)
        keski.append(ka)
        hajonta.append(haj / np.sqrt(5))
        w = m.harjanne(x, y, float(lam))
        testi.append(float(np.mean((x_testi @ w - y_testi) ** 2)))
    fig = uusi(4.6, 2.7)
    ax = fig.add_subplot()
    k, s = np.array(keski), np.array(hajonta)
    ax.fill_between(lambdat, k - s, k + s, color=VAALEA, alpha=0.6,
                    linewidth=0, label="± keskivirhe")
    ax.semilogx(lambdat, k, color=KOROSTUS, linewidth=1.3,
                label="ristiinvalidointi (5 osaa)")
    ax.semilogx(lambdat, testi, color="black", linewidth=0.9,
                linestyle="--", label="testi (5000 havaintoa)")
    ax.set(xlabel="regularisointikerroin λ", ylabel="keskineliövirhe",
           ylim=(1.0, 2.6))
    selite(ax, loc="upper center")
    tallenna(fig, polku)


def knn(polku: Path) -> None:
    """Lähimpien naapurien päätösalueet kolmella k:n arvolla."""
    m = esimerkki("09-knn")
    rng = np.random.default_rng(61)
    x, y = m.kuut(300, rng)
    fig = uusi(6.2, 2.3)
    akselit = fig.subplots(1, 3, sharey=True)
    u = np.linspace(-1.8, 2.8, 185)
    v = np.linspace(-1.3, 1.8, 125)
    uu, vv = np.meshgrid(u, v)
    ruudukko = np.column_stack([uu.ravel(), vv.ravel()])
    for ax, k in zip(akselit, (1, 15, 151), strict=True):
        z = m.knn(x, y, ruudukko, k).reshape(uu.shape)
        ax.contourf(uu, vv, z, levels=[-0.5, 0.5, 1.5],
                    colors=["#EEF1F2", "#EBD9EB"])
        ax.contour(uu, vv, z, levels=[0.5], colors="black", linewidths=0.6)
        ax.plot(x[y == 0, 0], x[y == 0, 1], "o", color=HARMAA,
                markersize=1.8)
        ax.plot(x[y == 1, 0], x[y == 1, 1], "o", color=KOROSTUS,
                markersize=1.8)
        ax.set(title=f"k = {k}", xticks=[], yticks=[])
        ax.title.set_fontsize(9)
    tallenna(fig, polku)


def tehostus(polku: Path) -> None:
    """Gradienttitehostuksen sovitus kierrosten kasvaessa ja virheet."""
    m = esimerkki("09-tehostus")
    rng = np.random.default_rng(81)
    x, y = m.aineisto(200, rng)
    x_testi, y_testi = m.aineisto(5000, rng)
    alku, puut = m.tehosta(x, y, 2000, 0.1)
    fig = uusi(6.2, 2.7)
    vasen, oikea = fig.subplots(1, 2)
    t = np.linspace(-3, 3, 601)[:, None]
    vasen.plot(x[:, 0], y, "o", color=VAALEA, markersize=2)
    for maara, vari in ((1, HARMAA), (10, TOINEN), (300, KOROSTUS)):
        vasen.plot(t[:, 0], m.ennusta(alku, puut[:maara], t, 0.1),
                   color=vari, linewidth=1.2, label=f"{maara} kantoa")
    vasen.set(xlabel="x", ylabel="y", ylim=(-2.2, 2.4))
    selite(vasen, loc="upper center", ncols=3, columnspacing=1.0,
           handlelength=1.2)
    maarat = np.unique(np.round(np.logspace(0, np.log10(2000), 40)))
    opetus = [m.rmse(m.ennusta(alku, puut[:int(k)], x, 0.1), y)
              for k in maarat]
    testi = [m.rmse(m.ennusta(alku, puut[:int(k)], x_testi, 0.1), y_testi)
             for k in maarat]
    oikea.semilogx(maarat, opetus, color=HARMAA, linewidth=1,
                   label="opetusvirhe")
    oikea.semilogx(maarat, testi, color=KOROSTUS, linewidth=1.3,
                   label="testivirhe")
    oikea.axhline(0.4, color="black", linewidth=0.6, linestyle=":")
    oikea.text(1, 0.405, "kohina", fontsize=7.5, va="bottom")
    oikea.set(xlabel="kantojen määrä", ylabel="RMSE")
    selite(oikea, loc="upper right")
    tallenna(fig, polku)


def svm(polku: Path) -> None:
    """Lineaarinen marginaali tukivektoreineen ja RBF-ytimen päätösraja."""
    m = esimerkki("10-duaali")
    rng = np.random.default_rng(101)
    x, y = m.parvet(rng)
    c = 1.0
    a = m.ratkaise_duaali(x @ x.T, y, c)
    w = (a * y) @ x
    b = m.vakiotermi(x @ x.T, y, a, c)
    fig = uusi(6.2, 2.9)
    vasen, oikea = fig.subplots(1, 2)
    t = np.array([-4.2, 4.2])
    for taso, tyyli in ((-1.0, ":"), (0.0, "-"), (1.0, ":")):
        vasen.plot(t, (taso - b - w[0] * t) / w[1], color="black",
                   linewidth=0.9, linestyle=tyyli)
    tuki = a > 1e-6
    vasen.plot(x[tuki, 0], x[tuki, 1], "o", markersize=7, markerfacecolor="none",
               markeredgecolor="black", markeredgewidth=0.6,
               label="tukivektori")
    for luokka, vari in ((-1.0, HARMAA), (1.0, KOROSTUS)):
        vasen.plot(x[y == luokka, 0], x[y == luokka, 1], "o", color=vari,
                   markersize=3)
    vasen.set(xlim=(-4.2, 4.2), ylim=(-3.9, 3.9), xticks=[], yticks=[],
              title="lineaarinen ydin", aspect="equal")
    vasen.title.set_fontsize(9)
    selite(vasen, loc="lower right")

    x2, y2 = m.renkaat(80, rng)
    k = m.rbf(x2, x2)
    a2 = m.ratkaise_duaali(k, y2, c)
    b2 = m.vakiotermi(k, y2, a2, c)
    u = np.linspace(-3.6, 3.6, 181)
    uu, vv = np.meshgrid(u, u)
    ruudukko = np.column_stack([uu.ravel(), vv.ravel()])
    paatos = ((a2 * y2) @ m.rbf(x2, ruudukko) + b2).reshape(uu.shape)
    oikea.contourf(uu, vv, paatos, levels=[-1e9, 0, 1e9],
                   colors=["#EEF1F2", "#EBD9EB"])
    oikea.contour(uu, vv, paatos, levels=[-1, 0, 1], colors="black",
                  linewidths=[0.6, 0.9, 0.6], linestyles=[":", "-", ":"])
    tuki2 = a2 > 1e-6
    oikea.plot(x2[tuki2, 0], x2[tuki2, 1], "o", markersize=7,
               markerfacecolor="none", markeredgecolor="black",
               markeredgewidth=0.6)
    for luokka, vari in ((-1.0, HARMAA), (1.0, KOROSTUS)):
        oikea.plot(x2[y2 == luokka, 0], x2[y2 == luokka, 1], "o",
                   color=vari, markersize=3)
    oikea.set(xticks=[], yticks=[], title="RBF-ydin", aspect="equal")
    oikea.title.set_fontsize(9)
    tallenna(fig, polku)


def kmeans(polku: Path) -> None:
    """k-meansin ryhmät ja keskukset sekä inertia k:n funktiona."""
    m = esimerkki("11-kmeans")
    rng = np.random.default_rng(11)
    x = m.ryhmat(rng)
    alku = x[rng.choice(len(x), 4, replace=False)]
    keskukset, ryhma, _ = m.kmeans(x, alku)
    fig = uusi(6.2, 2.7)
    vasen, oikea = fig.subplots(1, 2)
    for j, vari in enumerate((KOROSTUS, HARMAA, TOINEN, VAALEA)):
        vasen.plot(x[ryhma == j, 0], x[ryhma == j, 1], "o", color=vari,
                   markersize=2.5)
    vasen.plot(alku[:, 0], alku[:, 1], "x", color="black", markersize=5,
               markeredgewidth=0.8, label="alkukeskus")
    vasen.plot(keskukset[:, 0], keskukset[:, 1], "*", color="black",
               markersize=9, label="lopullinen keskus")
    vasen.set(xlabel="käyntitiheys (vakioitu)",
              ylabel="keskiostos (vakioitu)")
    selite(vasen, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncols=2,
           columnspacing=1.2)
    arvot = []
    for k in range(1, 9):
        arvot.append(min(
            m.kmeans(x, x[rng.choice(len(x), k, replace=False)])[2][-1]
            for _ in range(20)))
    oikea.plot(range(1, 9), arvot, "o-", color=KOROSTUS, markersize=3,
               linewidth=1.2)
    oikea.set(xlabel="ryhmien määrä k", ylabel="inertia", ylim=(0, 2400))
    tallenna(fig, polku)


def pca(polku: Path) -> None:
    """Numerokuvat kahden ensimmäisen pääkomponentin tasossa ja
    selitetyn varianssin kertymä."""
    m = esimerkki("11-pca")
    x, y = m.numerot()
    rng = np.random.default_rng(5)
    opetus = rng.permutation(len(x))[:1200]
    keskiarvo, komponentit, osuus = m.pca(x[opetus])
    z = (x[opetus] - keskiarvo) @ komponentit[:2].T
    fig = uusi(6.2, 3.0)
    vasen, oikea = fig.subplots(1, 2, width_ratios=(1.25, 1))
    varit = ["#8C2F8C", "#5B6B70", "#C98A1B", "#2B6C99", "#3F8F5F",
             "#B8443C", "#111111", "#7A6FB5", "#A8791E", "#4FA3A8"]
    for i in range(0, len(z), 3):
        vasen.text(z[i, 0], z[i, 1], str(int(y[opetus][i])),
                   color=varit[int(y[opetus][i])], fontsize=5.5,
                   ha="center", va="center")
    vasen.set(xlim=(z[:, 0].min() - 2, z[:, 0].max() + 2),
              ylim=(z[:, 1].min() - 2, z[:, 1].max() + 2),
              xlabel="1. pääkomponentti", ylabel="2. pääkomponentti")
    oikea.plot(range(1, 65), 100 * np.cumsum(osuus), color=KOROSTUS,
               linewidth=1.4)
    oikea.axhline(90, color="black", linewidth=0.6, linestyle=":")
    oikea.set(xlabel="komponenttien määrä",
              ylabel="selitetty varianssi (%)", ylim=(0, 102), xlim=(0, 64))
    tallenna(fig, polku)


def numerot(polku: Path) -> None:
    """Alkuperäisiä numerokuvia ja sama kuva 10 komponentista palautettuna."""
    m = esimerkki("11-pca")
    x, _ = m.numerot()
    rng = np.random.default_rng(5)
    jarjestys = rng.permutation(len(x))
    opetus, testi = jarjestys[:1200], jarjestys[1200:]
    keskiarvo, komponentit, _ = m.pca(x[opetus])
    fig = uusi(5.4, 2.2)
    akselit = fig.subplots(3, 8)
    kuvat = x[testi[:8]]
    rivit = [kuvat]
    for maara in (10, 2):
        w = komponentit[:maara]
        rivit.append((kuvat - keskiarvo) @ w.T @ w + keskiarvo)
    nimet = ("alkuperäinen", "10 komponenttia", "2 komponenttia")
    for r in range(3):
        for s in range(8):
            ax = akselit[r][s]
            ax.imshow(rivit[r][s].reshape(8, 8), cmap="gray_r", vmin=0,
                      vmax=16, interpolation="nearest")
            ax.set(xticks=[], yticks=[])
            for reuna in ax.spines.values():
                reuna.set_visible(False)
        akselit[r][0].set_ylabel(nimet[r], rotation=0, ha="right",
                                 va="center", fontsize=7.5)
    tallenna(fig, polku)


KUVAT = {
    "ensimmainen": ensimmainen,
    "asteet": asteet,
    "kantafunktiot": kantafunktiot,
    "gradientti": gradientti,
    "sgd": sgd,
    "ridge": ridge,
    "lasso": lasso,
    "harha-varianssi": harha_varianssi,
    "logistinen": logistinen,
    "roc": roc,
    "kalibrointi": kalibrointi,
    "ristiinvalidointi": ristiinvalidointi,
    "knn": knn,
    "tehostus": tehostus,
    "svm": svm,
    "kmeans": kmeans,
    "pca": pca,
    "numerot": numerot,
}


def main() -> None:
    kohde = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("kuvat")
    valitut = sys.argv[2:] or list(KUVAT)
    for nimi in valitut:
        KUVAT[nimi](kohde / f"{nimi}.png")


if __name__ == "__main__":
    main()
