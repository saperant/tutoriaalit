"""Bridge: abstraktio ja toteutus erotetaan ja yhdistetään rajapinnalla."""
from abc import ABC, abstractmethod


class Laite(ABC):
    @abstractmethod
    def kaynnista(self) -> str: ...


class Tietokone(Laite):
    def kaynnista(self) -> str:
        return "PC käynnistyy"


class Puhelin(Laite):
    def kaynnista(self) -> str:
        return "puhelin käynnistyy"


class Kaukosadin:
    def __init__(self, laite: Laite) -> None:
        self.laite = laite

    def kayta(self) -> str:
        return f"kaukosäädin: {self.laite.kaynnista()}"


print(Kaukosadin(Tietokone()).kayta())
print(Kaukosadin(Puhelin()).kayta())
