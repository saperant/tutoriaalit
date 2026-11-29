"""Piirtää tutoriaalin kuvat. Käyttö: python3 kuvat/piirra.py KOHDE

Kuvat commitoidaan, joten tätä ei ajeta testeissä. Taulukon jaon kuva
lasketaan luvun 7 taulukon kaavoista (alkio i pankissa i mod F tai
i / (koko / F)) ja esimerkin 07-matriisi lukukuvioista. Bittileveyksien
kuvan luvut luetaan esimerkin 09-leveydet testatusta tulosteesta
(tiedosto odotettu), joten kuva näyttää saman, minkä testi tarkistaa.
"""

import re
import sys
from pathlib import Path

from matplotlib import rcParams
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.patches import Rectangle

KOROSTUS = "#B04848"          # alueen Laitteistosuunnittelu väri
SININEN = "#1F78C8"           # toinen sarja (erottuu myös värisokealle)
PANKIT = ["#F0DADA", "#D5E6EE", "#F1E3CC", "#DCE8D4"]
HARMAA = "#5B6B70"
MUSTE = "#1F2A2E"
rcParams["font.family"] = ["Inter", "DejaVu Sans"]
rcParams["font.size"] = 9
rcParams["text.color"] = MUSTE
N, F = 4, 4                    # 4 x 4 -matriisi, neljä pankkia


def ruudukko(ax: Axes, otsikko: str, pankki: list[int],
             luettavat: list[int]) -> None:
    """16 alkiota matriisin muodossa: väri on pankki, kehys kierroksen
    lukemat alkiot."""
    ax.set_axis_off()
    ax.set_xlim(-0.1, N + 0.1)
    ax.set_ylim(N + 0.1, -0.75)
    ax.set_aspect("equal")
    ax.set_title(otsikko, fontsize=8)
    for i in range(N * N):
        rivi, sarake = divmod(i, N)
        ax.add_patch(Rectangle((sarake, rivi), 1, 1,
                               facecolor=PANKIT[pankki[i]],
                               edgecolor=HARMAA, linewidth=0.6))
        ax.text(sarake + 0.5, rivi + 0.42, str(i), ha="center",
                va="center", fontsize=8)
        ax.text(sarake + 0.5, rivi + 0.8, f"pankki {pankki[i]}",
                ha="center", va="center", fontsize=5, color=HARMAA)
    for i in luettavat:
        rivi, sarake = divmod(i, N)
        ax.add_patch(Rectangle((sarake + 0.05, rivi + 0.05), 0.9, 0.9,
                               facecolor="none", edgecolor=KOROSTUS,
                               linewidth=1.8))
    samat = len({pankki[i] for i in luettavat}) < len(luettavat)
    ax.text(N / 2, -0.3, "neljä lukua samasta pankista" if samat
            else "jokainen luku eri pankista", ha="center", fontsize=7,
            color=KOROSTUS if samat else MUSTE)


def jako(polku: Path) -> None:
    syklinen = [i % F for i in range(N * N)]
    lohko = [i // (N * N // F) for i in range(N * N)]
    rivi = [N * 1 + k for k in range(N)]          # A: rivi i = 1
    sarake = [N * k + 2 for k in range(N)]        # B: sarake j = 2
    fig = Figure(figsize=(6.4, 2.1), dpi=200, layout="constrained")
    akselit = fig.subplots(1, 4)
    ruudukko(akselit[0], "A, syklinen jako", syklinen, rivi)
    ruudukko(akselit[1], "A, lohkojako", lohko, rivi)
    ruudukko(akselit[2], "B, syklinen jako", syklinen, sarake)
    ruudukko(akselit[3], "B, lohkojako", lohko, sarake)
    fig.savefig(polku, metadata={"Software": None})


def ajot(odotettu: Path) -> list[dict[str, float]]:
    """Esimerkin 09-leveydet ajot oletuskellolla: näytteen leveys W (0 =
    int-ydin), minihls:n arviot ja Yosysin tulokset."""
    tulos = []
    for ajo in re.split(r"^# @alku ajo\d+$", odotettu.read_text("utf-8"),
                        flags=re.MULTILINE)[1:]:
        komento = ajo.splitlines()[1]
        if "--kello" in komento:
            continue

        def luku(kuvio: str, teksti: str = ajo) -> float:
            osuma = re.search(kuvio, teksti)
            assert osuma is not None, kuvio
            return float(osuma.group(1))

        leveys = 0.0 if "mac_int" in komento else \
            luku(r"-DW=(\d+)", komento) if "-DW" in komento else 12.0
        tulos.append({"w": leveys,
                      "ketju": luku(r"pisin ketju ([\d.]+) ns"),
                      "osatulot": luku(r"osatuloja (\d+)"),
                      "lut": luku(r"iCE40: LUT4 (\d+)")})
    return sorted(tulos, key=lambda a: a["w"])


def siisti(ax: Axes, otsikko: str, x: str, y: str) -> None:
    ax.set_title(otsikko, fontsize=9, loc="left")
    ax.set_xlabel(x, fontsize=8)
    ax.set_ylabel(y, fontsize=8)
    ax.tick_params(labelsize=8, colors=HARMAA, length=2)
    ax.grid(axis="y", color="#E3E7E8", linewidth=0.5)
    ax.set_axisbelow(True)
    for reuna in ("top", "right"):
        ax.spines[reuna].set_visible(False)
    for reuna in ("left", "bottom"):
        ax.spines[reuna].set_color(HARMAA)
        ax.spines[reuna].set_linewidth(0.6)


def leveydet(polku: Path, odotettu: Path) -> None:
    """Pistetulo eri näyteleveyksillä: iCE40:n hakutaulut, minihls:n arvio
    Yosysin tulosta vastaan ja viivemallin pisin ketju."""
    kaikki = ajot(odotettu)
    c_int = next(a for a in kaikki if a["w"] == 0)
    typitetyt = [a for a in kaikki if a["w"] > 0]
    w = [a["w"] for a in typitetyt]
    fig = Figure(figsize=(6.4, 2.7), dpi=200, layout="constrained")
    lut, arvio, viive = fig.subplots(1, 3)

    siisti(lut, "Hakutaulut (Yosys, iCE40)", "näytteen leveys W (bittiä)",
           "LUT4")
    lut.axhline(c_int["lut"], color=HARMAA, linewidth=1, linestyle="--")
    lut.text(8, c_int["lut"] - 45, f"int: {c_int['lut']:.0f}", fontsize=8,
             color=MUSTE, va="top")
    lut.plot(w, [a["lut"] for a in typitetyt], color=KOROSTUS, linewidth=1.6,
             marker="o", markersize=4)
    for a in typitetyt:
        lut.annotate(f"{a['lut']:.0f}", (a["w"], a["lut"]), fontsize=7.5,
                     textcoords="offset points", xytext=(4, -8))
    lut.set_xticks(w)
    lut.set_xlim(6, 36)
    lut.set_ylim(0, 1600)

    siisti(arvio, "Arvio vastaan synteesi", "kertojan osatuloja (minihls)",
           "LUT4 (Yosys)")
    kulma = sum(a["lut"] * a["osatulot"] for a in kaikki) / \
        sum(a["osatulot"] ** 2 for a in kaikki)
    arvio.plot([0, 560], [0, 560 * kulma], color=HARMAA, linewidth=0.8,
               linestyle="--")
    arvio.text(590, 30, f"{kulma:.1f} LUT4 / osatulo".replace(".", ","),
               fontsize=7.5, color=MUSTE, ha="right")
    arvio.plot([a["osatulot"] for a in typitetyt],
               [a["lut"] for a in typitetyt], color=KOROSTUS, linestyle="",
               marker="o", markersize=4)
    arvio.plot([c_int["osatulot"]], [c_int["lut"]], color=SININEN,
               linestyle="", marker="s", markersize=4)
    for a in typitetyt:
        arvio.annotate(f"W = {a['w']:.0f}", (a["osatulot"], a["lut"]),
                       fontsize=7.5, textcoords="offset points",
                       xytext=(5, -7))
    arvio.annotate("int", (c_int["osatulot"], c_int["lut"]), fontsize=7.5,
                   textcoords="offset points", xytext=(-5, 3), ha="right")
    arvio.set_xlim(0, 600)
    arvio.set_ylim(0, 1600)

    siisti(viive, "Pisin ketju (minihls:n malli)",
           "näytteen leveys W (bittiä)", "ns")
    viive.axhline(c_int["ketju"], color=HARMAA, linewidth=1, linestyle="--")
    viive.text(8, c_int["ketju"] + 0.15,
               f"int: {c_int['ketju']:.1f} ns".replace(".", ","), fontsize=8,
               color=MUSTE)
    viive.axhline(8, color=SININEN, linewidth=1, linestyle=":")
    viive.text(8, 8.2, "kellojakso 8 ns", fontsize=8, color=MUSTE)
    viive.plot(w, [a["ketju"] for a in typitetyt], color=KOROSTUS,
               linewidth=1.6, marker="o", markersize=4)
    for a in typitetyt:
        viive.annotate(f"{a['ketju']:.2f}".replace(".", ","),
                       (a["w"], a["ketju"]), fontsize=7.5,
                       textcoords="offset points",
                       xytext=(-24, 6) if a is typitetyt[-1] else (3, -9))
    viive.set_xticks(w)
    viive.set_xlim(6, 36)
    viive.set_ylim(0, 11)
    fig.savefig(polku, metadata={"Software": None})


def main() -> None:
    kohde = Path(sys.argv[1])
    jako(kohde / "jako.png")
    print("jako.png")
    esimerkit = Path(__file__).resolve().parent.parent / "esimerkit"
    leveydet(kohde / "leveydet.png", esimerkit / "09-leveydet" / "odotettu")
    print("leveydet.png")


if __name__ == "__main__":
    main()
