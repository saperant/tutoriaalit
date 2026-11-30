"""Konfiguraation validointi käynnistyksessä: fail fast."""
import os
from dataclasses import dataclass

SALLITUT_LOKITASOT = ("debug", "info", "warn", "error")


@dataclass(frozen=True)
class Konfig:
    portti: int
    isäntä: str
    loki: str

    @classmethod
    def lue(cls) -> "Konfig":
        virheet: list[str] = []
        portti_raw = os.environ.get("KONFIG_PORTTI", "8080")
        try:
            portti = int(portti_raw)
            if not 1 <= portti <= 65535:
                virheet.append(f"portti {portti} ei ole välillä 1-65535")
        except ValueError:
            virheet.append(f"portti ei ole luku: {portti_raw!r}")
            portti = 0
        loki = os.environ.get("KONFIG_LOKI", "info")
        if loki not in SALLITUT_LOKITASOT:
            virheet.append(f"loki ei ole sallittu: {loki!r}")
        if virheet:
            raise SystemExit("konfiguraatiovirhe: " + "; ".join(virheet))
        return cls(portti=portti, isäntä="localhost", loki=loki)


k = Konfig.lue()
print(f"käynnistys: portti {k.portti}, isäntä {k.isäntä}, loki {k.loki}")
