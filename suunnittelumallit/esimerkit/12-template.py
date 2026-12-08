"""Template method: algoritmin runko on kiinteä, vaiheet vaihtelevat."""
from abc import ABC, abstractmethod


class Raportti(ABC):
    def luo(self, rivit: list[str]) -> str:
        return f"{self.otsikko()}\n" + "\n".join(rivit) + self.loppu()

    @abstractmethod
    def otsikko(self) -> str: ...

    def loppu(self) -> str:
        return ""


class MarkdownRaportti(Raportti):
    def otsikko(self) -> str:
        return "# Raportti"

    def loppu(self) -> str:
        return "\n---\nloppu"


class CsvRaportti(Raportti):
    def otsikko(self) -> str:
        return "sarake1,sarake2"


print(MarkdownRaportti().luo(["a", "b"]))
print(CsvRaportti().luo(["1,2"]))
