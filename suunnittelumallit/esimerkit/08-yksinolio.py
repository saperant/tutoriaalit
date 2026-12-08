"""Yksinäisolio Pythonissa: moduulitason olio jaetaan kaikille."""


class Asetukset:
    def __init__(self) -> None:
        self.arvo = 0


asetukset = Asetukset()


def muuta() -> None:
    asetukset.arvo += 1


muuta()
muuta()
print(f"arvo kahden muutoksen jälkeen: {asetukset.arvo}")
