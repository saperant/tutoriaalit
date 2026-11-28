"""Ei ilmaista lounasta: kaikkien kohdefunktioiden yli jokainen oppija
on opetusjoukon ulkopuolella yhtä hyvä kuin kolikonheitto."""

from collections.abc import Callable
from itertools import product

import numpy as np
import numpy.typing as npt

Bitit = npt.NDArray[np.int64]
Oppija = Callable[[Bitit, Bitit, Bitit], Bitit]


# @alku oppijat
def enemmisto(x: Bitit, y: Bitit, uudet: Bitit) -> Bitit:
    """Ennustaa kaikille opetusjoukon yleisimmän luokan."""
    return np.full(len(uudet), int(2 * y.sum() > len(y)), dtype=np.int64)


def naapurit(x: Bitit, y: Bitit, uudet: Bitit) -> Bitit:
    """Lähimpien naapurien enemmistö Hammingin etäisyydellä."""
    d = (uudet[:, None, :] != x[None, :, :]).sum(axis=2)
    lahimmat = d == d.min(axis=1, keepdims=True)
    ykkosia = (lahimmat * y[None, :]).sum(axis=1)
    return np.asarray(2 * ykkosia > lahimmat.sum(axis=1), dtype=np.int64)


def vastarannan(x: Bitit, y: Bitit, uudet: Bitit) -> Bitit:
    """Ennustaa päinvastoin kuin lähimmät naapurit."""
    return 1 - naapurit(x, y, uudet)
# @loppu oppijat


# @alku koe
def keskiosuvuus(oppija: Oppija, syotteet: Bitit, kohteet: list[Bitit],
                 opetus: Bitit, uudet: Bitit) -> float:
    """Osuvuus opetusjoukon ulkopuolisissa pisteissä keskiarvona
    annetuista kohdefunktioista (funktio = luokka jokaiselle syötteelle)."""
    osumat = [np.mean(oppija(syotteet[opetus], f[opetus], syotteet[uudet])
                      == f[uudet]) for f in kohteet]
    return float(np.mean(osumat))
# @loppu koe


def main() -> None:
    # @alku ajo
    # Syötteet: kaikki 16 neljän bitin yhdistelmää, joista 11 opetukseen.
    syotteet = np.array(list(product((0, 1), repeat=4)), dtype=np.int64)
    jarjestys = np.random.default_rng(0).permutation(16)
    opetus, uudet = np.sort(jarjestys[:11]), np.sort(jarjestys[11:])

    kaikki = [np.array(f, dtype=np.int64)
              for f in product((0, 1), repeat=16)]
    # "Säännölliset" kohteet: yksi bitti tai ykkösten määrän kynnys
    # sekä näiden vastakohdat.
    saannolliset = [syotteet[:, i] for i in range(4)]
    saannolliset += [(syotteet.sum(axis=1) >= t).astype(np.int64)
                     for t in (1, 2, 3, 4)]
    saannolliset += [1 - f for f in saannolliset]

    oppijat: dict[str, Oppija] = {"enemmistö": enemmisto,
                                  "lähimmät naapurit": naapurit,
                                  "vastarannan": vastarannan}
    print(f"oppija             kaikki {len(kaikki)} funktiota"
          f"   {len(saannolliset)} säännöllistä")
    for nimi, oppija in oppijat.items():
        a = keskiosuvuus(oppija, syotteet, kaikki, opetus, uudet)
        b = keskiosuvuus(oppija, syotteet, saannolliset, opetus, uudet)
        print(f"{nimi:17s}  {a:22.3f}  {b:16.3f}")
    # @loppu ajo


if __name__ == "__main__":
    main()
