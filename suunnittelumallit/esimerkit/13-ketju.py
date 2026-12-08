"""Chain of responsibility: pyyntö kulkee ketjussa, kunnes joku hoitaa."""
from abc import ABC, abstractmethod


class Kasittelija(ABC):
    def __init__(self) -> None:
        self.seuraava: Kasittelija | None = None

    def aseta_seuraava(self, k: "Kasittelija") -> None:
        self.seuraava = k

    @abstractmethod
    def voiko(self, taso: int) -> bool: ...

    def kasittele(self, taso: int) -> str:
        if self.voiko(taso):
            return f"{type(self).__name__} hoiti tason {taso}"
        if self.seuraava is not None:
            return self.seuraava.kasittele(taso)
        return "kukaan ei hoitanut pyyntöä"


class Tukipalvelu(Kasittelija):
    def voiko(self, taso: int) -> bool:
        return taso <= 1


class Paallystikko(Kasittelija):
    def voiko(self, taso: int) -> bool:
        return taso <= 2


class Kehitystiimi(Kasittelija):
    def voiko(self, taso: int) -> bool:
        return True


tuki = Tukipalvelu()
paallystikko = Paallystikko()
kehitys = Kehitystiimi()
tuki.aseta_seuraava(paallystikko)
paallystikko.aseta_seuraava(kehitys)

for taso in (1, 2, 3, 4):
    print(f"taso {taso} -> {tuki.kasittele(taso)}")
