"""Proxy: raskas olio luodaan vasta kun sitä oikeasti tarvitaan."""
from typing import Protocol


class RaporttiRajapinta(Protocol):
    def nayta(self) -> str: ...


class RaskasRaportti:
    def __init__(self) -> None:
        print("ladataan raportti (kallis)...")
        self.data = "raportin data"

    def nayta(self) -> str:
        return self.data


class RaporttiProxy:
    def __init__(self) -> None:
        self._raportti: RaskasRaportti | None = None

    def nayta(self) -> str:
        if self._raportti is None:
            self._raportti = RaskasRaportti()
        return self._raportti.nayta()


r: RaporttiRajapinta = RaporttiProxy()
print("proxy luotu, raporttia ei vielä ladattu")
print(r.nayta())
print(r.nayta())
