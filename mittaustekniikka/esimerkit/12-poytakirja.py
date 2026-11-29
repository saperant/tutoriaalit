"""Mittauspöytäkirja: data ja sen taustatiedot tallennetaan niin, että
tulos voidaan laskea uudelleen pelkistä tiedostoista."""

import csv
import json
import tempfile
from datetime import UTC, datetime, timedelta
from pathlib import Path

import numpy as np
from epavarmuus import ilmoita


# @alku tallenna
def tallenna(hakemisto: Path) -> None:
    """Kirjoittaa lukemat CSV-tiedostoon ja taustatiedot JSON-tiedostoon."""
    rng = np.random.default_rng(21)
    alku = datetime(2026, 11, 2, 8, 0, 0, tzinfo=UTC)
    with (hakemisto / "mittaus.csv").open("w", newline="") as tiedosto:
        kirjoittaja = csv.writer(tiedosto)
        kirjoittaja.writerow(["aika_utc", "lampotila_c"])
        for i in range(10):
            hetki = alku + timedelta(seconds=2 * i)
            arvo = 150.03 + rng.normal(0.0, 0.04)
            kirjoittaja.writerow([hetki.isoformat(), f"{arvo:.3f}"])
    tiedot = {
        "kohde": "uuni 3, keskipiste",
        "suure": "lämpötila",
        "yksikko": "°C",
        "anturi": "Pt100, luokka A, nelijohdin, sarjanumero 4711",
        "mittalaite": "6,5 numeron yleismittari, alue 1 V",
        "kalibroitu": "2026-03-14",
        "ymparisto": {"lampotila_c": 22.5, "kosteus_prosenttia": 35},
        "u_tyyppi_b": 0.29,
        "ohjelma": "12-poytakirja.py",
    }
    (hakemisto / "mittaus.json").write_text(
        json.dumps(tiedot, ensure_ascii=False, indent=2), "utf-8")
# @loppu tallenna


# @alku laske
def laske(hakemisto: Path) -> str:
    """Lukee tiedostot ja muodostaa tuloksen epävarmuuksineen."""
    tiedot = json.loads((hakemisto / "mittaus.json").read_text("utf-8"))
    with (hakemisto / "mittaus.csv").open(newline="") as tiedosto:
        rivit = list(csv.DictReader(tiedosto))
    arvot = np.array([float(r["lampotila_c"]) for r in rivit])
    kesto = (datetime.fromisoformat(rivit[-1]["aika_utc"])
             - datetime.fromisoformat(rivit[0]["aika_utc"]))
    u_a = arvot.std(ddof=1) / np.sqrt(arvot.size)
    u_c = float(np.hypot(u_a, tiedot["u_tyyppi_b"]))
    return (f"{tiedot['kohde']}: {tiedot['suure']} = "
            f"{ilmoita(float(arvot.mean()), 2 * u_c, tiedot['yksikko'])}"
            f" (k = 2), {arvot.size} lukemaa, {kesto.seconds} s")
# @loppu laske


with tempfile.TemporaryDirectory() as nimi:
    tallenna(Path(nimi))
    alku = (Path(nimi) / "mittaus.csv").read_text().splitlines()[:3]
    print("\n".join(alku))
    print("...")
    print(laske(Path(nimi)))
