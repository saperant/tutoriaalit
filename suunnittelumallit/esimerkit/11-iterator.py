"""Iterator: kokoelman voi käydä läpi tuntematta sen rakennetta."""
from collections.abc import Iterator


class Viikko:
    def __init__(self) -> None:
        self.paivat = ["ma", "ti", "ke", "to", "pe", "la", "su"]

    def __iter__(self) -> Iterator[str]:
        for p in self.paivat:
            if p not in ("la", "su"):
                yield p


class Lukualue:
    def __init__(self, alku: int, loppu: int) -> None:
        self.alku = alku
        self.loppu = loppu

    def __iter__(self) -> Iterator[int]:
        return (x for x in range(self.alku, self.loppu + 1))


for p in Viikko():
    print(p, end=" ")
print()
print(list(Lukualue(1, 5)))
for x in Lukualue(10, 12):
    print(x * x, end=" ")
print()
