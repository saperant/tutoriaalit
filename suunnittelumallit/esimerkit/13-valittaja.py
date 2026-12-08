"""Mediator: oliot eivät tunne toisiaan, vaan välittäjän kautta."""


class Keskustelu:
    """Välittäjä: tuntee osallistujat ja jakaa viestit heille."""

    def __init__(self) -> None:
        self.osallistujat: list[str] = []

    def liity(self, nimi: str) -> None:
        self.osallistujat.append(nimi)

    def laheta(self, viesti: str, lahettaja: str) -> None:
        for nimi in self.osallistujat:
            if nimi != lahettaja:
                print(f"{nimi} sai: {lahettaja}: {viesti}")


huone = Keskustelu()
huone.liity("Aino")
huone.liity("Eino")
huone.laheta("hei kaikki", "Aino")
huone.laheta("moi", "Eino")
