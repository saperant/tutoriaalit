"""Toimilaitteen kyllästys ja integraattorin windup."""

import sys
from pathlib import Path

import numpy as np

HAKEMISTO = Path(__file__).resolve().parent
sys.path.insert(0, str(HAKEMISTO / "03-saatopiiri"))
sys.path.insert(0, str(HAKEMISTO / "06-pid"))
import saatopiiri as sp  # noqa: E402
from pid import Asetukset, Pid  # noqa: E402

DT, KESTO, TAVOITE = 0.5, 1500.0, 150.0

# @alku windup
# Kylmä uuni lämmitetään 150 °C:n nousuun. Teho on rajattu välille
# 0-100 %, ja pysyvä tila vaatii 75 %.
SAATIMET = {
    "ei rajoja": Asetukset(1.3, 106.0),
    "rajat, ei anti-windupia": Asetukset(1.3, 106.0, u_min=0.0,
                                         u_max=100.0, anti_windup=False),
    "rajat ja anti-windup": Asetukset(1.3, 106.0, u_min=0.0, u_max=100.0),
}
AJOT = {nimi: sp.simuloi(sp.UUNI, Pid(a, DT), KESTO, DT,
                         sp.askel(0.0, TAVOITE))
        for nimi, a in SAATIMET.items()}
# @loppu windup

print(f"{'':25}{'suurin teho':>12}{'rajalla':>9}{'ylitys':>10}"
      f"{'asettuu':>9}")
for nimi, ajo in AJOT.items():
    luvut = sp.tunnusluvut(ajo)
    rajalla = DT * float(np.sum(ajo.ohjaus >= 100.0))
    print(f"{nimi:25}{max(ajo.ohjaus):>10.0f} %{rajalla:>7.0f} s"
          f"{max(ajo.lahto) - TAVOITE:>7.1f} °C"
          f"{luvut.asettumisaika:>7.0f} s")
