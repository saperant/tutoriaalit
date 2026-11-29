"""PID:n viritys: Ziegler–Nichols ja lambda-viritys uunille."""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "03-saatopiiri"))
from saatopiiri import (  # noqa: E402
    UUNI,
    UUNI_MALLI,
    Ajo,
    Malli,
    Pid,
    askel,
    iae,
    pid_vaste,
    simuloi,
    tunnusluvut,
    varat,
)

DT, KESTO, OVI = 0.25, 1600.0, 800.0
Viritys = tuple[float, float, float]      # Kp, Ti, Td


# @alku askelkoe
def zn_askelkoe(malli: Malli, pid: bool) -> Viritys:
    """Viritys askelkokeen mallista (K, T, L)."""
    k, t, viive = malli.vahvistus(), malli.nimittaja[0], malli.viive
    if pid:
        return 1.2 * t / (k * viive), 2.0 * viive, 0.5 * viive
    return 0.9 * t / (k * viive), viive / 0.3, 0.0
# @loppu askelkoe


# @alku rajakoe
def kriittinen(malli: Malli) -> tuple[float, float]:
    """Kriittinen vahvistus Ku ja värähtelyn jakso Tu."""
    v = varat(malli.vaste, 1e-4, 10.0)
    return v.vahvistusvara, 2.0 * math.pi / v.w_180


def zn_rajakoe(ku: float, tu: float, pid: bool) -> Viritys:
    if pid:
        return 0.6 * ku, tu / 2.0, tu / 8.0
    return 0.45 * ku, tu / 1.2, 0.0
# @loppu rajakoe


# @alku simc
def simc(malli: Malli, lam: float) -> Viritys:
    """PI-viritys mallista (K, T, L); lam on suljetun piirin aikavakio."""
    k, t, viive = malli.vahvistus(), malli.nimittaja[0], malli.viive
    return t / (k * (lam + viive)), min(t, 4.0 * (lam + viive)), 0.0
# @loppu simc


def koe(viritys: Viritys, malli: Malli = UUNI) -> Ajo:
    return simuloi(malli, Pid(*viritys, dt=DT), KESTO, DT,
                   askel(0.0, 10.0), hairio=askel(OVI, -10.0))


def raportti(nimi: str, viritys: Viritys, malli: Malli = UUNI) -> str:
    kp, ti, td = viritys
    ajo = koe(viritys, malli)
    luvut = tunnusluvut(ajo, 0.0, OVI)
    v = varat(lambda w: malli.vaste(w) * pid_vaste(kp, ti, td, w),
              1e-4, 10.0)
    if not math.isfinite(luvut.asettumisaika):
        return f"{nimi:14}{kp:>6.2f}{ti:>6.0f}{td:>5.0f}   epästabiili"
    return (f"{nimi:14}{kp:>6.2f}{ti:>6.0f}{td:>5.0f}{luvut.ylitys:>7.0f} %"
            f"{luvut.asettumisaika:>7.0f} s{iae(ajo, OVI):>7.0f}"
            f"{v.vaihevara:>6.0f}°{v.ms:>6.1f}")


OTSIKKO = (f"{'':14}{'Kp':>6}{'Ti':>6}{'Td':>5}{'ylitys':>9}{'asettuu':>9}"
           f"{'häiriö':>7}{'vara':>7}{'Ms':>6}")

KU, TU = kriittinen(UUNI)
print(f"Ku = {KU:.1f}, Tu = {TU:.0f} s")
VIRITYKSET = {"askelkoe PI": zn_askelkoe(UUNI_MALLI, pid=False),
              "askelkoe PID": zn_askelkoe(UUNI_MALLI, pid=True),
              "rajakoe PI": zn_rajakoe(KU, TU, pid=False),
              "rajakoe PID": zn_rajakoe(KU, TU, pid=True)}
L = UUNI_MALLI.viive
for kerroin in (0.5, 1.0, 2.0, 5.0):
    VIRITYKSET[f"lambda = {kerroin:g} L"] = simc(UUNI_MALLI, kerroin * L)
print(OTSIKKO)
for nimi, viritys in VIRITYKSET.items():
    print(raportti(nimi, viritys))

# @alku viive
# Samat viritykset, mutta todellinen viive onkin 15 s eikä 5 s.
HIDAS = Malli(UUNI.osoittaja, UUNI.nimittaja, viive=15.0)
print("todellinen viive 15 s:")
for nimi in ("askelkoe PID", "rajakoe PID", "lambda = 1 L"):
    print(raportti(nimi, VIRITYKSET[nimi], HIDAS))
# @loppu viive
