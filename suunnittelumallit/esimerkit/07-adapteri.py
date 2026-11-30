"""Adapteri: vanha rajapinta yhdenmukaistetaan uuden mukaiseksi."""


class VanhaMaksu:
    def maksa_vanha(self, eurot: int, sentit: int) -> str:
        return f"vanha rajapinta: {eurot}.{sentit:02d}"


class MaksuAdapteri:
    def __init__(self, vanha: VanhaMaksu) -> None:
        self._vanha = vanha

    def maksa(self, summa: float) -> str:
        eurot = int(summa)
        sentit = round((summa - eurot) * 100)
        return self._vanha.maksa_vanha(eurot, sentit)


print(MaksuAdapteri(VanhaMaksu()).maksa(9.90))
