"""Q-oppiminen: sama ruudukko ilman mallia."""

import importlib.util
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "kirjasto"))
from mdp import (  # noqa: E402
    TOIMINNOT,
    Politiikka,
    Ruudukkomaailma,
    Ruutu,
    Ymparisto,
    ahne_politiikka,
    arvoiteraatio,
    piirra,
    q_arvo,
    q_oppiminen,
)

_spec = importlib.util.spec_from_file_location(
    "arvoiteraatio_esimerkki",
    Path(__file__).resolve().parent / "10-arvoiteraatio.py")
assert _spec is not None and _spec.loader is not None
_moduuli = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_moduuli)
KARTTA: list[str] = _moduuli.KARTTA
ALKU: Ruutu = _moduuli.ALKU

JAKSOJA = 3000
MAAILMA = Ruudukkomaailma(KARTTA)
# Nimi, alku-epsilon ja loppu-epsilon (None = pysyy vakiona).
KOKEET: list[tuple[str, float, float | None]] = [
    ("epsilon 0.0", 0.0, None),
    ("epsilon 0.1", 0.1, None),
    ("epsilon 0.5", 0.5, None),
    ("epsilon 0.5 -> 0.01", 0.5, 0.01),
]


# @alku ahne
def ahne(q: dict[tuple[Ruutu, str], float]) -> Politiikka:
    """Opitun Q-taulun mukainen politiikka."""
    return {tila: max(TOIMINNOT, key=lambda t: q[tila, t])
            for tila in MAAILMA.tilat() if not MAAILMA.paate(tila)}
# @loppu ahne


# @alku koe
def kokeile(politiikka: Politiikka, jaksoja: int = 2000,
            siemen: int = 0) -> float:
    """Politiikan keskituotto alkuruudusta simuloimalla."""
    ymparisto = Ymparisto(MAAILMA, ALKU, random.Random(siemen))
    summa = 0.0
    for _ in range(jaksoja):
        tila, loppu, askelia = ALKU, False, 0
        while not loppu and askelia < 200:
            tila, palkkio, loppu = ymparisto.askel(tila, politiikka[tila])
            summa += palkkio
            askelia += 1
    return summa / jaksoja
# @loppu koe


# @alku opi
def opi(epsilon: float, epsilon_loppu: float | None, siemen: int = 11
        ) -> tuple[dict[tuple[Ruutu, str], float], list[float]]:
    rng = random.Random(siemen)
    ymparisto = Ymparisto(MAAILMA, ALKU, rng)
    return q_oppiminen(ymparisto, JAKSOJA, rng, oppimisnopeus=0.1,
                       epsilon=epsilon, epsilon_loppu=epsilon_loppu)
# @loppu opi


if __name__ == "__main__":
    arvot, _ = arvoiteraatio(MAAILMA)
    paras = ahne_politiikka(MAAILMA, arvot)
    print(f"optimaalinen politiikka: arvo {arvot[ALKU]:.3f},"
          f" simuloitu keskituotto {kokeile(paras):.3f}")

    # @alku vertailu
    print(f"\n{'tutkiminen':20s} {'oppiessa':>9s} {'lopussa':>8s}"
          f" {'opittu':>7s} {'samoja':>7s}")
    for nimi, epsilon, loppu in KOKEET:
        q, tuotot = opi(epsilon, loppu)
        politiikka = ahne(q)
        samoja = sum(politiikka[t] == paras[t] for t in paras)
        print(f"{nimi:20s} {sum(tuotot) / len(tuotot):9.3f}"
              f" {sum(tuotot[-500:]) / 500:8.3f}"
              f" {kokeile(politiikka):7.3f} {samoja:4d}/{len(paras)}")
    # @loppu vertailu

    # @alku taulu
    q, _ = opi(0.5, 0.01)
    print("\nopittu politiikka (epsilon 0.5 -> 0.01):")
    print("\n".join(piirra(MAAILMA, ahne(q))))
    print("\nalkuruudun Q-arvot ja tarkat arvot:")
    for toiminto in TOIMINNOT:
        print(f"  {toiminto:10s} {q[ALKU, toiminto]:6.3f}"
              f" {q_arvo(MAAILMA, arvot, ALKU, toiminto):6.3f}")
    # @loppu taulu
