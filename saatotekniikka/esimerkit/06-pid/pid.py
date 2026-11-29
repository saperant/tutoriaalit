"""Käytännön PID-säädin kiinteällä näytevälillä.

Oppikirjan kaavaan verrattuna: derivaatta lasketaan mittauksesta ja
suodatetaan, asetusarvoa painotetaan P-osassa, ohjaus rajataan ja
integraattori pysäytetään rajalla (anti-windup). Käsiajolla säädin
seuraa käsin annettua ohjausta, jolloin vaihto automaatille on tasainen.
"""

import math
from dataclasses import dataclass


# @alku asetukset
@dataclass(frozen=True)
class Asetukset:
    kp: float
    ti: float = math.inf
    td: float = 0.0
    n: float = 10.0             # derivaatan suodin: aikavakio Td / N
    b: float = 1.0              # asetusarvon paino P-osassa (0...1)
    u_min: float = -math.inf    # ohjauksen rajat
    u_max: float = math.inf
    anti_windup: bool = True
    tt: float | None = None     # integraattorin palautusaika, oletus Ti
# @loppu asetukset


# @alku pid
class Pid:
    def __init__(self, asetukset: Asetukset, dt: float) -> None:
        self.a, self.dt = asetukset, dt
        self._i = 0.0                       # integraaliosa (ohjausta)
        self._d = 0.0                       # suodatettu derivaattaosa
        self._mittaus: float | None = None  # edellinen mittaus

    def askel(self, asetus: float, mittaus: float,
              kasiohjaus: float | None = None) -> float:
        """Laskee ohjauksen; kutsutaan kerran näytevälissä."""
        a, dt = self.a, self.dt
        p = a.kp * (a.b * asetus - mittaus)

        # Derivaatta mittauksesta, suodatus takenevalla Eulerilla.
        if self._mittaus is not None and a.td > 0.0:
            tf = a.td / a.n
            muutos = mittaus - self._mittaus
            self._d = (tf * self._d - a.kp * a.td * muutos) / (tf + dt)
        self._mittaus = mittaus

        if kasiohjaus is not None:
            # Käsiajo: integraattori seuraa, jotta vaihto on tasainen.
            self._i = kasiohjaus - p - self._d
            return kasiohjaus

        haluttu = p + self._i + self._d
        ohjaus = min(max(haluttu, a.u_min), a.u_max)

        # Integraattori seuraavaa askelta varten. Rajalla erotus
        # (ohjaus - haluttu) vetää integraattoria takaisin.
        self._i += a.kp * dt / a.ti * (asetus - mittaus)
        if a.anti_windup and math.isfinite(a.ti):
            tt = a.ti if a.tt is None else a.tt
            self._i += dt / tt * (ohjaus - haluttu)
        return ohjaus
# @loppu pid
