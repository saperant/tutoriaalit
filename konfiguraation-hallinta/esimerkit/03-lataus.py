"""Latausjärjestys: oletus < tiedosto < ympäristömuuttuja < argumentti."""
import json
import os
import sys
from pathlib import Path

OLETUKSET = {"portti": 8080, "isäntä": "localhost", "loki": "info"}


def muunna(avain: str, arvo: str) -> object:
    return int(arvo) if avain == "portti" else arvo


def lataa(argumentit: list[str]) -> dict[str, object]:
    konfig: dict[str, object] = dict(OLETUKSET)
    for arg in argumentit:
        if arg.endswith(".json"):
            polku = Path(arg)
            if not polku.is_absolute():
                polku = Path(__file__).parent / polku
            konfig.update(json.loads(polku.read_text("utf-8")))
    for avain in list(konfig):
        env = os.environ.get(f"KONFIG_{avain.upper()}")
        if env is not None:
            konfig[avain] = muunna(avain, env)
    for arg in argumentit:
        if not arg.endswith(".json"):
            avain, _, arvo = arg.partition("=")
            konfig[avain] = muunna(avain, arvo)
    return konfig


if __name__ == "__main__":
    for avain, arvo in lataa(sys.argv[1:]).items():
        print(f"{avain} = {arvo}")
