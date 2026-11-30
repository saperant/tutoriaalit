"""Dekorattori: toiminnallisuus kääritään funktion ympärille."""
from collections.abc import Callable
from functools import wraps


def laske_kutsut(f: Callable[..., str]) -> Callable[..., str]:
    kutsut = 0

    @wraps(f)
    def kaare(*args: object, **kwargs: object) -> str:
        nonlocal kutsut
        kutsut += 1
        return f"{f(*args, **kwargs)} (kutsu {kutsut})"

    return kaare


@laske_kutsut
def tervehdi(nimi: str) -> str:
    return f"Hei, {nimi}!"


print(tervehdi("Aino"))
print(tervehdi("Eino"))
