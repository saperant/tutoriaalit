"""Piirtää tutoriaalin kuvat. Käyttö: python3 kuvat/piirra.py KOHDE

Kuvat commitoidaan, joten tätä ei ajeta testeissä. Luvut tulevat joko
esimerkkien testatuista tulosteista (.odotettu) tai samoista funktioista
samoilla siemenillä kuin esimerkeissä.
"""

import contextlib
import importlib.util
import io
import random
import sys
from pathlib import Path
from types import ModuleType

import numpy as np
from matplotlib import rcParams
from matplotlib.axes import Axes
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.figure import Figure
from matplotlib.patches import Rectangle

ESIMERKIT = Path(__file__).resolve().parent.parent / "esimerkit"
sys.path.insert(0, str(ESIMERKIT / "kirjasto"))

from bayes import suodata  # noqa: E402
from haku import Ruudukkoreitti, a_tahti, ahne, tasahintainen  # noqa: E402
from mdp import (  # noqa: E402
    Ruudukkomaailma,
    ahne_politiikka,
    arvoiteraatio,
)

KOROSTUS = "#8C2F8C"
HARMAA = "#5B6B70"
VAALEA = "#B8C4C8"
SININEN = "#2F5D8A"
VIHREA = "#3E7D5A"
ORANSSI = "#C77B30"
rcParams["font.family"] = ["Inter", "DejaVu Sans"]
rcParams["font.size"] = 9
rcParams["axes.spines.top"] = False
rcParams["axes.spines.right"] = False
METATIEDOT = {"Software": None}
LIUKU = LinearSegmentedColormap.from_list("liuku", ["#F3E6F3", KOROSTUS])
LIUKU.set_bad("#E9EDEE")


def uusi(leveys: float = 4.6, korkeus: float = 2.6) -> Figure:
    return Figure(figsize=(leveys, korkeus), dpi=200, layout="constrained")


def tallenna(fig: Figure, polku: Path) -> None:
    fig.savefig(polku, metadata=METATIEDOT)
    print(polku.name)


def lataa(tiedosto: str) -> ModuleType:
    """Lataa numerolla alkavan esimerkin moduulina; tuloste ohitetaan."""
    nimi = "esimerkki_" + tiedosto.removesuffix(".py").replace("-", "_")
    spec = importlib.util.spec_from_file_location(nimi, ESIMERKIT / tiedosto)
    assert spec is not None and spec.loader is not None
    moduuli = importlib.util.module_from_spec(spec)
    sys.modules[nimi] = moduuli
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(moduuli)
    return moduuli


def rivit(tiedosto: str, alku: int, loppu: int) -> list[list[str]]:
    """Testatun tulosteen rivit alku..loppu (1-pohjaiset) sanoiksi jaettuina."""
    teksti = (ESIMERKIT / tiedosto).read_text("utf-8").splitlines()
    return [rivi.split() for rivi in teksti[alku - 1:loppu]]


def tyhja(ax: Axes) -> None:
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)


def ruudukko(polku: Path) -> None:
    """Kolmen haun laajennusjärjestys samassa kartassa (esimerkki
    03-ruudukko)."""
    kartta: list[str] = lataa("03-ruudukko.py").KARTTA
    ongelma = Ruudukkoreitti(kartta)
    haut = (("tasahintainen haku", tasahintainen(ongelma)),
            ("ahne haku", ahne(ongelma, ongelma.etaisyys)),
            ("A*-haku", a_tahti(ongelma, ongelma.etaisyys)))
    fig = uusi(6.4, 5.6)
    akselit = fig.subplots(3, 1)
    korkeus, leveys = len(kartta), len(kartta[0])
    for ax, (nimi, tulos) in zip(akselit, haut, strict=True):
        kuva = np.full((korkeus, leveys), np.nan)
        for i, (r, s) in enumerate(tulos.jarjestys):
            kuva[r, s] = i / max(1, len(tulos.jarjestys) - 1)
        ax.imshow(kuva, cmap=LIUKU, vmin=-0.15, vmax=1.0)
        for r, rivi in enumerate(kartta):
            for s, merkki in enumerate(rivi):
                if merkki == "#":
                    ax.add_patch(_ruutu(s, r, "#3A4447"))
                elif merkki.isdigit():
                    ax.text(s, r, merkki, ha="center", va="center",
                            fontsize=6.5, color=HARMAA)
        tila = ongelma.lahto
        xs, ys = [tila[1]], [tila[0]]
        assert tulos.polku is not None
        for toiminto in tulos.polku:
            tila = next(seur for t, seur, _ in ongelma.seuraajat(tila)
                        if t == toiminto)
            xs.append(tila[1])
            ys.append(tila[0])
        ax.plot(xs, ys, color="black", linewidth=1.4)
        for merkki, (r, s) in (("A", ongelma.lahto), ("B", ongelma.kohde)):
            ax.text(s, r, merkki, ha="center", va="center", fontsize=8,
                    fontweight="bold", color="white",
                    bbox={"boxstyle": "circle,pad=0.15", "fc": "black",
                          "ec": "none"})
        ax.set_xticks(np.arange(-0.5, leveys), minor=True)
        ax.set_yticks(np.arange(-0.5, korkeus), minor=True)
        ax.grid(which="minor", color="white", linewidth=0.6)
        ax.tick_params(which="both", length=0)
        tyhja(ax)
        ax.set_title(f"{nimi}: laajennettu {tulos.laajennettu} ruutua,"
                     f" reitin hinta {tulos.hinta:.0f}", fontsize=8.5,
                     loc="left")
    tallenna(fig, polku)


def _ruutu(x: float, y: float, vari: str) -> Rectangle:
    return Rectangle((x - 0.5, y - 0.5), 1, 1, color=vari, linewidth=0)


def heuristiikat(polku: Path) -> None:
    """Laajennetut solmut ratkaisun syvyyden mukaan (03-heuristiikat)."""
    data = [[int(x) for x in rivi]
            for rivi in rivit("03-heuristiikat.odotettu", 2, 5)]
    syvyys = [r[0] for r in data]
    fig = uusi(4.8, 2.8)
    ax = fig.add_subplot()
    for sarake, nimi, vari, merkki in (
            (1, "h = 0 (tasahintainen)", HARMAA, "s"),
            (2, "h₁: väärässä paikassa", SININEN, "^"),
            (3, "h₂: Manhattan-etäisyys", KOROSTUS, "o")):
        arvot = [r[sarake] for r in data]
        ax.plot(syvyys, arvot, color=vari, marker=merkki, markersize=4,
                linewidth=1.3, label=nimi)
        ax.annotate(f"{arvot[-1]:,}".replace(",", " "),
                    (syvyys[-1], arvot[-1]), textcoords="offset points",
                    xytext=(5, -3), fontsize=7.5, color=vari)
    ax.set_yscale("log")
    ax.set(xlabel="lyhimmän ratkaisun pituus (siirtoa)",
           ylabel="laajennettuja solmuja", xlim=(7, 27.5))
    ax.set_xticks(syvyys)
    ax.legend(frameon=False, fontsize=8)
    tallenna(fig, polku)


def jaahdytys(polku: Path) -> None:
    """Energian kulku: mäenkiipeily jää jumiin, jäähdytys pääsee yli
    (04-kuningattaret, sama alkutila molemmille)."""
    m = lataa("04-kuningattaret.py")
    # Etsitään alkutila, josta pelkkä kiipeily jää paikalliseen minimiin.
    siemen = 0
    while True:
        rng = random.Random(siemen)
        alku = m.satunnainen(rng)
        loppu, _ = m.kiipea(list(alku), random.Random(siemen))
        _, jalki = m.jaahdyta(list(alku), random.Random(siemen))
        if m.uhkia(loppu) > 0 and jalki[-1] == 0 and len(jalki) > 400:
            break
        siemen += 1
    # Kiipeilyn jälki askel kerrallaan: ajetaan uudelleen ja kirjataan.
    kiipeily = [m.uhkia(alku)]
    tila = list(alku)
    rng = random.Random(siemen)
    while True:
        seuraava, askelia = _yksi_askel(m, tila, rng)
        if askelia == 0:
            break
        tila = seuraava
        kiipeily.append(m.uhkia(tila))
    fig = uusi(4.6, 2.3)
    ax = fig.add_subplot()
    # Vaaka-akseli on logaritminen, joten askel 0 piirretään kohtaan 1.
    ax.step(range(1, len(jalki) + 1), jalki, where="post", color=KOROSTUS,
            linewidth=0.9, label="simuloitu jäähdytys")
    ax.step(range(1, len(kiipeily) + 1), kiipeily, where="post",
            color=HARMAA, linewidth=1.6, label="mäenkiipeily")
    ax.plot([len(kiipeily)], [kiipeily[-1]], "o", color=HARMAA,
            markersize=4)
    ax.annotate("paikallinen minimi", (len(kiipeily), kiipeily[-1]),
                textcoords="offset points", xytext=(7, 0), fontsize=7.5,
                color=HARMAA, ha="left", va="center")
    ax.set_xscale("log")
    ax.set(xlabel="askel (logaritminen asteikko)", ylabel="uhkaavia pareja",
           ylim=(-0.5, 10.5))
    ax.set_yticks(range(0, max(jalki) + 1, 2))
    ax2 = ax.twinx()
    askeleet = np.arange(len(jalki))
    ax2.plot(askeleet + 1, 2.0 * 0.995 ** askeleet, color=ORANSSI,
             linewidth=1.0, linestyle="--", label="lämpötila")
    ax2.set_ylabel("lämpötila", color=ORANSSI)
    ax2.tick_params(axis="y", colors=ORANSSI)
    ax2.spines["right"].set_visible(True)
    ax2.spines["right"].set_color(ORANSSI)
    ax2.set_ylim(-0.1, 2.1)
    ax2.set_yticks([0, 0.5, 1.0, 1.5, 2.0])
    kahvat = ax.get_legend_handles_labels()
    kahvat2 = ax2.get_legend_handles_labels()
    ax.legend(kahvat[0] + kahvat2[0], kahvat[1] + kahvat2[1],
              frameon=False, fontsize=8, loc="lower center",
              bbox_to_anchor=(0.5, 1.0), ncols=3)
    tallenna(fig, polku)


def _yksi_askel(m: ModuleType, tila: list[int], rng: random.Random
                ) -> tuple[list[int], int]:
    """Yksi jyrkimmän laskun askel esimerkin kiipea-funktion säännöllä."""
    nyt = m.uhkia(tila)
    paras, parhaat = nyt, []
    for sarake in range(m.N):
        for rivi in range(m.N):
            if rivi == tila[sarake]:
                continue
            naapuri = tila[:sarake] + [rivi] + tila[sarake + 1:]
            arvo = m.uhkia(naapuri)
            if arvo < paras:
                paras, parhaat = arvo, [naapuri]
            elif arvo == paras and arvo < nyt:
                parhaat.append(naapuri)
    if not parhaat:
        return tila, 0
    return rng.choice(parhaat), 1


def karsinta(polku: Path) -> None:
    """Hakupuun koko syvyyden mukaan eri siirtojärjestyksillä (05-nelja)."""
    data = [[int(x) for x in rivi]
            for rivi in rivit("05-nelja.odotettu", 2, 5)]
    syvyys = [r[0] for r in data]
    fig = uusi(4.8, 2.8)
    ax = fig.add_subplot()
    for sarake, nimi, vari, merkki in (
            (1, "minimax", HARMAA, "s"),
            (2, "alfa–beeta, huonoin ensin", ORANSSI, "v"),
            (3, "alfa–beeta, vasemmalta", SININEN, "^"),
            (4, "alfa–beeta, lupaavin ensin", KOROSTUS, "o")):
        arvot = [r[sarake] for r in data]
        ax.plot(syvyys, arvot, color=vari, marker=merkki, markersize=4,
                linewidth=1.3, label=nimi)
        ax.annotate(f"{arvot[-1]:,}".replace(",", " "),
                    (syvyys[-1], arvot[-1]), textcoords="offset points",
                    xytext=(5, -3), fontsize=7.5, color=vari)
    ax.set_yscale("log")
    ax.set(xlabel="hakusyvyys (puolisiirtoa)", ylabel="tutkittuja solmuja",
           xlim=(1.7, 9.4))
    ax.set_xticks(syvyys)
    ax.legend(frameon=False, fontsize=8)
    tallenna(fig, polku)


def puuhaku(polku: Path) -> None:
    """Käyntien jakautuminen sarakkeille kierrosten kasvaessa (06-puuhaku)."""
    data = rivit("06-puuhaku.odotettu", 2, 5)
    fig = uusi(4.2, 2.2)
    ax = fig.add_subplot()
    leveys = 0.2
    varit = (VAALEA, "#C9A3C9", "#A964A9", KOROSTUS)
    for i, rivi in enumerate(data):
        kaynnit = np.array([int(x) for x in rivi[1:6]], dtype=float)
        osuus = kaynnit / kaynnit.sum()
        ax.bar(np.arange(5) + (i - 1.5) * leveys, osuus, width=leveys,
               color=varit[i], label=f"{int(rivi[0])} kierrosta")
    ax.set(xlabel="sarake", ylabel="osuus käynneistä", ylim=(0, 1))
    ax.set_xticks(range(5))
    ax.annotate("ainoa siirto,\njoka torjuu uhan", (2.3, 0.84),
                xytext=(3.0, 0.72), fontsize=7.5, color=KOROSTUS,
                arrowprops={"arrowstyle": "-", "color": KOROSTUS,
                            "linewidth": 0.7})
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    tallenna(fig, polku)


def rajoitteet(polku: Path) -> None:
    """Päättelyn ja heuristiikkojen vaikutus sijoitusten määrään
    (07-kartta ja 07-sudoku)."""
    nimet = ["pelkkä\nperuutus", "+ eteenpäin\ntarkistus", "+ MRV", "+ MAC"]
    kartta = [int(r[-2]) for r in rivit("07-kartta.odotettu", 15, 18)]
    sudoku = [int(r[-3]) for r in rivit("07-sudoku.odotettu", 3, 6)]
    fig = uusi(6.2, 2.6)
    akselit = fig.subplots(1, 2)
    for ax, arvot, otsikko in (
            (akselit[0], kartta, "kartta, 3 väriä (ei ratkaisua)"),
            (akselit[1], sudoku, "sudoku, 32 vihjettä")):
        palkit = ax.bar(range(4), arvot,
                        color=[HARMAA, SININEN, KOROSTUS, KOROSTUS])
        palkit[3].set_alpha(0.6)
        for x, arvo in enumerate(arvot):
            ax.text(x, arvo * 1.25, f"{arvo:,}".replace(",", " "),
                    ha="center", fontsize=7.5)
        ax.set_yscale("log")
        ax.set_ylim(1, max(arvot) * 6)
        ax.set_xticks(range(4), nimet, fontsize=7)
        ax.set_title(otsikko, fontsize=8.5)
    akselit[0].set_ylabel("sijoituksia")
    tallenna(fig, polku)


def otanta(polku: Path) -> None:
    """Otanta-arvion virhe näytemäärän funktiona (09-otanta)."""
    m = lataa("09-otanta.py")
    koot = [100, 300, 1000, 3000, 10_000, 30_000]
    fig = uusi(4.2, 2.45)
    ax = fig.add_subplot()
    for nimi, vari, merkki in (("hylkäys", HARMAA, "s"),
                               ("painotettu", KOROSTUS, "o")):
        virheet = [m.keskivirhe(nimi, n) for n in koot]
        ax.plot(koot, virheet, color=vari, marker=merkki, markersize=4,
                linewidth=1.3,
                label="hylkäysotanta" if nimi == "hylkäys"
                else "uskottavuuspainotus")
    viite = [0.9 / np.sqrt(n) for n in koot]
    ax.plot(koot, viite, color=VAALEA, linestyle="--", linewidth=1.0,
            label="verrannollinen arvoon 1/√n")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set(xlabel="näytteitä n", ylabel="keskimääräinen virhe")
    ax.legend(frameon=False, fontsize=8)
    tallenna(fig, polku)


def suodatus(polku: Path) -> None:
    """Uskomus laakerin tilasta päivä päivältä (09-suodatus)."""
    m = lataa("09-suodatus.py")
    usko = np.array(suodata(m.ALKU, m.SIIRTYMA, m.HAVAINTO, m.MITTAUKSET))
    paivat = np.arange(1, len(m.MITTAUKSET) + 1)
    fig = uusi(4.5, 2.6)
    ax1, ax2 = fig.subplots(2, 1, sharex=True,
                            gridspec_kw={"height_ratios": [1, 2.6]})
    ax1.step(paivat, m.MITTAUKSET, where="mid", color=HARMAA, linewidth=1.2)
    ax1.plot(paivat, m.MITTAUKSET, "o", color=HARMAA, markersize=3.5)
    ax1.set_yticks(range(3), m.TARINA, fontsize=7.5)
    ax1.set_ylim(-0.4, 2.4)
    ax1.set_title("havaittu tärinä", fontsize=8.5, loc="left")
    varit = (VIHREA, ORANSSI, KOROSTUS)
    pohja = np.zeros(len(paivat))
    for i, nimi in enumerate(m.TILAT):
        ax2.bar(paivat, usko[:, i], bottom=pohja, color=varit[i],
                width=0.8, label=nimi)
        pohja += usko[:, i]
    ax2.set(xlabel="päivä", ylabel="P(tila | havainnot)", ylim=(0, 1))
    ax2.set_xticks(paivat)
    ax2.legend(frameon=False, fontsize=8, ncols=3, loc="upper center",
               bbox_to_anchor=(0.5, -0.32))
    tallenna(fig, polku)


def _arvokartta(ax: Axes, maailma: Ruudukkomaailma, otsikko: str) -> None:
    arvot, _ = arvoiteraatio(maailma)
    politiikka = ahne_politiikka(maailma, arvot)
    korkeus, leveys = len(maailma.kartta), len(maailma.kartta[0])
    kuva = np.full((korkeus, leveys), np.nan)
    for (r, s), arvo in arvot.items():
        if not maailma.paate((r, s)):
            kuva[r, s] = arvo
    ax.imshow(kuva, cmap=LIUKU)
    suunta = {"pohjoinen": (0, -1), "itä": (1, 0), "etelä": (0, 1),
              "länsi": (-1, 0)}
    for r, rivi in enumerate(maailma.kartta):
        for s, merkki in enumerate(rivi):
            if merkki == "#":
                ax.add_patch(_ruutu(s, r, "#3A4447"))
            elif merkki == "+":
                ax.add_patch(_ruutu(s, r, VIHREA))
                ax.text(s, r, "+1", ha="center", va="center", color="white",
                        fontsize=9, fontweight="bold")
            elif merkki == "-":
                ax.add_patch(_ruutu(s, r, "#B03A3A"))
                ax.text(s, r, "−1", ha="center", va="center", color="white",
                        fontsize=9, fontweight="bold")
            else:
                dx, dy = suunta[politiikka[r, s]]
                ax.annotate("", xy=(s + 0.3 * dx, r + 0.3 * dy - 0.16),
                            xytext=(s - 0.3 * dx, r - 0.3 * dy - 0.16),
                            arrowprops={"arrowstyle": "-|>", "color": "black",
                                        "linewidth": 1.0})
                ax.text(s, r + 0.33, f"{arvot[r, s]:.2f}".replace(".", ",")
                        .replace("-", "−"),
                        ha="center", va="center", fontsize=8)
    ax.set_xticks(np.arange(-0.5, leveys), minor=True)
    ax.set_yticks(np.arange(-0.5, korkeus), minor=True)
    ax.grid(which="minor", color="white", linewidth=0.8)
    ax.tick_params(which="both", length=0)
    tyhja(ax)
    ax.set_title(otsikko, fontsize=8.5, loc="left")


def arvot(polku: Path) -> None:
    """Arvofunktio ja politiikka kahdella askelpalkkiolla
    (10-arvoiteraatio ja 10-politiikka)."""
    kartta: list[str] = lataa("10-arvoiteraatio.py").KARTTA
    fig = uusi(4.6, 5.7)
    ax1, ax2 = fig.subplots(2, 1)
    _arvokartta(ax1, Ruudukkomaailma(kartta, askelpalkkio=-0.04),
                "askelpalkkio −0,04: alarivistä kierretään kaukaa")
    _arvokartta(ax2, Ruudukkomaailma(kartta, askelpalkkio=-0.3),
                "askelpalkkio −0,3: alarivistä kuilun viertä ylös")
    tallenna(fig, polku)


def suppeneminen(polku: Path) -> None:
    """Arvoiteraation suurin muutos kierroksittain (10-arvoiteraatio)."""
    kartta: list[str] = lataa("10-arvoiteraatio.py").KARTTA
    fig = uusi(4.8, 2.7)
    ax = fig.add_subplot()
    for alennus, vari in ((0.5, SININEN), (1.0, HARMAA), (0.9, KOROSTUS)):
        _, muutokset = arvoiteraatio(Ruudukkomaailma(kartta, alennus=alennus))
        ax.plot(range(1, len(muutokset) + 1), muutokset, color=vari,
                linewidth=1.3,
                label=f"γ = {alennus}".replace(".", ","))
    k = np.arange(1, 45)
    ax.plot(k, muutokset[0] * 0.9 ** (k - 1), color=KOROSTUS, linewidth=0.9,
            linestyle=":", label="yläraja, kun γ = 0,9")
    ax.set_yscale("log")
    ax.set(xlabel="kierros k", ylabel="suurin arvon muutos",
           ylim=(1e-10, 2))
    ax.legend(frameon=False, fontsize=8)
    tallenna(fig, polku)


def oppiminen(polku: Path) -> None:
    """Q-oppimisen jaksotuotot liukuvana keskiarvona (11-q-oppiminen)."""
    m = lataa("11-q-oppiminen.py")
    arvot_, _ = arvoiteraatio(m.MAAILMA)
    ikkuna = 100
    fig = uusi(4.6, 2.5)
    ax = fig.add_subplot()
    varit = (HARMAA, SININEN, ORANSSI, KOROSTUS)
    for (nimi, epsilon, loppu), vari in zip(m.KOKEET, varit, strict=True):
        _, tuotot = m.opi(epsilon, loppu)
        liuku = np.convolve(tuotot, np.ones(ikkuna) / ikkuna, mode="valid")
        ax.plot(np.arange(ikkuna, len(tuotot) + 1), liuku, color=vari,
                linewidth=1.1,
                label=nimi.replace("epsilon", "ε =").replace(".", ",")
                .replace("->", "→"))
    ax.axhline(arvot_[m.ALKU], color="black", linewidth=0.8, linestyle="--")
    ax.text(1500, arvot_[m.ALKU] + 0.07, "optimaalisen politiikan arvo",
            ha="center", fontsize=7.5)
    ax.set(xlabel="jakso", ylabel=f"tuotto ({ikkuna} jakson keskiarvo)",
           ylim=(-0.8, 0.75))
    ax.legend(frameon=False, fontsize=8, ncols=2, loc="lower right")
    tallenna(fig, polku)


KUVAT = {
    "ruudukko": ruudukko,
    "heuristiikat": heuristiikat,
    "jaahdytys": jaahdytys,
    "karsinta": karsinta,
    "puuhaku": puuhaku,
    "rajoitteet": rajoitteet,
    "otanta": otanta,
    "suodatus": suodatus,
    "arvot": arvot,
    "suppeneminen": suppeneminen,
    "oppiminen": oppiminen,
}

if __name__ == "__main__":
    kohde = Path(sys.argv[1])
    valitut = sys.argv[2:] or list(KUVAT)
    for kuvan_nimi in valitut:
        KUVAT[kuvan_nimi](kohde / f"{kuvan_nimi}.png")
