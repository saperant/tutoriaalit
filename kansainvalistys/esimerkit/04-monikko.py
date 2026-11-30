"""Monikko: yhden ja monta erottava sääntö on kielikohtaista."""
from collections.abc import Callable


def fi_monikko(maara: int, substantiivi: str) -> str:
    if maara == 1:
        return f"{maara} {substantiivi}"
    return f"{maara} {substantiivi}a"


def en_monikko(maara: int, substantiivi: str) -> str:
    if maara == 1:
        return f"{maara} {substantiivi}"
    return f"{maara} {substantiivi}s"


SAANNOT: dict[str, Callable[[int, str], str]] = {
    "fi": fi_monikko,
    "en": en_monikko,
}


def muotoile(kieli: str, maara: int, substantiivi: str) -> str:
    saanto = SAANNOT.get(kieli, SAANNOT["en"])
    return saanto(maara, substantiivi)


for kieli, sana in (("fi", "auto"), ("en", "car")):
    for maara in (1, 3):
        print(muotoile(kieli, maara, sana))
