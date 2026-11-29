"""Piirtää tutoriaalin kuvat. Käyttö: python3 kuvat/piirra.py KOHDE

Kuvat commitoidaan, joten tätä ei ajeta testeissä. Käyrät tulevat
samoista esimerkkitiedostoista, joiden tulosteet testit tarkistavat:
esimerkit ladataan moduuleina ja niiden tulokset piirretään.
"""

import contextlib
import importlib.util
import io
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

import numpy as np
from matplotlib import rcParams
from matplotlib.axes import Axes
from matplotlib.figure import Figure

ESIMERKIT = Path(__file__).resolve().parent.parent / "esimerkit"
for _kirjasto in ("03-saatopiiri", "06-pid", "10-heiluri"):
    sys.path.insert(0, str(ESIMERKIT / _kirjasto))

KOROSTUS = "#3E7F3C"
HARMAA = "#5B6B70"
VAALEA = "#B8C4C8"
RUSKEA = "#B5651D"
rcParams["font.family"] = ["Inter", "DejaVu Sans"]
rcParams["font.size"] = 9
rcParams["axes.spines.top"] = False
rcParams["axes.spines.right"] = False
rcParams["legend.frameon"] = False
rcParams["legend.fontsize"] = 8
rcParams["lines.linewidth"] = 1.2
METATIEDOT = {"Software": None}
# Käyrien tyylit järjestyksessä: väri ja viivatyyppi.
TYYLIT = [(KOROSTUS, "-"), ("black", "-"), (HARMAA, "--"), (RUSKEA, "-."),
          (VAALEA, "-")]


def lataa(nimi: str) -> ModuleType:
    """Lataa esimerkin moduulina; sen tulosteet ohitetaan."""
    polku = ESIMERKIT / nimi
    spec = importlib.util.spec_from_file_location(
        "kuva_" + nimi.replace("/", "_").replace("-", "_")[:-3], polku)
    assert spec is not None and spec.loader is not None
    moduuli = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(moduuli)
    return moduuli


def kuva(leveys: float, korkeus: float, rivit: int = 1,
         sarakkeet: int = 1, **asetukset: Any) -> tuple[Figure, list[Axes]]:
    fig = Figure(figsize=(leveys, korkeus), dpi=200, layout="constrained")
    akselit = fig.subplots(rivit, sarakkeet, squeeze=False, **asetukset)
    return fig, list(akselit.ravel())


def tallenna(fig: Figure, polku: Path) -> None:
    fig.savefig(polku, metadata=METATIEDOT)


def uuni_kolme(polku: Path) -> None:
    m = lataa("01-uuni.py")
    fig, (ax,) = kuva(5.2, 2.7)
    for (nimi, ajo), (vari, tyyli) in zip(m.OVI_AUKI.items(), TYYLIT,
                                          strict=False):
        ax.plot(ajo.t / 60, ajo.lahto, color=vari, linestyle=tyyli,
                label=nimi)
    ax.axhline(m.TAVOITE, color=VAALEA, linewidth=0.8, zorder=0)
    ax.axvline(20, color=VAALEA, linewidth=0.8, linestyle=":", zorder=0)
    ax.text(20.4, 20, "ovi avataan", color=HARMAA, fontsize=8)
    ax.set(xlabel="aika (min)", ylabel="lämpötilan nousu (°C)",
           xlim=(0, 40), ylim=(0, 175))
    ax.legend(loc="lower right")
    tallenna(fig, polku)


def nelikko(polku: Path) -> None:
    m = lataa("02-lohkot.py")
    w = np.geomspace(1e-3, 1.0, 400)
    fig, (ax,) = kuva(4.6, 2.6)
    funktiot = m.neljikko(m.uuni, m.saatimet["PI"])
    for (nimi, f), (vari, tyyli) in zip(list(funktiot.items())[:2], TYYLIT,
                                        strict=False):
        arvo = np.abs(np.polyval(f.osoittaja, 1j * w)
                      / np.polyval(f.nimittaja, 1j * w))
        ax.loglog(w, arvo, color=vari, linestyle=tyyli,
                  label="|T|: asetusarvo → lähtö" if nimi.startswith("T")
                  else "|S|: häiriö lähdössä → lähtö")
    ax.axhline(1.0, color=VAALEA, linewidth=0.8, zorder=0)
    ax.set(xlabel="kulmataajuus (rad/s)", ylabel="vahvistus",
           ylim=(1e-2, 3))
    ax.legend(loc="lower center")
    tallenna(fig, polku)


def perusprosessit(polku: Path) -> None:
    m = lataa("03-saatopiiri/main.py")
    sp = sys.modules["saatopiiri"]
    fig, akselit = kuva(6.2, 2.1, 1, 3)
    tapaukset = [
        ("1. kertaluku ja viive", sp.Malli((2.0,), (10.0, 1.0), viive=3.0),
         60.0, 0.1),
        ("2. kertaluku", sp.Malli((4.0,), (1.0, 1.2, 4.0)), 15.0, 0.01),
        ("integroiva", sp.Malli((0.5,), (2.0, 1.0, 0.0)), 20.0, 0.1)]
    for ax, (nimi, malli, kesto, dt) in zip(akselit, tapaukset, strict=True):
        y = m.askelvaste(malli, kesto, dt)
        ax.plot(dt * np.arange(1, len(y) + 1), y, color=KOROSTUS)
        ax.set_title(nimi, fontsize=9)
        ax.set(xlabel="aika (s)", xlim=(0, kesto))
    akselit[0].set_ylabel("lähtö")
    akselit[0].axhline(2.0, color=VAALEA, linewidth=0.8, zorder=0)
    akselit[1].axhline(1.0, color=VAALEA, linewidth=0.8, zorder=0)
    tallenna(fig, polku)


def tunnistus(polku: Path) -> None:
    m = lataa("03-tunnistus.py")
    fig, (ax,) = kuva(5.0, 2.7)
    ax.plot(m.T, m.MITATTU, color=VAALEA, linewidth=0.8, label="mittaus")
    ax.plot(m.T, m.malli(m.T, *m.SOVITUS), color=KOROSTUS,
            label="sovitettu malli")
    ax.plot(m.T, m.PUHDAS, color="black", linestyle="--", linewidth=0.9,
            label="todellinen vaste")
    ax.set(xlabel="aika (s)", ylabel="lämpötilan nousu (°C)", xlim=(0, 800))
    ax.legend(loc="lower right")
    ins = ax.inset_axes((0.33, 0.12, 0.3, 0.42))
    alku = m.T <= 80
    ins.plot(m.T[alku], m.MITATTU[alku], color=VAALEA, linewidth=0.8)
    ins.plot(m.T[alku], m.malli(m.T, *m.SOVITUS)[alku], color=KOROSTUS)
    ins.plot(m.T[alku], m.PUHDAS[alku], color="black", linestyle="--",
             linewidth=0.9)
    ins.set(xlim=(0, 80), ylim=(-1.5, 18))
    ins.tick_params(labelsize=7)
    tallenna(fig, polku)


def pid_osat(polku: Path) -> None:
    m = lataa("04-pid-osat.py")
    fig, akselit = kuva(6.2, 3.1, 1, 2, sharey=True)
    nimet = list(m.AJOT)
    for ax, joukko in zip(akselit, (nimet[:3], nimet[3:]), strict=True):
        for nimi, (vari, tyyli) in zip(joukko, TYYLIT, strict=False):
            ajo = m.AJOT[nimi]
            ax.plot(ajo.t, ajo.lahto, color=vari, linestyle=tyyli,
                    label=" ".join(nimi.split()))
        ax.axhline(10.0, color=VAALEA, linewidth=0.8, zorder=0)
        ax.set(xlabel="aika (s)", xlim=(0, 2000), ylim=(0, 20))
        ax.legend(loc="lower left", bbox_to_anchor=(0.0, 1.0))
    akselit[0].set_ylabel("lämpötilan muutos (°C)")
    tallenna(fig, polku)


def viritys(polku: Path) -> None:
    m = lataa("05-viritys.py")
    fig, akselit = kuva(6.2, 2.6, 1, 2, sharey=True)
    nimet = ("askelkoe PID", "rajakoe PID", "lambda = 1 L")
    for ax, malli, otsikko in zip(
            akselit, (m.UUNI, m.HIDAS),
            ("viive 5 s (kuten mallissa)", "todellinen viive 15 s"),
            strict=True):
        for nimi, (vari, tyyli) in zip(nimet, TYYLIT, strict=False):
            ajo = m.koe(m.VIRITYKSET[nimi], malli)
            y = ajo.lahto.copy()
            karkaa = np.nonzero(np.abs(y - 10.0) > 14.0)[0]
            if len(karkaa):          # epästabiili: piirretään alku
                y[karkaa[0]:] = np.nan
            ax.plot(ajo.t, y, color=vari, linestyle=tyyli, label=nimi)
        ax.axhline(10.0, color=VAALEA, linewidth=0.8, zorder=0)
        ax.set_title(otsikko, fontsize=9)
        ax.set(xlabel="aika (s)", xlim=(0, 1600), ylim=(-2, 24))
    akselit[0].set_ylabel("lämpötilan muutos (°C)")
    akselit[0].legend(loc="upper right")
    tallenna(fig, polku)


def suodatus(polku: Path) -> None:
    m = lataa("06-suodatus.py")
    fig, akselit = kuva(6.2, 2.4, 1, 2, sharey=True)
    for ax, nimi in zip(akselit, ("ei suodatusta", "N = 5"), strict=True):
        ajo = m.AJOT[nimi]
        ax.plot(ajo.t, ajo.ohjaus, color=KOROSTUS, linewidth=0.5)
        ax.set_title(nimi, fontsize=9)
        ax.set(xlabel="aika (s)", xlim=(400, 1200), ylim=(-150, 160))
    akselit[0].set_ylabel("tehon muutos (%)")
    tallenna(fig, polku)


def windup(polku: Path) -> None:
    m = lataa("06-windup.py")
    fig, akselit = kuva(6.2, 2.6, 1, 2)
    for (nimi, ajo), (vari, tyyli) in zip(m.AJOT.items(), TYYLIT,
                                          strict=False):
        akselit[0].plot(ajo.t, ajo.lahto, color=vari, linestyle=tyyli,
                        label=nimi)
        akselit[1].plot(ajo.t, ajo.ohjaus, color=vari, linestyle=tyyli)
    akselit[0].axhline(m.TAVOITE, color=VAALEA, linewidth=0.8, zorder=0)
    akselit[0].set(xlabel="aika (s)", ylabel="lämpötilan nousu (°C)",
                   xlim=(0, 1000), ylim=(0, 195))
    akselit[1].set(xlabel="aika (s)", ylabel="lämmitysteho (%)",
                   xlim=(0, 1000), ylim=(0, 220))
    akselit[0].legend(loc="lower right")
    tallenna(fig, polku)


def siirto(polku: Path) -> None:
    m = lataa("06-pid/main.py")
    fig, akselit = kuva(6.2, 2.3, 1, 2)
    for (nimi, (lampo, teho)), (vari, tyyli) in zip(
            m.AJOT.items(), [TYYLIT[2], TYYLIT[0]], strict=True):
        t = m.DT * np.arange(len(lampo))
        akselit[0].plot(t, lampo, color=vari, linestyle=tyyli, label=nimi)
        akselit[1].plot(t, teho, color=vari, linestyle=tyyli)
    for ax in akselit:
        ax.axvline(m.VAIHTO, color=VAALEA, linewidth=0.8, linestyle=":",
                   zorder=0)
        ax.set(xlabel="aika (s)", xlim=(600, 1500))
    akselit[0].set(ylabel="lämpötilan nousu (°C)", ylim=(50, 90))
    akselit[1].set(ylabel="lämmitysteho (%)", ylim=(-5, 80))
    akselit[0].legend(loc="lower right")
    tallenna(fig, polku)


def juuriura(polku: Path) -> None:
    m = lataa("07-navat.py")
    fig, (ax,) = kuva(4.4, 3.0)
    ura = np.array([m.navat(kp) for kp in np.geomspace(0.01, 150, 600)])
    ax.plot(ura.real, ura.imag, ".", color=VAALEA, markersize=1.5)
    for kp, merkki in ((1.0, "o"), (10.0, "s"), (100.0, "^")):
        z = m.navat(kp)
        ax.plot(z.real, z.imag, merkki, color=KOROSTUS, markersize=4,
                label=f"Kp = {kp:g}")
    alku = m.navat(0.0)
    ax.plot(alku.real, alku.imag, "x", color="black", markersize=6,
            label="avoimen silmukan navat")
    ax.axvline(0, color=HARMAA, linewidth=0.8)
    ax.axhline(0, color=VAALEA, linewidth=0.8, zorder=0)
    ax.set(xlabel="reaaliosa (1/s)", ylabel="imaginaariosa (rad/s)",
           xlim=(-60, 20), ylim=(-300, 300))
    ax.legend(loc="upper left")
    tallenna(fig, polku)


def bode(polku: Path) -> None:
    m = lataa("07-varat.py")
    sp = sys.modules["saatopiiri"]
    w = np.geomspace(1e-3, 1.0, 2000)
    fig, akselit = kuva(5.0, 4.0, 2, 1, sharex=True)
    for kerroin, (vari, tyyli) in zip((1.0, 4.0), TYYLIT, strict=False):
        vaste = m.silmukka(kerroin)(w)
        akselit[0].loglog(w, np.abs(vaste), color=vari, linestyle=tyyli,
                          label=f"vahvistus {kerroin:g} x")
        akselit[1].semilogx(w, np.degrees(np.unwrap(np.angle(vaste))),
                            color=vari, linestyle=tyyli)
    v = sp.varat(m.silmukka(1.0), 1e-4, 10.0)
    akselit[0].axhline(1.0, color=VAALEA, linewidth=0.8, zorder=0)
    akselit[1].axhline(-180.0, color=VAALEA, linewidth=0.8, zorder=0)
    akselit[0].plot([v.w_180, v.w_180], [1.0 / v.vahvistusvara, 1.0],
                    color=RUSKEA, linewidth=2)
    akselit[0].text(v.w_180 * 1.1, 0.3, "vahvistusvara", color=RUSKEA,
                    fontsize=8)
    akselit[1].plot([v.w_c, v.w_c], [-180.0, -180.0 + v.vaihevara],
                    color=RUSKEA, linewidth=2)
    akselit[1].text(v.w_c * 1.12, -160, "vaihevara", color=RUSKEA,
                    fontsize=8)
    for ax in akselit:
        ax.axvline(v.w_c, color=VAALEA, linewidth=0.6, linestyle=":")
        ax.axvline(v.w_180, color=VAALEA, linewidth=0.6, linestyle=":")
    akselit[0].set(ylabel="|L(jω)|", ylim=(1e-2, 1e3))
    akselit[1].set(xlabel="kulmataajuus ω (rad/s)", ylabel="vaihe (°)",
                   ylim=(-300, -80), yticks=[-270, -180, -90])
    akselit[0].legend(loc="upper right")
    tallenna(fig, polku)


def nyquist(polku: Path) -> None:
    m = lataa("07-nyquist.py")
    w = np.geomspace(1e-4, 1e3, 20000)
    fig, akselit = kuva(6.2, 3.0, 1, 2)
    tapaukset = [("uuni ja P-säädin", m.uuni,
                  ((5.0, "Kp = 5"), (20.0, "Kp = 20")), (-12, 42), (-27, 27)),
                 ("epästabiili prosessi", m.epastabiili,
                  ((0.5, "K = 0,5"), (5.0, "K = 5")), (-5.5, 0.7),
                  (-3.1, 3.1))]
    for ax, (nimi, f, arvot, xlim, ylim) in zip(akselit, tapaukset,
                                                strict=True):
        for (k, selite), (vari, tyyli) in zip(arvot, TYYLIT, strict=False):
            kayra = f(k)(w)
            ax.plot(kayra.real, kayra.imag, color=vari, linestyle=tyyli,
                    label=selite)
            ax.plot(kayra.real, -kayra.imag, color=vari, linestyle=":",
                    linewidth=0.8)
        ax.plot([-1], [0], "+", color=RUSKEA, markersize=9,
                markeredgewidth=1.5)
        ax.axhline(0, color=VAALEA, linewidth=0.6, zorder=0)
        ax.axvline(0, color=VAALEA, linewidth=0.6, zorder=0)
        ax.set_title(nimi, fontsize=9)
        ax.set(xlabel="Re L(jω)", xlim=xlim, ylim=ylim)
        ax.legend(loc="upper right")
    akselit[0].set_ylabel("Im L(jω)")
    tallenna(fig, polku)


def lead_bode(polku: Path) -> None:
    m = lataa("08-lead.py")
    w = np.geomspace(1.0, 3000.0, 1500)
    fig, akselit = kuva(5.0, 3.8, 2, 1, sharex=True)
    for (nimi, c), (vari, tyyli) in zip(m.SAATIMET.items(),
                                        [TYYLIT[2], TYYLIT[0]], strict=True):
        vaste = m.vaste(c, w)
        akselit[0].loglog(w, np.abs(vaste), color=vari, linestyle=tyyli,
                          label="P-säädin" if nimi == "P" else "johto")
        akselit[1].semilogx(w, np.degrees(np.unwrap(np.angle(vaste))),
                            color=vari, linestyle=tyyli)
    akselit[0].axhline(1.0, color=VAALEA, linewidth=0.8, zorder=0)
    akselit[1].axhline(-180.0, color=VAALEA, linewidth=0.8, zorder=0)
    for ax in akselit:
        ax.axvline(60.0, color=VAALEA, linewidth=0.6, linestyle=":")
    akselit[0].set(ylabel="|L(jω)|", ylim=(1e-3, 1e2))
    akselit[1].set(xlabel="kulmataajuus ω (rad/s)", ylabel="vaihe (°)",
                   ylim=(-270, -80), yticks=[-270, -180, -90])
    akselit[0].legend(loc="upper right")
    tallenna(fig, polku)


def lead_askel(polku: Path) -> None:
    m = lataa("08-lead.py")
    fig, (ax,) = kuva(5.0, 2.5)
    tyylit = [TYYLIT[2], TYYLIT[0]]
    for (nimi, ajo), (vari, tyyli) in zip(m.AJOT.items(), tyylit,
                                          strict=True):
        ax.plot(ajo.t, ajo.lahto, color=vari, linestyle=tyyli,
                label="P-säädin" if nimi == "P" else "johto")
    ax.axhline(1.0, color=VAALEA, linewidth=0.8, zorder=0)
    ax.set(xlabel="aika (s)", ylabel="asema (rad)", xlim=(0, 1.0),
           ylim=(0, 1.7))
    ax.text(0.52, 0.55, "kuormitushäiriö", color=HARMAA, fontsize=8)
    ax.legend(loc="upper right")
    tallenna(fig, polku)


def lag(polku: Path) -> None:
    m = lataa("08-lag.py")
    fig, (ax,) = kuva(5.0, 2.4)
    for (nimi, ajo), (vari, tyyli) in zip(m.AJOT.items(), TYYLIT,
                                          strict=False):
        ax.plot(ajo.t, 1e3 * (ajo.asetus - ajo.lahto), color=vari,
                linestyle=tyyli, label=nimi)
    ax.set(xlabel="aika (s)", ylabel="seurantavirhe (mrad)", xlim=(0, 4),
           ylim=(0, 520))
    ax.legend(loc="center right")
    tallenna(fig, polku)


def myotakytkenta(polku: Path) -> None:
    m = lataa("09-myotakytkenta.py")
    fig, akselit = kuva(6.2, 2.6, 1, 2)
    for (nimi, ajo), (vari, tyyli) in zip(m.AJOT.items(), TYYLIT,
                                          strict=False):
        akselit[0].plot(ajo.t, ajo.lahto, color=vari, linestyle=tyyli,
                        label=nimi)
        akselit[1].plot(ajo.t, ajo.ohjaus, color=vari, linestyle=tyyli)
    akselit[0].set(xlabel="aika (s)", ylabel="lämpötilan poikkeama (°C)",
                   xlim=(200, 1200), ylim=(-13.5, 7))
    akselit[1].set(xlabel="aika (s)", ylabel="tehon muutos (%)",
                   xlim=(200, 1200))
    akselit[0].legend(loc="lower right", fontsize=7)
    tallenna(fig, polku)


def kaskadi(polku: Path) -> None:
    m = lataa("09-kaskadi.py")
    fig, (ax,) = kuva(5.0, 2.5)
    tyylit = [TYYLIT[2], TYYLIT[0]]
    for (nimi, ajo), (vari, tyyli) in zip(m.AJOT.items(), tyylit,
                                          strict=True):
        ax.plot(ajo.t, ajo.lahto, color=vari, linestyle=tyyli, label=nimi)
    ax.axhline(10.0, color=VAALEA, linewidth=0.8, zorder=0)
    ax.text(820, 3.2, "verkkojännite laskee", color=HARMAA, fontsize=8)
    ax.set(xlabel="aika (s)", ylabel="lämpötilan muutos (°C)",
           xlim=(0, 1600), ylim=(0, 12))
    ax.legend(loc="lower right")
    tallenna(fig, polku)


def _heiluri(akselit: list[Axes], ajot: dict[Any, Any], selitteet: list[str],
             kesto: float) -> None:
    for (t, tilat, voimat), selite, (vari, tyyli) in zip(
            ajot.values(), selitteet, TYYLIT, strict=False):
        akselit[0].plot(t, np.degrees(tilat[:, 2]), color=vari,
                        linestyle=tyyli, label=selite)
        akselit[1].plot(t, tilat[:, 0], color=vari, linestyle=tyyli)
        akselit[2].plot(t, voimat, color=vari, linestyle=tyyli)
    for ax, nimi in zip(akselit, ("kulma (°)", "vaunun asema (m)",
                                  "voima (N)"), strict=True):
        ax.axhline(0, color=VAALEA, linewidth=0.8, zorder=0)
        ax.set(xlabel="aika (s)", xlim=(0, kesto))
        ax.set_title(nimi, fontsize=9)
    akselit[0].legend(loc="upper right")


def napasijoittelu(polku: Path) -> None:
    m = lataa("10-heiluri/main.py")
    fig, akselit = kuva(6.2, 2.3, 1, 3)
    _heiluri(akselit, m.AJOT, ["hitaat navat", "nopeat navat"], 3.0)
    tallenna(fig, polku)


def lqr(polku: Path) -> None:
    m = lataa("10-lqr.py")
    fig, akselit = kuva(6.2, 2.3, 1, 3)
    _heiluri(akselit, m.AJOT, [f"r = {r:g}".replace(".", ",")
                               for r in m.AJOT], 5.0)
    tallenna(fig, polku)


def integraali(polku: Path) -> None:
    m = lataa("10-integraali.py")
    fig, (ax,) = kuva(5.0, 2.4)
    for (nimi, (t, tilat, _)), (vari, tyyli) in zip(
            m.AJOT.items(), [TYYLIT[2], TYYLIT[0]], strict=True):
        ax.plot(t, tilat[:, 0], color=vari, linestyle=tyyli, label=nimi)
    ax.axhline(0.5, color=VAALEA, linewidth=0.8, zorder=0)
    ax.set(xlabel="aika (s)", ylabel="vaunun asema (m)", xlim=(0, 10))
    ax.legend(loc="lower right")
    tallenna(fig, polku)


def havaitsija(polku: Path) -> None:
    m = lataa("11-havaitsija.py")
    fig, akselit = kuva(6.2, 2.5, 1, 2)
    t, tilat, arviot, _ = m.AJOT["hidas havaitsija"]
    akselit[0].plot(t, tilat[:, 3], color="black", label="todellinen")
    akselit[0].plot(t, arviot[:, 3], color=KOROSTUS, linestyle="--",
                    label="hidas havaitsija")
    t, tilat, arviot, _ = m.AJOT["nopea havaitsija"]
    akselit[0].plot(t, arviot[:, 3], color=RUSKEA, linestyle="-.",
                    label="nopea havaitsija")
    akselit[0].set(xlabel="aika (s)", ylabel="kulmanopeus (rad/s)",
                   xlim=(0, 1.0))
    akselit[0].set_title("estimaatti lähtee nollasta", fontsize=9)
    akselit[0].legend(loc="lower right")
    for navat, nimi, vari in ((m.NOPEAT, "nopea havaitsija", RUSKEA),
                              (m.HITAAT, "hidas havaitsija", KOROSTUS)):
        t, _, _, voimat = m.koe(navat, m.KOHINA)
        akselit[1].plot(t, voimat, color=vari, linewidth=0.6, label=nimi)
    akselit[1].set(xlabel="aika (s)", ylabel="voima (N)", xlim=(3, 6),
                   ylim=(-0.45, 0.45))
    akselit[1].set_title("mittauskohinan vaikutus ohjaukseen", fontsize=9)
    akselit[1].legend(loc="upper right", ncols=2, fontsize=7)
    tallenna(fig, polku)


def naytevali(polku: Path) -> None:
    m = lataa("12-naytevali.py")
    fig, akselit = kuva(6.2, 2.6, 1, 2)
    for h, (vari, tyyli) in zip((0.0005, 0.005, 0.01), TYYLIT,
                                strict=False):
        ajo = m.AJOT[h, False]
        selite = f"h = {1e3 * h:g} ms".replace(".", ",")
        akselit[0].plot(ajo.t, ajo.lahto, color=vari, linestyle=tyyli,
                        label=selite)
        akselit[1].plot(1e3 * ajo.t, ajo.ohjaus, color=vari,
                        linestyle=tyyli)
    akselit[0].axhline(1.0, color=VAALEA, linewidth=0.8, zorder=0)
    akselit[0].set(xlabel="aika (s)", ylabel="asema (rad)", xlim=(0, 0.3),
                   ylim=(0, 1.5))
    akselit[1].set(xlabel="aika (ms)", ylabel="ohjaus (V)", xlim=(0, 60),
                   ylim=(-6, 16))
    akselit[0].legend(loc="lower right")
    tallenna(fig, polku)


def termostaatti(polku: Path) -> None:
    m = lataa("13-termostaatti.py")
    fig, akselit = kuva(6.2, 2.5, 1, 2)
    ajo = m.AJOT[2.0]
    akselit[0].plot(ajo.t, ajo.lahto, color=KOROSTUS)
    akselit[0].axhline(150.0, color=VAALEA, linewidth=0.8, zorder=0)
    akselit[0].set(xlabel="aika (s)", ylabel="lämpötilan nousu (°C)",
                   xlim=(0, 900), ylim=(0, 175))
    akselit[1].plot(ajo.t, ajo.lahto, color=KOROSTUS, label="lämpötila")
    akselit[1].axhspan(148.0, 152.0, color=VAALEA, alpha=0.5, linewidth=0)
    akselit[1].set(xlabel="aika (s)", xlim=(600, 900), ylim=(138, 162))
    toinen = akselit[1].twinx()
    toinen.step(ajo.t, ajo.ohjaus, color=HARMAA, linewidth=0.8,
                where="post")
    toinen.set(ylim=(-20, 520), yticks=[0, 100], ylabel="teho (%)")
    toinen.spines["right"].set_visible(True)
    tallenna(fig, polku)


def aikataulutus(polku: Path) -> None:
    m = lataa("13-aikataulutus.py")
    fig, akselit = kuva(6.2, 2.5, 1, 2, sharey=True)
    for ax, tapa, nimi in zip(akselit, (False, True),
                              ("kiinteä viritys", "aikataulutettu viritys"),
                              strict=True):
        for h0, (vari, tyyli) in zip(m.TASOT, TYYLIT, strict=False):
            y = m.AJOT[h0, tapa]
            ax.plot(m.DT * np.arange(len(y)), 100 * (y - h0), color=vari,
                    linestyle=tyyli,
                    label=f"taso {h0:g} m".replace(".", ","))
        ax.axhline(5.0, color=VAALEA, linewidth=0.8, zorder=0)
        ax.set_title(nimi, fontsize=9)
        ax.set(xlabel="aika (s)", xlim=(0, 200), ylim=(0, 7.5))
    akselit[0].set_ylabel("pinnan muutos (cm)")
    akselit[1].legend(loc="lower right")
    tallenna(fig, polku)


KUVAT = {
    "uuni-kolme": uuni_kolme, "nelikko": nelikko,
    "perusprosessit": perusprosessit, "tunnistus": tunnistus,
    "pid-osat": pid_osat, "viritys": viritys, "suodatus": suodatus,
    "windup": windup, "siirto": siirto, "juuriura": juuriura,
    "bode": bode, "nyquist": nyquist, "lead-bode": lead_bode,
    "lead-askel": lead_askel, "lag": lag, "myotakytkenta": myotakytkenta,
    "kaskadi": kaskadi, "napasijoittelu": napasijoittelu, "lqr": lqr,
    "integraali": integraali, "havaitsija": havaitsija,
    "naytevali": naytevali, "termostaatti": termostaatti,
    "aikataulutus": aikataulutus,
}


def main() -> None:
    kohde = Path(sys.argv[1])
    kohde.mkdir(parents=True, exist_ok=True)
    valitut = sys.argv[2:] or list(KUVAT)
    for nimi in valitut:
        KUVAT[nimi](kohde / f"{nimi}.png")
        print(f"{nimi}.png")


if __name__ == "__main__":
    main()
