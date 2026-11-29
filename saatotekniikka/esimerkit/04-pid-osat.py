"""P-, I- ja D-osan vaikutus uunin lämpötilasäätöön."""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "03-saatopiiri"))
from saatopiiri import (  # noqa: E402
    UUNI,
    Ajo,
    Pid,
    askel,
    iae,
    simuloi,
    tunnusluvut,
)

DT, KESTO, OVI = 0.25, 2000.0, 1200.0


# @alku koe
def koe(kp: float, ti: float = math.inf, td: float = 0.0) -> Ajo:
    """Asetusarvo nousee 10 °C; hetkellä 1200 s ovi vie 10 % tehosta."""
    return simuloi(UUNI, Pid(kp, ti, td, dt=DT), KESTO, DT,
                   askel(0.0, 10.0), hairio=askel(OVI, -10.0))


AJOT = {"P   Kp = 2": koe(2.0),
        "P   Kp = 5": koe(5.0),
        "P   Kp = 10": koe(10.0),
        "PI  Kp = 2, Ti = 100": koe(2.0, 100.0),
        "PI  Kp = 2, Ti = 30": koe(2.0, 30.0),
        "PID Kp = 5, Ti = 50, Td = 10": koe(5.0, 50.0, 10.0)}
# @loppu koe

print(f"{'säädin':30}{'nousu':>6}{'ylitys':>8}{'asettuu':>9}"
      f"{'virhe':>7}{'häiriö':>8}")
for nimi, ajo in AJOT.items():
    luvut = tunnusluvut(ajo, 0.0, OVI)
    print(f"{nimi:30}{luvut.nousuaika:>4.0f} s{luvut.ylitys:>6.0f} %"
          f"{luvut.asettumisaika:>7.0f} s"
          f"{round(luvut.pysyva_virhe, 1) + 0.0:>5.1f} °C"
          f"{iae(ajo, OVI):>8.0f}")
