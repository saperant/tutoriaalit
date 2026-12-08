"""Raha: Decimal liukuluvun sijaan; valuutta koodilla tai merkillä."""
from decimal import ROUND_HALF_UP, Decimal

hinta = Decimal("20.00")
alv = Decimal("0.255")
kokonaishinta = (hinta * (1 + alv)).quantize(Decimal("0.01"), ROUND_HALF_UP)
print(f"verollinen hinta: {kokonaishinta} EUR")
print(f"liukuluvun virhe: {0.1 + 0.2:.17f}")
