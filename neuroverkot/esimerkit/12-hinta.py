"""Mitä malli maksaa: parametrien ja kertolaskujen määrä.

Kaavat tarkistetaan omaa pientä kielimallia vasten ja sovelletaan
sitten samaan arkkitehtuuriin suuremmissa mitoissa."""

import sys
from pathlib import Path

import numpy as np

HAKEMISTO = Path(__file__).resolve().parent
sys.path.insert(0, str(HAKEMISTO / "04-pienverkko"))
sys.path.insert(0, str(HAKEMISTO / "11-kielimalli"))
from kielimalli import Kielimalli  # noqa: E402


# @alku parametrit
def parametreja(sanasto: int, d: int, lohkoja: int, konteksti: int) -> int:
    """Transformer-kielimallin parametrien määrä."""
    upotukset = sanasto * d + konteksti * d
    huomio = 4 * (d * d + d)                 # kysely, avain, arvo, ulos
    verkko = (d * 4 * d + 4 * d) + (4 * d * d + d)
    normit = 2 * 2 * d
    lahto = 2 * d + d * sanasto + sanasto    # normalisointi + lähtökerros
    return upotukset + lohkoja * (huomio + verkko + normit) + lahto
# @loppu parametrit


# @alku kertolaskut
def kertolaskuja(sanasto: int, d: int, lohkoja: int, pituus: int) -> int:
    """Kertolaskut, kun malli käsittelee pituus tokenin jonon kerran.
    Lineaariset kerrokset: yksi kertolasku painoa ja tokenia kohti.
    Huomio: jokainen paikka verrataan jokaiseen (pituus^2)."""
    lineaariset = pituus * (4 * d * d + 8 * d * d)
    huomio = 2 * pituus * pituus * d         # pisteet ja painotettu summa
    lahto = pituus * d * sanasto
    return lohkoja * (lineaariset + huomio) + lahto
# @loppu kertolaskut


# @alku pienet
def taysin_kytketty(koot: list[int]) -> tuple[int, int]:
    """Parametrit ja kertolaskut yhtä syötettä kohti."""
    parit = list(zip(koot, koot[1:], strict=False))
    return (sum(a * b + b for a, b in parit), sum(a * b for a, b in parit))


def konvoluutioverkko(suotimia: int = 8) -> tuple[int, int]:
    """Luvun 8 verkko: 3 x 3 -suotimet 8 x 8 -kuvalle, poolaus ja
    lähtökerros. Suodin lasketaan jokaisessa 36 kohdassa erikseen."""
    parametrit = suotimia * 9 + suotimia + suotimia * 9 * 10 + 10
    kertolaskut = suotimia * 9 * 36 + suotimia * 9 * 10
    return parametrit, kertolaskut
# @loppu pienet


def luku(n: float) -> str:
    """Suuri luku luettavassa muodossa."""
    for raja, nimi in ((1e12, "bilj."), (1e9, "mrd."), (1e6, "milj."),
                       (1e3, "tuhatta")):
        if n >= raja:
            return f"{n / raja:.1f} {nimi}"
    return f"{n:.0f}"


def main() -> None:
    print("verkko                 parametreja  kertolaskuja / syöte")
    for nimi, (p, k) in (
            ("softmax-regressio", taysin_kytketty([64, 10])),
            ("verkko 64-32-10", taysin_kytketty([64, 32, 10])),
            ("konvoluutioverkko", konvoluutioverkko())):
        print(f"{nimi:<22} {p:>11}  {k:>20}")
    print()
    oma = Kielimalli(24, np.random.default_rng(0))
    todellinen = sum(p.arvo.size for p in oma.parametrit())
    print(f"oma malli: kaava {parametreja(24, 32, 1, 32)},"
          f" laskettu mallista {todellinen}")
    print()
    print("sanasto      d  lohkoja  konteksti  parametreja  muisti (4 t)"
          "  kertolaskuja")
    for sanasto, d, lohkoja, konteksti in (
            (24, 32, 1, 32),
            (50_000, 768, 12, 1024),
            (50_000, 4096, 48, 8192)):
        p = parametreja(sanasto, d, lohkoja, konteksti)
        k = kertolaskuja(sanasto, d, lohkoja, konteksti)
        muisti = 4 * p
        yksikko = (f"{muisti / 1e9:.1f} Gt" if muisti >= 1e9
                   else f"{muisti / 1e6:.1f} Mt")
        print(f"{sanasto:>7} {d:>6} {lohkoja:>8} {konteksti:>10}  "
              f"{luku(p):>11}  {yksikko:>12}  {luku(k):>12}")


if __name__ == "__main__":
    main()
