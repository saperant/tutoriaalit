"""Asetusarvon painotus ja derivaatta mittauksesta."""

import sys
from pathlib import Path

HAKEMISTO = Path(__file__).resolve().parent
sys.path.insert(0, str(HAKEMISTO / "03-saatopiiri"))
sys.path.insert(0, str(HAKEMISTO / "06-pid"))
import saatopiiri as sp  # noqa: E402
from pid import Asetukset, Pid  # noqa: E402

DT, KESTO, ALKU, OVI = 0.5, 1600.0, 100.0, 900.0

# @alku painotus
SAATIMET: dict[str, sp.Saadin] = {
    "oppikirjan PID": sp.Pid(5.0, 50.0, 10.0, dt=DT),
    "b = 1": Pid(Asetukset(5.0, 50.0, 10.0, b=1.0), DT),
    "b = 0.5": Pid(Asetukset(5.0, 50.0, 10.0, b=0.5), DT),
    "b = 0": Pid(Asetukset(5.0, 50.0, 10.0, b=0.0), DT),
}
AJOT = {nimi: sp.simuloi(sp.UUNI, saadin, KESTO, DT, sp.askel(ALKU, 10.0),
                         hairio=sp.askel(OVI, -10.0))
        for nimi, saadin in SAATIMET.items()}
# @loppu painotus

print(f"{'':16}{'ylitys':>8}{'nousu':>7}{'suurin teho':>13}{'häiriö':>8}")
for nimi, ajo in AJOT.items():
    luvut = sp.tunnusluvut(ajo, ALKU, OVI)
    print(f"{nimi:16}{luvut.ylitys:>6.0f} %{luvut.nousuaika:>5.0f} s"
          f"{max(ajo.ohjaus):>11.0f} %{sp.iae(ajo, OVI):>8.0f}")
