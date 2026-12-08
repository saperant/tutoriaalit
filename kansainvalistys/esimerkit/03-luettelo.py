"""Viestiluettelo: käännökset avaimen takana, parametrit erikseen."""

VIESTIT: dict[str, dict[str, str]] = {
    "fi": {
        "tervehdys": "Hei, {nimi}!",
        "tulosteita": "{maara} tulosta",
    },
    "en": {
        "tervehdys": "Hello, {nimi}!",
        "tulosteita": "{maara} results",
    },
    "sv": {
        "tervehdys": "Hej, {nimi}!",
        "tulosteita": "{maara} resultat",
    },
}


def kaanna(kieli: str, avain: str, **parametrit: object) -> str:
    luettelo = VIESTIT.get(kieli) or VIESTIT["en"]
    muotti = luettelo.get(avain) or VIESTIT["en"][avain]
    return muotti.format(**parametrit)


print(kaanna("fi", "tervehdys", nimi="Aino"))
print(kaanna("sv", "tervehdys", nimi="Aino"))
print(kaanna("de", "tervehdys", nimi="Aino"))
print(kaanna("fi", "tulosteita", maara=3))
