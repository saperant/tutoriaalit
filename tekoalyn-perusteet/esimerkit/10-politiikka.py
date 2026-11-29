"""Politiikkaiteraatio ja mallin parametrien vaikutus politiikkaan."""

import importlib.util
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "kirjasto"))
from mdp import (  # noqa: E402
    Ruudukkomaailma,
    ahne_politiikka,
    arvoiteraatio,
    piirra,
    politiikkaiteraatio,
)

_spec = importlib.util.spec_from_file_location(
    "arvoiteraatio_esimerkki",
    Path(__file__).resolve().parent / "10-arvoiteraatio.py")
assert _spec is not None and _spec.loader is not None
_moduuli = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_moduuli)
KARTTA: list[str] = _moduuli.KARTTA
ALKU: tuple[int, int] = _moduuli.ALKU

if __name__ == "__main__":
    # @alku vertailu
    maailma = Ruudukkomaailma(KARTTA)
    politiikka, arvot, kierroksia = politiikkaiteraatio(maailma)
    arvot_ai, muutokset = arvoiteraatio(maailma)
    sama = politiikka == ahne_politiikka(maailma, arvot_ai)
    ero = max(abs(arvot[t] - arvot_ai[t]) for t in arvot)
    print(f"politiikkaiteraatio: {kierroksia} parannuskierrosta")
    print(f"arvoiteraatio:       {len(muutokset)} päivityskierrosta")
    print(f"sama politiikka: {sama}, arvojen suurin ero {ero:.1e}")
    # @loppu vertailu

    # @alku palkkio
    for askelpalkkio in (-0.01, -0.04, -0.3, -2.0):
        maailma = Ruudukkomaailma(KARTTA, askelpalkkio=askelpalkkio)
        politiikka, arvot = politiikkaiteraatio(maailma)[:2]
        print(f"\naskelpalkkio {askelpalkkio}: alkuruudun arvo"
              f" {arvot[ALKU]:.2f}")
        print("\n".join(piirra(maailma, politiikka)))
    # @loppu palkkio

    # @alku liukkaus
    print()
    for liukas in (0.0, 0.2, 0.5):
        maailma = Ruudukkomaailma(KARTTA, liukas=liukas)
        arvot = arvoiteraatio(maailma)[0]
        suunta = ahne_politiikka(maailma, arvot)[1, 5]
        print(f"liukkaus {liukas}: alkuruudun arvo {arvot[ALKU]:.3f},"
              f" kuilun vieressä {suunta}")
    # @loppu liukkaus
