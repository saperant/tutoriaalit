"""Piilo-Markov-malli: laakerin kunto tärinämittauksista."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "kirjasto"))
from bayes import suodata  # noqa: E402

# @alku malli
TILAT = ("ehjä", "kulunut", "viallinen")
ALKU = [1.0, 0.0, 0.0]
# Kuluminen etenee yhteen suuntaan: P(seuraava | nykyinen).
SIIRTYMA = [[0.95, 0.05, 0.00],
            [0.00, 0.90, 0.10],
            [0.00, 0.00, 1.00]]
# P(tärinä | tila): sarakkeet matala, koholla, korkea.
HAVAINTO = [[0.80, 0.18, 0.02],
            [0.30, 0.50, 0.20],
            [0.05, 0.25, 0.70]]
TARINA = ("matala", "koholla", "korkea")
MITTAUKSET = [0, 0, 1, 0, 1, 1, 0, 1, 2, 1, 2, 2]
# @loppu malli

# @alku ajo
if __name__ == "__main__":
    print(f"{'päivä':>5s} {'tärinä':8s} "
          + " ".join(f"{t:>10s}" for t in TILAT))
    for paiva, (h, usko) in enumerate(
            zip(MITTAUKSET, suodata(ALKU, SIIRTYMA, HAVAINTO, MITTAUKSET),
                strict=True), 1):
        print(f"{paiva:5d} {TARINA[h]:8s} "
              + " ".join(f"{p:10.3f}" for p in usko))
# @loppu ajo
