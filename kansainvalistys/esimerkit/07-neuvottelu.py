"""Kielineuvottelu: Accept-Language -otsake ja sen q-arvot."""


def jasenna(otsake: str) -> list[tuple[float, str]]:
    tulokset: list[tuple[float, str]] = []
    for osa in otsake.split(","):
        kieli, _, parametri = osa.strip().partition(";")
        q = 1.0
        if parametri.startswith("q="):
            q = float(parametri[2:])
        tulokset.append((q, kieli.strip()))
    return sorted(tulokset, key=lambda x: x[0], reverse=True)


def valitse(otsake: str, saatavilla: list[str]) -> str:
    for _, kieli in jasenna(otsake):
        if kieli in saatavilla:
            return kieli
        perus = kieli.split("-")[0]
        if perus in saatavilla:
            return perus
    return saatavilla[0]


print(jasenna("fi-FI,fi;q=0.9,en;q=0.8,sv;q=0.5"))
print(valitse("sv-SE,sv;q=0.9,en;q=0.8", ["en", "fi", "sv"]))
print(valitse("fr-CA,fr;q=0.9", ["en", "fi"]))
