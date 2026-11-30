"""Tehdas: oikea olio luodaan avaimen perusteella, ei if-ketjulla."""
from collections.abc import Callable


class Raportti:
    def __init__(self, otsikko: str) -> None:
        self.otsikko = otsikko

    def muotoile(self, rivit: list[str]) -> str:
        raise NotImplementedError


class TekstiRaportti(Raportti):
    def muotoile(self, rivit: list[str]) -> str:
        return self.otsikko + "\n" + "\n".join(rivit)


class CsvRaportti(Raportti):
    def muotoile(self, rivit: list[str]) -> str:
        return self.otsikko + "\n" + "\n".join(
            rivi.replace(";", ",") for rivi in rivit
        )


REKISTERI: dict[str, Callable[[str], Raportti]] = {
    "teksti": TekstiRaportti,
    "csv": CsvRaportti,
}


def luo_raportti(muoto: str, otsikko: str) -> Raportti:
    return REKISTERI[muoto](otsikko)


raportti = luo_raportti("csv", "Myynti")
print(raportti.muotoile(["tuote; hinta", "kirja; 20"]))
