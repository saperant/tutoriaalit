"""Fasadi: alijärjestelmä yhden yksinkertaisen rajapinnan taakse."""


class Varasto:
    def tarkista(self, tuote: str) -> bool:
        return tuote == "kirja"


class Maksu:
    def maksa(self, summa: float) -> None:
        print(f"maksettu {summa:.2f} EUR")


class Ilmoitus:
    def laheta(self, viesti: str) -> None:
        print(viesti)


class TilausFasadi:
    def __init__(
        self, varasto: Varasto, maksu: Maksu, ilmoitus: Ilmoitus
    ) -> None:
        self._varasto = varasto
        self._maksu = maksu
        self._ilmoitus = ilmoitus

    def tilaa(self, tuote: str, summa: float) -> None:
        if self._varasto.tarkista(tuote):
            self._maksu.maksa(summa)
            self._ilmoitus.laheta(f"Tilaus vastaanotettu: {tuote}")
        else:
            self._ilmoitus.laheta(f"Tuote lopussa: {tuote}")


fasadi = TilausFasadi(Varasto(), Maksu(), Ilmoitus())
fasadi.tilaa("kirja", 20.00)
fasadi.tilaa("levy", 15.00)
