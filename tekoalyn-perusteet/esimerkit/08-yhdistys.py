"""Termien yhdistäminen: predikaattilogiikan päättelyn perusoperaatio."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "kirjasto"))
from logiikka import Termi, sovella, yhdista  # noqa: E402


def muotoile(t: Termi) -> str:
    if isinstance(t, tuple):
        return f"{t[0]}({', '.join(muotoile(osa) for osa in t[1:])})"
    return t


# @alku kokeet
PARIT: list[tuple[Termi, Termi]] = [
    (("vanhempi", "?x", "liisa"), ("vanhempi", "matti", "?y")),
    (("vanhempi", "?x", "?y"), ("vanhempi", "?y", "anna")),
    (("vanhempi", "matti", "?y"), ("sisar", "matti", "?y")),
    (("tietaa", "?x", ("aiti", "?x")), ("tietaa", "olli", "?z")),
    ("?x", ("seuraaja", "?x")),
]
for a, b in PARIT:
    s = yhdista(a, b)
    print(f"{muotoile(a)}  ja  {muotoile(b)}")
    if s is None:
        print("  ei yhdisty")
    else:
        sidonnat = ", ".join(f"{m} = {muotoile(sovella(m, s))}"
                             for m in sorted(s))
        print(f"  {sidonnat}  ->  {muotoile(sovella(a, s))}")
# @loppu kokeet
