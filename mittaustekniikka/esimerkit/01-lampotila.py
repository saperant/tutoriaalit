"""Ensimmäinen mittaus: uunin lämpötila Pt100-anturilla.

Mittaus simuloidaan: anturin läpi ajetaan 1 mA:n virta ja jännite luetaan
mittarilla, jonka lukemassa on kohinaa. Anturi on kytketty kahdella
johtimella, joiden resistanssi jää mittaajalta huomaamatta.
"""

import numpy as np
import numpy.typing as npt
from anturit import pt100_lampotila, pt100_vastus

Taulukko = npt.NDArray[np.float64]

TOSI = 150.0           # °C, uunin todellinen lämpötila
VIRTA = 1.000e-3       # A
JOHTIMET = 2 * 0.25    # ohm, kaksi 0,25 ohmin johdinta sarjassa
KOHINA = 20e-6         # V, lukeman keskihajonta

rng = np.random.default_rng(2026)


# @alku mittaus
def mittaa(n: int) -> Taulukko:
    """n jännitelukemaa: anturi, johtimet ja mittarin kohina."""
    jannite = VIRTA * (float(pt100_vastus(TOSI)) + JOHTIMET)
    return jannite + rng.normal(0.0, KOHINA, n)


def lampotilaksi(jannite: Taulukko) -> Taulukko:
    return pt100_lampotila(jannite / VIRTA)
# @loppu mittaus


# @alku tulos
yksi = float(lampotilaksi(mittaa(1))[0])
print(f"yksi lukema: {yksi:.2f} °C")

sarja = lampotilaksi(mittaa(20))
keskiarvo = float(sarja.mean())
hajonta = float(sarja.std(ddof=1))
print(f"20 lukemaa:  keskiarvo {keskiarvo:.2f} °C,"
      f" keskihajonta {hajonta:.2f} °C")
print(f"todellinen:  {TOSI:.2f} °C, virhe {keskiarvo - TOSI:+.2f} °C")
# @loppu tulos
