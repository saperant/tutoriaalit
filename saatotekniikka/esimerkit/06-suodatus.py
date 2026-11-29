"""Derivaatan suodatus: mittauskohina ei saa päätyä toimilaitteelle."""

import sys
from pathlib import Path

import numpy as np

HAKEMISTO = Path(__file__).resolve().parent
sys.path.insert(0, str(HAKEMISTO / "03-saatopiiri"))
sys.path.insert(0, str(HAKEMISTO / "06-pid"))
import saatopiiri as sp  # noqa: E402
from pid import Asetukset, Pid  # noqa: E402

DT, KESTO, OVI = 0.5, 1600.0, 800.0
KOHINA = np.random.default_rng(2).normal(0.0, 0.3, round(KESTO / DT))

# @alku suodatus
SAATIMET: dict[str, sp.Saadin] = {
    "ei suodatusta": sp.Pid(5.0, 50.0, 10.0, dt=DT),
    "N = 20": Pid(Asetukset(5.0, 50.0, 10.0, n=20.0), DT),
    "N = 5": Pid(Asetukset(5.0, 50.0, 10.0, n=5.0), DT),
    "N = 2": Pid(Asetukset(5.0, 50.0, 10.0, n=2.0), DT),
}
AJOT = {nimi: sp.simuloi(sp.UUNI, saadin, KESTO, DT, sp.askel(0.0, 10.0),
                         hairio=sp.askel(OVI, -10.0), kohina=KOHINA)
        for nimi, saadin in SAATIMET.items()}
# @loppu suodatus

print(f"{'':15}{'tehon hajonta':>14}{'lämmön hajonta':>16}{'häiriö':>8}")
vakaa = slice(round(500.0 / DT), round(OVI / DT))
for nimi, ajo in AJOT.items():
    print(f"{nimi:15}{np.std(ajo.ohjaus[vakaa]):>12.1f} %"
          f"{np.std(ajo.lahto[vakaa]):>13.2f} °C{sp.iae(ajo, OVI):>8.0f}")
