"""Ympäristö valitaan konfiguraatiosta; oletus on kehitys."""
import os

YMPARISTOT = ("kehitys", "testi", "tuotanto")


def ymparisto() -> str:
    nimi = os.environ.get("KONFIG_YMPARISTO", "kehitys")
    return nimi if nimi in YMPARISTOT else "kehitys"


def ominaisuus_kaytossa(nimi: str) -> bool:
    if ymparisto() != "tuotanto":
        return True
    return os.environ.get(f"LIPPU_{nimi}") == "1"


print(f"ympäristö: {ymparisto()}")
print(f"uusi_haku käytössä: {ominaisuus_kaytossa('UUSI_HAKU')}")
