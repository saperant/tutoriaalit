"""Strategia: vaihtuva toimintatapa valitaan ajonaikaisesti."""
from typing import Protocol


class Maksutapa(Protocol):
    def maksa(self, summa: float) -> str: ...


class Korttimaksu:
    def maksa(self, summa: float) -> str:
        return f"Kortti veloitti {summa:.2f} EUR"


class Verkkopankki:
    def maksa(self, summa: float) -> str:
        return f"Verkkopankki siirsi {summa:.2f} EUR"


def kassa(maksutapa: Maksutapa, summa: float) -> str:
    return maksutapa.maksa(summa)


print(kassa(Korttimaksu(), 42.50))
print(kassa(Verkkopankki(), 42.50))
