"""Composite: yksittäinen olio ja kooste käsitellään samalla tavalla."""
from abc import ABC, abstractmethod


class Solmu(ABC):
    @abstractmethod
    def koko(self) -> int: ...


class Tiedosto(Solmu):
    def __init__(self, nimi: str, tavut: int) -> None:
        self.nimi = nimi
        self.tavut = tavut

    def koko(self) -> int:
        return self.tavut


class Hakemisto(Solmu):
    def __init__(self, nimi: str) -> None:
        self.nimi = nimi
        self.lapset: list[Solmu] = []

    def lisaa(self, s: Solmu) -> None:
        self.lapset.append(s)

    def koko(self) -> int:
        return sum(l.koko() for l in self.lapset)


juuri = Hakemisto("projekti")
src = Hakemisto("src")
src.lisaa(Tiedosto("main.py", 100))
src.lisaa(Tiedosto("util.py", 50))
juuri.lisaa(src)
juuri.lisaa(Tiedosto("README.md", 10))
print(f"src: {src.koko()} tavua")
print(f"projekti: {juuri.koko()} tavua")
