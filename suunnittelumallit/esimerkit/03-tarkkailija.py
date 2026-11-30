"""Tarkkailija: olio ilmoittaa muutoksista rekisteröidyille."""
from collections.abc import Callable


class Lampomittari:
    def __init__(self) -> None:
        self._kuuntelijat: list[Callable[[float], None]] = []

    def lisaa(self, kuuntelija: Callable[[float], None]) -> None:
        self._kuuntelijat.append(kuuntelija)

    def aseta(self, lampotila: float) -> None:
        for kuuntelija in self._kuuntelijat:
            kuuntelija(lampotila)


def loki(lampotila: float) -> None:
    print(f"loki: lämpötila {lampotila:.1f} °C")


def hälytys(lampotila: float) -> None:
    if lampotila > 30:
        print(f"HÄLYTYS: {lampotila:.1f} °C ylitetty")


mittari = Lampomittari()
mittari.lisaa(loki)
mittari.lisaa(hälytys)
mittari.aseta(21.5)
mittari.aseta(35.0)
