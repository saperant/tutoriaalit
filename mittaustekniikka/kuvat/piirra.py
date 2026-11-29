"""Piirtää paketin kuvat: kytkentäkaaviot (schemdraw) ja kuvaajat
esimerkkien omista funktioista ja ngspicen tuloksista.
Käyttö: python3 kuvat/piirra.py kuvat

Kuvat ovat versionhallinnassa; skripti ajetaan uudelleen, kun esimerkit
muuttuvat. Hyphen-nimiset esimerkit ladataan runpy-moduulilla, jolloin
kuva piirretään täsmälleen samalla koodilla, jonka testi ajaa.
"""

from __future__ import annotations

import contextlib
import io
import math
import runpy
import sys
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import schemdraw  # noqa: E402
import schemdraw.elements as elm  # noqa: E402

KOROSTUS = "#1F7F77"
TOINEN = "#B07A2A"
KOLMAS = "#7A4F9A"
HARMAA = "#5B6B70"
VAALEA = "#B8C2C6"
ESIMERKIT = Path(__file__).resolve().parent.parent / "esimerkit"
sys.path.insert(0, str(ESIMERKIT))
import anturit  # noqa: E402
import epavarmuus  # noqa: E402
import paineanturi  # noqa: E402
import uunimittaus  # noqa: E402
from spice import simuloi  # noqa: E402

# Solmun nimi netlistissä: sama nimi kaaviossa ja .cir-tiedostossa.
SOLMU = {"color": HARMAA, "fontsize": 10}
plt.rcParams.update({"font.size": 9, "axes.grid": True, "grid.alpha": 0.3,
                     "figure.dpi": 100, "savefig.dpi": 200,
                     "savefig.bbox": "tight"})
schemdraw.use("matplotlib")


def lataa(nimi: str) -> dict[str, Any]:
    """Ajaa esimerkin ja palauttaa sen nimiavaruuden; tuloste ohitetaan."""
    with contextlib.redirect_stdout(io.StringIO()):
        return runpy.run_path(str(ESIMERKIT / nimi))


def tallenna(fig: Any, polku: Path) -> None:
    fig.savefig(polku)
    plt.close(fig)


def kasitteet(kohde: Path) -> None:
    ns = lataa("02-kasitteet.py")
    rng = np.random.default_rng(7)          # sama siemen kuin esimerkissä
    fig, ax = plt.subplots(figsize=(5.8, 2.4))
    for rivi, (nimi, harha, kohina, askel) in enumerate(ns["MITTARIT"]):
        raaka = ns["TOSI"] + harha + rng.normal(0.0, kohina, 50)
        lukemat = np.round(raaka / askel) * askel
        korkeus = rivi + np.linspace(-0.28, 0.28, 50)
        ax.plot(lukemat, korkeus, "o", ms=3, color=KOROSTUS, alpha=0.6)
        ax.text(24.02, rivi, nimi, va="center", fontsize=8)
    ax.axvline(ns["TOSI"], color=HARMAA, ls="--", lw=1)
    ax.set_xlim(24.0, 25.9)
    ax.set_ylim(3.6, -0.6)
    ax.set_yticks([])
    ax.set_xlabel("lukema (°C)")
    tallenna(fig, kohde / "kasitteet.png")


def _uunin_tulot() -> list[epavarmuus.Suure]:
    u = uunimittaus.lukemat(20)
    return uunimittaus.suureet(float(u.mean()),
                               float(u.std(ddof=1)) / math.sqrt(len(u)))


def budjetti(kohde: Path) -> None:
    tulot = _uunin_tulot()
    _, u_c, osuudet = epavarmuus.yhdista(uunimittaus.malli, tulot)
    nimet = [s.nimi.split(" [")[0] for s in tulot] + ["yhdistetty u_c"]
    arvot = [abs(o) for o in osuudet] + [u_c]
    fig, ax = plt.subplots(figsize=(5.6, 2.3))
    varit = [KOROSTUS] * len(osuudet) + [HARMAA]
    ax.barh(nimet, arvot, color=varit)
    for i, o in enumerate(osuudet):
        ax.text(abs(o) + 0.005, i, f"{100 * o * o / u_c**2:.1f} %",
                va="center", fontsize=8)
    ax.invert_yaxis()
    ax.set_xlabel("osuus epävarmuuteen (°C)")
    ax.set_xlim(0, 0.34)
    ax.grid(axis="y", visible=False)
    tallenna(fig, kohde / "budjetti.png")


def montecarlo(kohde: Path) -> None:
    tulot = _uunin_tulot()
    t, u_c, _ = epavarmuus.yhdista(uunimittaus.malli, tulot)
    y = epavarmuus.monte_carlo(uunimittaus.malli, tulot, 400_000, siemen=3)
    ala, yla = np.percentile(y, [2.5, 97.5])
    x = np.linspace(t - 1.0, t + 1.0, 400)
    fig, ax = plt.subplots(figsize=(5.6, 2.5))
    ax.hist(y, bins=120, density=True, color=VAALEA, label="Monte Carlo")
    ax.plot(x, np.exp(-0.5 * ((x - t) / u_c) ** 2)
            / (u_c * math.sqrt(2 * math.pi)), color=KOROSTUS,
            label="normaalijakauma, sama u_c")
    for raja in (t - 2 * u_c, t + 2 * u_c):
        ax.axvline(raja, color=KOROSTUS, ls="--", lw=1)
    for raja in (ala, yla):
        ax.axvline(raja, color=TOINEN, ls=":", lw=1.4)
    ax.set_xlim(t - 0.9, t + 0.9)
    ax.set_xlabel("lämpötila (°C)")
    ax.set_ylabel("tiheys")
    ax.legend(loc="upper right", fontsize=7)
    tallenna(fig, kohde / "montecarlo.png")


def epalineaarinen(kohde: Path) -> None:
    ns = lataa("04-epalineaarinen.py")
    fig, akselit = plt.subplots(1, 3, figsize=(6.4, 2.0), sharey=True)
    for ax, tosi in zip(akselit, (3.0, 1.0, 0.0), strict=True):
        tulot = [epavarmuus.Suure("x", tosi, ns["SIGMA"]),
                 epavarmuus.Suure("y", 0.0, ns["SIGMA"])]
        y = epavarmuus.monte_carlo(ns["amplitudi"], tulot, 400_000,
                                   siemen=5)
        ax.hist(y, bins=100, range=(0, 6.5), density=True, color=VAALEA)
        ax.axvline(tosi, color=HARMAA, ls="--", lw=1)
        ax.axvline(float(y.mean()), color=KOROSTUS, lw=1.2)
        ax.set_title(f"todellinen {tosi:g} mV", fontsize=9)
        ax.set_xlabel("laskettu amplitudi (mV)")
    akselit[0].set_ylabel("tiheys")
    tallenna(fig, kohde / "epalineaarinen.png")


def anturikayrat(kohde: Path) -> None:
    ns = lataa("05-ntc.py")
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 2.4))
    t = np.linspace(-50.0, 400.0, 451)
    lineaarinen = (anturit.pt100_vastus(t) / 100.0 - 1.0) / anturit.PT_A
    a1.plot(t, lineaarinen - t, color=KOROSTUS)
    a1.set_xlabel("lämpötila (°C)")
    a1.set_ylabel("lineaarisen likiarvon virhe (°C)")
    a1.set_title("Pt100", fontsize=9)
    t = np.linspace(0.0, 50.0, 101)
    for sarja, vari in ((1e3, TOINEN), (10e3, KOROSTUS), (100e3, KOLMAS)):
        a2.plot(t, ns["jakaja"](t, sarja), color=vari,
                label=f"{sarja / 1e3:g} kΩ")
    a2.set_xlabel("lämpötila (°C)")
    a2.set_ylabel("lähtö / syöttö")
    a2.set_title("NTC 10 kΩ ja sarjavastus", fontsize=9)
    a2.legend(fontsize=7, loc="center right")
    fig.tight_layout()
    tallenna(fig, kohde / "anturit.png")


def silta_kytkenta(kohde: Path) -> None:
    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.0, fontsize=10)
        v = elm.SourceV().up().length(4).label("Vex\n5 V")
        elm.Line().right(3.4)
        elm.Dot().label("ex", loc="top", **SOLMU)
        d.push()
        elm.Resistor().down().label("R1\n350 Ω")
        a = elm.Dot()
        elm.ResistorVar().down().label("Rg\n350 Ω + ΔR")
        elm.Dot()
        d.pop()
        elm.Line().right(3.6)
        elm.Resistor().down().label("R2\n350 Ω", loc="bottom")
        b = elm.Dot()
        elm.Resistor().down().label("R3\n350 Ω", loc="bottom")
        elm.Line().left().tox(v.start)
        elm.Ground().at(v.start)
        elm.Line().at(a.center).right(0.9)
        pa = elm.Dot(open=True).label("a", loc="top", **SOLMU)
        elm.Line().at(b.center).left(0.9)
        pb = elm.Dot(open=True).label("b", loc="top", **SOLMU)
        elm.Gap().at(pa.center).to(pb.center).label(("+", "ulos", "−"),
                                                    loc="bottom")
        d.save(str(kohde / "silta-kytkenta.png"), dpi=200)


def silta(kohde: Path) -> None:
    ns = lataa("06-silta.py")
    x = np.linspace(0.0, 0.10, 101)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 2.4))
    for nimi, funktio, vari in (("neljännessilta", "neljannes", KOROSTUS),
                                ("puolisilta", "puoli", TOINEN),
                                ("kokosilta", "koko", KOLMAS)):
        a1.plot(100 * x, [1e3 * ns[funktio](v) for v in x], color=vari,
                label=nimi)
    simuloitu = ns["tulos"].sarjat["ulos"]
    a1.plot([100 * lisa / ns["R"] for lisa in ns["LISAT"]],
            [1e3 * u for u in simuloitu], "o", ms=4, color=HARMAA,
            label="ngspice")
    a1.set_xlabel("resistanssin muutos ΔR/R (%)")
    a1.set_ylabel("lähtö (mV)")
    a1.legend(fontsize=7)
    tarkka = np.array([ns["neljannes"](v) for v in x[1:]])
    a2.plot(100 * x[1:], 100 * (ns["VEX"] * x[1:] / 4 / tarkka - 1),
            color=KOROSTUS)
    a2.set_xlabel("resistanssin muutos ΔR/R (%)")
    a2.set_ylabel("likiarvon U·x/4 virhe (%)")
    fig.tight_layout()
    tallenna(fig, kohde / "silta.png")


def johtimet_kytkenta(kohde: Path) -> None:
    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=11)
        # Kaksijohdin.
        i2 = elm.SourceI().up().length(3).label("1 mA")
        elm.Line().right(1.6)
        s2 = elm.Dot().label("s2", loc="top", **SOLMU)
        elm.Resistor().right().label("Ra 0,5 Ω")
        elm.Dot().label("p2", loc="top", **SOLMU)
        elm.Resistor().down().length(3).label("Pt100", loc="bottom")
        elm.Dot().label("n2", loc="bottom", **SOLMU)
        elm.Resistor().left().label("Rb 0,5 Ω", loc="bottom")
        alas = elm.Dot()
        elm.Line().left().tox(i2.start)
        elm.MeterV().endpoints(s2.center, alas.center)
        elm.Ground().at(i2.start)
        elm.Label().at((2.8, 4.0)).label("kaksi johdinta", fontsize=12)
        # Nelijohdin.
        x0 = 8.2
        i4 = elm.SourceI().at((x0, 0)).up().length(3).label("1 mA")
        elm.Line().right(0.8)
        elm.Dot().label("s4", loc="top", **SOLMU)
        elm.Resistor().right().label("Ra 0,5 Ω")
        elm.Line().right(1.2)
        p4 = elm.Dot().label("p4", loc="top", **SOLMU)
        elm.Line().right(1.2)
        elm.Resistor().down().length(3).label("Pt100", loc="bottom")
        elm.Line().left(1.2)
        n4 = elm.Dot().label("n4", loc="bottom", **SOLMU)
        elm.Line().left(1.2)
        elm.Resistor().left().label("Rb 0,5 Ω", loc="bottom")
        elm.Line().left().tox(i4.start)
        elm.Ground().at(i4.start)
        elm.Line().at(p4.center).down(0.7)
        elm.Resistor().left().label("Rc", loc="bottom")
        ma = elm.Dot().label("ma", loc="left", **SOLMU)
        elm.Line().at(n4.center).up(0.7)
        elm.Resistor().left().label("Rd")
        mb = elm.Dot().label("mb", loc="left", **SOLMU)
        elm.MeterV().endpoints(ma.center, mb.center)
        elm.Label().at((x0 + 3.2, 4.0)).label("neljä johdinta",
                                              fontsize=12)
        d.save(str(kohde / "johtimet-kytkenta.png"), dpi=200)


def ylinaytteistys(kohde: Path) -> None:
    ns = lataa("07-ylinaytteistys.py")
    maarat = [1, 4, 16, 64, 256, 1024, 4096]
    fig, ax = plt.subplots(figsize=(5.2, 2.7))
    for (kohina, harha), vari, tyyli in zip(
            ((0.0, 0.0), (0.5, 0.0), (2.0, 0.0), (2.0, 1.5)),
            (HARMAA, KOROSTUS, TOINEN, KOLMAS), ("-", "-", "-", "--"),
            strict=True):
        nimi = f"kohina {kohina:g} LSB"
        if harha:
            nimi += f", harha {harha:g} LSB"
        ax.loglog(maarat, [ns["keskiarvon_virhe"](kohina, harha, n)
                           for n in maarat], tyyli, marker="o", ms=3,
                  color=vari, label=nimi)
    ax.set_xlabel("keskiarvoistettujen näytteiden määrä N")
    ax.set_ylabel("tehollinen virhe (LSB)")
    ax.legend(fontsize=7)
    tallenna(fig, kohde / "ylinaytteistys.png")


def kalibrointi(kohde: Path) -> None:
    ns = lataa("08-sovite.py")
    vertailu, jannite = ns["vertailu"], ns["jannite"]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 2.5))
    u = np.linspace(jannite.min(), jannite.max(), 200)
    a1.plot(jannite, vertailu, "o", ms=3, color=HARMAA, label="mitattu")
    a1.plot(u, paineanturi.nimellinen_paine(u), ":", color=HARMAA,
            label="datalehti")
    for aste, vari, nimi in ((1, TOINEN, "suora"),
                             (2, KOROSTUS, "2. asteen polynomi")):
        kertoimet, _, _ = ns["sovita"](aste)
        a1.plot(u, np.polyval(kertoimet, u), color=vari, lw=1, label=nimi)
        a2.plot(vertailu, 1e3 * (vertailu - np.polyval(kertoimet, jannite)),
                "o", ms=3, color=vari, label=nimi)
    a1.set_xlabel("anturin lähtö (V)")
    a1.set_ylabel("vertailupaine (bar)")
    a1.legend(fontsize=7)
    a2.axhline(0, color=HARMAA, lw=0.8)
    a2.set_xlabel("vertailupaine (bar)")
    a2.set_ylabel("jäännös (mbar)")
    a2.legend(fontsize=7)
    fig.tight_layout()
    tallenna(fig, kohde / "kalibrointi.png")


def linearisointi(kohde: Path) -> None:
    ns = lataa("08-steinhart.py")
    taulukko = lataa("08-taulukko.py")
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 2.5))
    a1.plot(ns["lampotilat"], ns["virhe_b"], color=TOINEN,
            label="beeta-malli, 2 pistettä")
    a1.plot(ns["lampotilat"], ns["virhe_s"], color=KOROSTUS,
            label="Steinhart–Hart, 3 pistettä")
    a1.set_xlabel("lämpötila (°C)")
    a1.set_ylabel("virhe (°C)")
    a1.legend(fontsize=7)
    tarkat = np.linspace(0.0, 100.0, 1001)
    koodit = np.array([taulukko["koodi_lampotilasta"](float(t))
                       for t in tarkat])
    pisteet = [5, 9, 17, 33, 65, 129]
    virheet = []
    for n in pisteet:
        tk, tl = taulukko["tee_taulukko"](n)
        virheet.append(np.abs(np.interp(koodit, tk, tl) - tarkat).max())
    a2.loglog(pisteet, virheet, "o-", ms=4, color=KOROSTUS)
    a2.set_xticks(pisteet, [str(n) for n in pisteet])
    a2.minorticks_off()
    a2.set_xlabel("taulukon pisteiden määrä")
    a2.set_ylabel("suurin virhe (°C)")
    fig.tight_layout()
    tallenna(fig, kohde / "linearisointi.png")


def maasilmukka_kytkenta(kohde: Path) -> None:
    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        vs = elm.SourceV().up().length(2.6).label("Vsa\n10 mV")
        elm.Dot().label("sa", loc="top", **SOLMU)
        elm.Resistor().right().length(4.2).label("Rwa 0,5 Ω (signaali)")
        elm.Dot().label("ina", loc="top", **SOLMU)
        elm.Resistor().down().length(2.6).label("Rina\n1 MΩ",
                                                loc="bottom")
        nolla = elm.Dot()
        elm.Resistor().left().length(4.2).label("Rra 0,5 Ω (paluu)",
                                                loc="bottom")
        ga = elm.Dot().label("ga", loc="left", **SOLMU)
        elm.Line().at(ga.center).to(vs.start)
        elm.Line().at(ga.center).down(1.9)
        elm.Resistor().right().length(2.1).label("Rga 1 Ω", loc="bottom")
        elm.SourceSin().right().length(2.1).label("Vg", loc="bottom")
        elm.Line().up().toy(nolla.center)
        elm.Ground().at((4.2, -1.9))
        elm.Label().at((-1.3, -1.2)).label("anturin\nmaa", fontsize=9,
                                           color=HARMAA)
        elm.Label().at((5.5, -1.2)).label("mittalaitteen\nmaa", fontsize=9,
                                          color=HARMAA)
        d.save(str(kohde / "maasilmukka-kytkenta.png"), dpi=200)


def hurina(kohde: Path) -> None:
    ns = lataa("09-integrointi.py")
    t = np.linspace(0.002, 0.21, 2000)
    fig, ax = plt.subplots(figsize=(5.6, 2.6))
    for f, vari in ((50.0, KOROSTUS), (60.0, TOINEN)):
        vaimennus = [-20 * math.log10(max(ns["kaava"](f, float(v)), 1e-4))
                     for v in t]
        ax.plot(1e3 * t, vaimennus, color=vari, label=f"{f:g} Hz")
    ax.set_ylim(0, 80)
    ax.set_xlabel("integrointiaika (ms)")
    ax.set_ylabel("vaimennus (dB)")
    ax.legend(fontsize=7, loc="lower right")
    tallenna(fig, kohde / "hurina.png")


def lukittu(kohde: Path) -> None:
    ns = lataa("09-lukittu.py")
    kestot = [0.1, 0.3, 1.0, 3.0, 10.0, 30.0]
    rng = np.random.default_rng(5)
    fig, ax = plt.subplots(figsize=(5.6, 2.6))
    for _ in range(10):
        arviot = [1e3 * ns["lukitse"](ns["mittaa"](kesto, rng))[0]
                  for kesto in kestot]
        ax.semilogx(kestot, arviot, "o", ms=3, color=KOROSTUS, alpha=0.5)
    t = np.geomspace(0.1, 30.0, 50)
    hajonta = 1e3 * 20e-3 * np.sqrt(2.0 / (t * ns["FS"]))
    ax.axhline(1.0, color=HARMAA, lw=1)
    ax.plot(t, 1.0 + 2 * hajonta, "--", color=HARMAA, lw=0.8)
    ax.plot(t, np.maximum(1.0 - 2 * hajonta, 0.0), "--", color=HARMAA,
            lw=0.8)
    ax.set_xlabel("integrointiaika (s)")
    ax.set_ylabel("amplitudiarvio (mV)")
    tallenna(fig, kohde / "lukittu.png")


def dynaaminen(kohde: Path) -> None:
    ns = lataa("10-aikavakio.py")
    dt, tau = ns["DT"], ns["TAU"]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 2.4))
    t = np.arange(0.0, 35.0, dt)
    askel = np.full_like(t, 100.0)
    askel[0] = 20.0
    a1.plot(t, np.where(t > 0, 100.0, 20.0), color=HARMAA, lw=1,
            label="todellinen")
    a1.plot(t, ns["anturi"](askel), color=KOROSTUS, label="anturi")
    for k in (1, 2.3, 4.6):
        a1.axvline(k * tau, color=HARMAA, ls=":", lw=0.7)
    a1.set_xlabel("aika (s)")
    a1.set_ylabel("lämpötila (°C)")
    a1.legend(fontsize=7, loc="lower right")
    t = np.arange(0.0, 40.0, dt)
    ramppi = 20.0 + 0.5 * t
    a2.plot(t, ramppi, color=HARMAA, lw=1, label="todellinen")
    a2.plot(t, ns["anturi"](ramppi), color=KOROSTUS, label="anturi")
    a2.set_xlabel("aika (s)")
    a2.set_ylabel("lämpötila (°C)")
    a2.legend(fontsize=7, loc="lower right")
    fig.tight_layout()
    tallenna(fig, kohde / "dynaaminen.png")


def laskostuminen(kohde: Path) -> None:
    ns = lataa("10-naytetaajuus.py")
    x = ns["naytteet"](50.05, 0.0, 0.0)
    t = np.arange(x.size) / ns["FS"]
    suodatettu = ns["naytteet"](50.05, 0.020, 0.1)
    fig, ax = plt.subplots(figsize=(5.6, 2.4))
    ax.plot(t, 1e3 * (x - 1.0), ".", ms=3, color=KOROSTUS,
            label="näytteet ilman suodatusta")
    ax.plot(t, 1e3 * (suodatettu - 1.0), ".", ms=3, color=TOINEN,
            label="RC-suodin ja 20 ms:n integrointi")
    ax.set_xlabel("aika (s)")
    ax.set_ylabel("poikkeama (mV)")
    ax.set_ylim(-24, 36)
    ax.legend(fontsize=7, loc="upper right")
    tallenna(fig, kohde / "laskostuminen.png")


def mittapaa_kytkenta(kohde: Path) -> None:
    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        vs = elm.SourceSquare().up().length(2.8).label("Vs")
        elm.Line().right(1.0)
        s = elm.Dot().label("s", loc="bottom", **SOLMU)
        elm.Resistor().right().length(3.0).label("R1 9 MΩ", loc="bottom")
        o = elm.Dot().label("o", loc="bottom", **SOLMU)
        elm.Line().at(s.center).up(1.1)
        elm.CapacitorVar().right().length(3.0).label("C1 12 pF")
        elm.Line().down(1.1)
        elm.Line().at(o.center).right(1.3)
        ylos = elm.Dot()
        elm.Resistor().down().length(2.8).label("R2\n1 MΩ", loc="bottom")
        elm.Dot()
        elm.Line().at(ylos.center).right(1.7)
        elm.Capacitor().down().length(2.8).label("C2\n110 pF",
                                                 loc="bottom")
        elm.Line().left().tox(vs.start)
        elm.Ground().at(vs.start)
        elm.Label().at((2.5, 5.3)).label("mittapää", fontsize=10,
                                         color=HARMAA)
        elm.Label().at((6.4, 5.3)).label("kaapeli ja oskilloskooppi",
                                         fontsize=10, color=HARMAA)
        d.save(str(kohde / "mittapaa-kytkenta.png"), dpi=200)


def mittapaa(kohde: Path) -> None:
    data = simuloi("11-mittapaa.cir").data
    fig, ax = plt.subplots(figsize=(5.6, 2.4))
    for nimi, vari, selite in (("aalto8p", TOINEN, "8 pF: alikompensoitu"),
                               ("aalto12.22p", KOROSTUS, "12,2 pF: oikein"),
                               ("aalto16p", KOLMAS,
                                "16 pF: ylikompensoitu")):
        sarja = data[nimi]
        ax.plot(1e6 * sarja[:, 0], 1e3 * sarja[:, 1], color=vari,
                label=selite)
    ax.set_xlabel("aika (µs)")
    ax.set_ylabel("oskilloskoopin tulo (mV)")
    ax.legend(fontsize=7, loc="lower right")
    tallenna(fig, kohde / "mittapaa.png")


def datankeruu(kohde: Path) -> None:
    ns = lataa("12-poikkeavat.py")
    t, x, poikkeava = ns["t"], ns["x"], ns["poikkeava"]
    sovite = ns["sovite"]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 2.5))
    a1.plot(t[~poikkeava], x[~poikkeava], ".", ms=3, color=KOROSTUS)
    a1.plot(t, sovite.intercept + sovite.slope * t, color=HARMAA, lw=1)
    a1.set_ylim(149.7, 150.6)
    # Piikit ovat asteikon ulkopuolella: rasti reunaan ja arvo viereen.
    for hetki, arvo in zip(t[poikkeava], x[poikkeava], strict=True):
        reuna = 150.55 if arvo > 150.6 else 149.75
        a1.plot([hetki], [reuna], "x", ms=6, mew=1.5, color=TOINEN)
        a1.annotate(f"{arvo:.1f} °C", (hetki + 15, reuna), va="center",
                    fontsize=7, color=TOINEN)
    a1.set_xlabel("aika (s)")
    a1.set_ylabel("lämpötila (°C)")
    hyvat_t, hyvat_x = ns["hyvat_t"], ns["hyvat_x"]
    ryhmat = np.array_split(np.arange(hyvat_t.size), 10)
    keskiajat = [hyvat_t[r].mean() for r in ryhmat]
    keskiarvot = [hyvat_x[r].mean() for r in ryhmat]
    palkit = [2 * hyvat_x[r].std(ddof=1) / math.sqrt(r.size)
              for r in ryhmat]
    a2.errorbar(keskiajat, keskiarvot, yerr=palkit, fmt="o", ms=3,
                color=KOROSTUS, capsize=2, lw=1)
    a2.set_xlabel("aika (s)")
    a2.set_ylabel("ryhmän keskiarvo (°C)")
    fig.tight_layout()
    tallenna(fig, kohde / "datankeruu.png")


def main() -> None:
    kohde = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("kuvat")
    kohde.mkdir(parents=True, exist_ok=True)
    for piirra in (kasitteet, budjetti, montecarlo, epalineaarinen,
                   anturikayrat, silta_kytkenta, silta, johtimet_kytkenta,
                   ylinaytteistys, kalibrointi, linearisointi,
                   maasilmukka_kytkenta, hurina, lukittu, dynaaminen,
                   laskostuminen, mittapaa_kytkenta, mittapaa, datankeruu):
        piirra(kohde)
        print("piirretty:", piirra.__name__)


if __name__ == "__main__":
    main()
