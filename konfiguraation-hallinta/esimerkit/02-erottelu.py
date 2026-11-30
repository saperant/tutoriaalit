"""Mikä on koodia, mikä konfiguraatiota, mikä salaisuutta."""
import os

SOVELLUS = "kauppa"
VERSIO = "1.2.0"

KONFIGURAATIO = {
    "portti": int(os.environ.get("KONFIG_PORTTI", "8080")),
    "viestijono": os.environ.get("KONFIG_JONO", "tapahtumat"),
}


def nayta() -> None:
    print(f"sovellus (koodi): {SOVELLUS} {VERSIO}")
    for avain, arvo in KONFIGURAATIO.items():
        print(f"konfiguraatio {avain}: {arvo}")
    print(f"salaisuus asetettu: {'KONFIG_SALAINEN' in os.environ}")


nayta()
