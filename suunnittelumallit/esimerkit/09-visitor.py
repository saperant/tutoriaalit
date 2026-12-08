"""Visitor: uusi toiminto oliopuuhun ilman luokkien muuttamista."""
from abc import ABC, abstractmethod
from typing import Protocol, TypeVar

T_co = TypeVar("T_co", covariant=True)


class Lauseke(ABC):
    @abstractmethod
    def accept(self, v: "Vieraileva[T_co]") -> T_co: ...


class Vakio(Lauseke):
    def __init__(self, arvo: float) -> None:
        self.arvo = arvo

    def accept(self, v: "Vieraileva[T_co]") -> T_co:
        return v.vakio(self)


class Summa(Lauseke):
    def __init__(self, vasen: Lauseke, oikea: Lauseke) -> None:
        self.vasen = vasen
        self.oikea = oikea

    def accept(self, v: "Vieraileva[T_co]") -> T_co:
        return v.summa(self)


class Vieraileva(Protocol[T_co]):
    def vakio(self, l: Vakio) -> T_co: ...

    def summa(self, l: Summa) -> T_co: ...


class Laskija:
    def vakio(self, l: Vakio) -> float:
        return l.arvo

    def summa(self, l: Summa) -> float:
        return l.vasen.accept(self) + l.oikea.accept(self)


class Tulostaja:
    def vakio(self, l: Vakio) -> str:
        return f"{l.arvo:g}"

    def summa(self, l: Summa) -> str:
        vasen = l.vasen.accept(self)
        return f"({vasen} + {l.oikea.accept(self)})"


puu = Summa(Vakio(2), Summa(Vakio(3), Vakio(4)))
print(puu.accept(Laskija()))
print(puu.accept(Tulostaja()))
