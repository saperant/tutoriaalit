"""State: olion käytös vaihtuu tilan mukaan ilman if-ketjuja."""
from abc import ABC, abstractmethod


class Tila(ABC):
    @abstractmethod
    def julkaise(self, d: "Dokumentti") -> None: ...


class Luonnos(Tila):
    def julkaise(self, d: "Dokumentti") -> None:
        d.tila = Tarkistuksessa()


class Tarkistuksessa(Tila):
    def julkaise(self, d: "Dokumentti") -> None:
        d.tila = Julkaistu()


class Julkaistu(Tila):
    def julkaise(self, d: "Dokumentti") -> None:
        raise RuntimeError("dokumentti on jo julkaistu")


class Dokumentti:
    def __init__(self) -> None:
        self.tila: Tila = Luonnos()

    def julkaise(self) -> None:
        self.tila.julkaise(self)


d = Dokumentti()
d.julkaise()
d.julkaise()
print(type(d.tila).__name__)
try:
    d.julkaise()
except RuntimeError as e:
    print(f"virhe: {e}")
