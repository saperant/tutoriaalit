"""Päättely tietämyskannasta: eteenpäin ketjutus ja seuraaminen."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "kirjasto"))
from logiikka import Saanto, ketjuta, lauseke, seuraa, tasan  # noqa: E402


def saanto(seuraus: str, *ehdot: str) -> Saanto:
    return Saanto(frozenset(ehdot), seuraus)


# @alku vianhaku
# Kotiverkon vianhaku Hornin lausekkeina: seuraus on tosi, jos ehdot ovat.
SAANNOT = [
    saanto("linkki", "virta", "kaapeli"),
    saanto("ip_osoite", "linkki", "dhcp_vastaa"),
    saanto("yhdyskaytava", "ip_osoite", "reititin_vastaa"),
    saanto("nimipalvelu", "yhdyskaytava", "dns_vastaa"),
    saanto("verkko_toimii", "yhdyskaytava", "nimipalvelu"),
]
havainnot = ["virta", "kaapeli", "dhcp_vastaa", "reititin_vastaa"]

for atomi, peruste in ketjuta(SAANNOT, havainnot):
    if peruste is None:
        print(f"{atomi:16s} havainto")
    else:
        print(f"{atomi:16s} koska {' ja '.join(sorted(peruste.ehdot))}")
johdettu = {atomi for atomi, _ in ketjuta(SAANNOT, havainnot)}
print("verkko toimii:", "verkko_toimii" in johdettu)
# @loppu vianhaku

# @alku miinat
# Miinaharava: ylärivin ruudut a, b ja c ovat avaamatta, ja niiden alla
# näkyvät numerot 1, 2 ja 1. Numero kertoo viereisten miinojen määrän.
kanta = (tasan(1, ["miina_a", "miina_b"])
         + tasan(2, ["miina_a", "miina_b", "miina_c"])
         + tasan(1, ["miina_b", "miina_c"]))
print(f"tietämyskannassa {len(kanta)} lauseketta")
for ruutu in "abc":
    if seuraa(kanta, f"miina_{ruutu}"):
        print(f"ruutu {ruutu}: varmasti miina")
    elif seuraa(kanta, f"-miina_{ruutu}"):
        print(f"ruutu {ruutu}: varmasti turvallinen")
    else:
        print(f"ruutu {ruutu}: ei voi päätellä")
# @loppu miinat

# @alku avoin
# Pelkkä vasen numero ei riitä: kumpikin vaihtoehto on mahdollinen.
vajaa = tasan(1, ["miina_a", "miina_b"])
print("vain vasen numero:",
      "miina" if seuraa(vajaa, "miina_a") else
      "turvallinen" if seuraa(vajaa, "-miina_a") else "ei voi päätellä")
# Ristiriitaisesta kannasta seuraa mitä tahansa.
rikki = [*vajaa, lauseke("miina_a"), lauseke("miina_b")]
print("ristiriitainen kanta:", seuraa(rikki, "kuu_on_juustoa"))
# @loppu avoin
