"""Memento: tilan voi palauttaa, kun sen kaappaa ensin olioon."""


class Tila:
    """Memento: sisältää tilan, mutta ei anna muokata sitä."""

    def __init__(self, teksti: str) -> None:
        self._teksti = teksti

    @property
    def teksti(self) -> str:
        return self._teksti


class Editori:
    def __init__(self) -> None:
        self.teksti = ""

    def kirjoita(self, teksti: str) -> None:
        self.teksti += teksti

    def tallenna(self) -> Tila:
        return Tila(self.teksti)

    def palauta(self, tila: Tila) -> None:
        self.teksti = tila.teksti


e = Editori()
e.kirjoita("Hei")
tila = e.tallenna()
e.kirjoita(" maailma!")
print(e.teksti)
e.palauta(tila)
print(e.teksti)
