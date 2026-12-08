"""Komento: toiminto on olio, joten sen voi suorittaa ja perua."""
from abc import ABC, abstractmethod


class Komento(ABC):
    @abstractmethod
    def suorita(self) -> None: ...

    @abstractmethod
    def peru(self) -> None: ...


class Editori:
    def __init__(self) -> None:
        self.teksti = ""


class Lisaa(Komento):
    def __init__(self, editori: Editori, teksti: str) -> None:
        self.editori = editori
        self.teksti = teksti

    def suorita(self) -> None:
        self.editori.teksti += self.teksti

    def peru(self) -> None:
        self.editori.teksti = self.editori.teksti[: -len(self.teksti)]


class Poista(Komento):
    def __init__(self, editori: Editori, maara: int) -> None:
        self.editori = editori
        self.maara = maara
        self.poistettu = ""

    def suorita(self) -> None:
        self.poistettu = self.editori.teksti[-self.maara :]
        self.editori.teksti = self.editori.teksti[: -self.maara]

    def peru(self) -> None:
        self.editori.teksti += self.poistettu


editori = Editori()
historia: list[Komento] = []


def suorita(komento: Komento) -> None:
    komento.suorita()
    historia.append(komento)


suorita(Lisaa(editori, "Hei "))
suorita(Lisaa(editori, "maailma"))
suorita(Poista(editori, 6))
print(editori.teksti)
if historia:
    historia.pop().peru()
print(editori.teksti)
