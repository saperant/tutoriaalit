"""Virheellinen konfiguraatio pysäyttää käynnistyksen (fail fast)."""
import os

os.environ["KONFIG_PORTTI"] = "99999"
os.environ["KONFIG_LOKI"] = "verbose"

portti = int(os.environ["KONFIG_PORTTI"])
loki = os.environ["KONFIG_LOKI"]
virheet: list[str] = []
if not 1 <= portti <= 65535:
    virheet.append(f"portti {portti} ei ole välillä 1-65535")
if loki not in ("debug", "info", "warn", "error"):
    virheet.append(f"loki ei ole sallittu: {loki!r}")
if virheet:
    raise SystemExit("konfiguraatiovirhe: " + "; ".join(virheet))
print("käynnistys ok")
