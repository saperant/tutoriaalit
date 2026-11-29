"""Tokenisointi tavupareja yhdistämällä (BPE, byte pair encoding).

Aloitetaan yksittäisistä merkeistä ja yhdistetään toistuvasti yleisin
vierekkäinen pari uudeksi tokeniksi. Yleiset sanat ja sananosat
päätyvät yhdeksi tokeniksi, harvinaiset jäävät paloiksi."""

from collections import Counter
from pathlib import Path

Pari = tuple[str, str]


# @alku opi
def yhdista(tokenit: list[str], pari: Pari) -> list[str]:
    """Korvaa jokaisen parin esiintymän yhdellä yhdistetyllä tokenilla."""
    tulos: list[str] = []
    i = 0
    while i < len(tokenit):
        if i + 1 < len(tokenit) and (tokenit[i], tokenit[i + 1]) == pari:
            tulos.append(tokenit[i] + tokenit[i + 1])
            i += 2
        else:
            tulos.append(tokenit[i])
            i += 1
    return tulos


def opi_yhdistykset(teksti: str, maara: int) -> list[Pari]:
    """Oppii yhdistyssäännöt: joka kierroksella yleisin vierekkäinen
    pari. Sanaväli ei kuulu pariin, joten token ei ylitä sanarajaa."""
    tokenit = list(teksti)
    saannot: list[Pari] = []
    for _ in range(maara):
        parit = Counter(
            (a, b) for a, b in zip(tokenit, tokenit[1:], strict=False)
            if " " not in a + b and "\n" not in a + b)
        # Tasatilanteessa aakkosjärjestys ratkaisee: tulos on sama
        # joka ajolla.
        pari = max(parit, key=lambda p: (parit[p], p))
        saannot.append(pari)
        tokenit = yhdista(tokenit, pari)
    return saannot
# @loppu opi


# @alku tokenisoi
def tokenisoi(teksti: str, saannot: list[Pari]) -> list[str]:
    """Soveltaa opittuja sääntöjä samassa järjestyksessä uuteen
    tekstiin."""
    tokenit = list(teksti)
    for pari in saannot:
        tokenit = yhdista(tokenit, pari)
    return tokenit
# @loppu tokenisoi


def nayta(tokenit: list[str]) -> str:
    return "|".join(tokenit)


def main() -> None:
    teksti = (Path(__file__).resolve().parent / "11-kielimalli"
              / "teksti.txt").read_text(encoding="utf-8")
    saannot = opi_yhdistykset(teksti, 150)
    print("ensimmäiset säännöt:",
          ", ".join(f"{a}+{b}" for a, b in saannot[:8]))
    print("viimeiset säännöt:  ",
          ", ".join(f"{a}+{b}" for a, b in saannot[-4:]))
    tokenit = tokenisoi(teksti, saannot)
    print(f"merkkejä {len(teksti)}, tokeneita {len(tokenit)},"
          f" sanasto {len(set(tokenit))} eri tokenia")
    print()
    for lause in ("aurinko nousee järven takaa",
                  "lumi sulaa keväällä",
                  "tietokone laskee nopeasti"):
        print(nayta(tokenisoi(lause, saannot)))


if __name__ == "__main__":
    main()
