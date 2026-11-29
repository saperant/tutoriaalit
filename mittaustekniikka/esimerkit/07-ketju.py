"""Koko mittausketjun virhebudjetti: 10 kg:n punnitusanturi, vahvistin
ja AD-muunnin. Sama ketju ennen kalibrointia ja sen jälkeen."""

from collections.abc import Sequence

import numpy as np
import numpy.typing as npt
from epavarmuus import Suure, ilmoita, suorakaide, tulosta_budjetti, yhdista

Taulukko = npt.NDArray[np.float64]
ALUE = 10_000.0          # g, anturin nimelliskuorma
KUORMA = 5_000.0         # g, punnittava massa
LAMPO = 10.0             # °C, lämpötilan vaihtelu kalibroinnin jälkeen


# @alku malli
def malli(x: Sequence[Taulukko]) -> Taulukko:
    """Näyttämä grammoina: suhteelliset virheet skaalaavat lukemaa,
    nollan ja lineaarisuuden virheet ovat osuuksia koko alueesta."""
    herkkyys, vahvistus, lampo, lineaarisuus, nolla, kohina, punnus = x
    return (KUORMA * (1.0 + herkkyys + vahvistus + lampo + punnus)
            + ALUE * (lineaarisuus + nolla + kohina))
# @loppu malli


# @alku suureet
def suureet(kalibroitu: bool) -> list[Suure]:
    """Datalehtien rajat suorakaidejakaumina. Kalibrointi tunnetulla
    punnuksella korvaa herkkyyden ja vahvistuksen toleranssit punnuksen
    epävarmuudella; muut virheet jäävät."""
    herkkyys = 0.0 if kalibroitu else suorakaide(0.0025)
    vahvistus = 0.0 if kalibroitu else suorakaide(0.005)
    punnus = suorakaide(0.25 / 5000.0) if kalibroitu else 0.0
    return [
        Suure("anturin herkkyys", 0.0, herkkyys, "suorakaide"),
        Suure("vahvistus", 0.0, vahvistus, "suorakaide"),
        Suure("herkkyyden ryömintä", 0.0,
              suorakaide(20e-6 * LAMPO), "suorakaide"),
        Suure("epälineaarisuus", 0.0,
              suorakaide(300e-6), "suorakaide"),
        Suure("nollan ryömintä", 0.0,
              suorakaide(30e-6 * LAMPO), "suorakaide"),
        Suure("kohina", 0.0, 5e-6),
        Suure("kalibrointipunnus", 0.0, punnus, "suorakaide"),
    ]
# @loppu suureet


# @alku budjetit
for kalibroitu in (False, True):
    tulot = suureet(kalibroitu)
    massa, u_c, osuudet = yhdista(malli, tulot)
    print("kalibroituna:" if kalibroitu else "datalehtien arvoilla:")
    tulosta_budjetti(tulot, osuudet, "g")
    print(f"  tulos: m = {ilmoita(massa, 2.0 * u_c, 'g')}, k = 2\n")
# @loppu budjetit
