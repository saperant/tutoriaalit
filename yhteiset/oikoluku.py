"""Oikolukee Markdown-tiedostojen proosan Voikolla.

Käyttö:
    oikoluku.py [POLKU...]            tarkista (oletus: nykyinen hakemisto)
    oikoluku.py --hyvaksy [POLKU...]  lisää jäljelle jääneet sanat sanalistaan
    oikoluku.py --karsi               poista sanalistasta käyttämättömät sanat

Tarkistettavia ovat versionhallinnassa olevat .md-tiedostot. Hakemiston
esimerkit/ tiedostot ohitetaan, koska ne ovat testiaineistoa tai
työkalujen tuottamia. Tekstistä tarkistetaan vain proosa: koodilohkot,
rivikoodi, kaavat, linkkien kohteet, attribuutit ja HTML jätetään pois.
Koodilohkon kuvateksti (otsikko="...") tarkistetaan.

Sana hyväksytään, jos Voikko tuntee sen tai se on sanalistassa
oikoluku-sanat.txt. Sanalistassa ovat erikoisalan termit, erisnimet ja
vieraskieliset sanat, joita Voikko ei tunne. Lyhenteet (ISOIN
KIRJAIMIN), tunnisteet (CamelCase, alaviiva, numeroita) ja yksittäiset
kirjaimet ohitetaan. Yhdysmerkillisen sanan osat tarkistetaan erikseen,
ja kaksoispisteellä tai heittomerkillä taivutetusta sanasta (gdb:n,
Rayleigh'n) tarkistetaan vain vartalo.

Työnkulku: aja tarkistus, korjaa kirjoitusvirheet ja lisää oikeat sanat
sanalistaan valitsimella --hyvaksy. Epävarmoissa tapauksissa ratkaisee
Kielitoimiston sanakirja (kielitoimistonsanakirja.fi).

Paluuarvo on 0, jos tuntemattomia sanoja ei ole, muuten 1.
"""

import argparse
import collections
import os
import pathlib
import re
import subprocess
import sys

SANALISTA = pathlib.Path(__file__).with_name("oikoluku-sanat.txt")
ASENNUSOHJE = "sudo apt install python3-libvoikko voikko-fi"

# Rivinvaihdot säilytetään, jotta rivinumerot pitävät paikkansa.
ETUMATERIAALI = re.compile(r"\A---\n.*?\n(---|\.\.\.)\n", re.DOTALL)
KOODILOHKO = re.compile(
    r"^[ \t]*(`{3,}|~{3,})([^\n]*)\n.*?^[ \t]*\1[`~]*[ \t]*$",
    re.DOTALL | re.MULTILINE)
KUVATEKSTI = re.compile(r'otsikko="([^"]*)"')
NAYTTOKAAVA = re.compile(r"\$\$.+?\$\$", re.DOTALL)
RIVIKOODI = re.compile(r"(`+)((?:[^`\n]|\n(?!\n))+?)\1(?!`)")
RIVIKAAVA = re.compile(
    r"(?<![\\\w$])\$(?!\s)((?:[^$\n]|\n(?!\n))+?)(?<!\s)\$(?!\d)")
VIITEMAARITYS = re.compile(r"^\s*\[[^\]]+\]:\s.*$", re.MULTILINE)

# Rivikohtainen siivous. Merkki § on poistetun koodin tai kaavan paikalla.
PAATE_KOODIN_PERASSA = re.compile(r"§[:'’]?[a-zåäö]*")
PAATE_MERKIN_PERASSA = re.compile(r"(?<=[\d+#%°)])[:'’][a-zåäö]+")
LINKIN_KOHDE = re.compile(r"\]\([^)\s]*(\s+\"[^\"]*\")?\)")
VIITELINKKI = re.compile(r"\]\[[^\]]*\]")
URL = re.compile(r"(https?|ftp|file)://\S+|www\.\S+")
ATTRIBUUTIT = re.compile(r"\{[^{}\n]*\}")
HTML = re.compile(r"<[^>\n]+>")
TIEDOSTONIMI = re.compile(
    r"\S*[/\\]\S*\.\w+|\S+\.(md|py|c|h|cpp|rs|go|js|ts|toml|yml|yaml|json"
    r"|txt|sh|mk|tex|lua|pdf|html|css|vhd|sv|v|tcl|kt|java)\b")
KOROSTUS = re.compile(r"\*+")

SANA = re.compile(r"\w(?:\w|['’:\-](?=\w))*")
TAIVUTUSRAJA = re.compile(r"[:'’]")


def _tyhjenna(osuma: re.Match[str]) -> str:
    """Korvaa osuman välilyönneillä, rivinvaihdot säilyttäen."""
    return re.sub(r"[^\n]", " ", osuma.group(0))


def _merkitse(osuma: re.Match[str]) -> str:
    """Kuten _tyhjenna, mutta viimeiseksi merkiksi tulee §."""
    return _tyhjenna(osuma)[:-1] + "§"


def _koodilohko(osuma: re.Match[str]) -> str:
    """Jättää koodilohkosta jäljelle vain kuvatekstin."""
    kuvateksti = KUVATEKSTI.search(osuma.group(2))
    alku = kuvateksti.group(1) if kuvateksti else ""
    return alku + "\n" * osuma.group(0).count("\n")


def proosarivit(teksti: str) -> list[tuple[int, str]]:
    """Palauttaa Markdownin proosan (rivinumero, rivi) -pareina."""
    teksti = ETUMATERIAALI.sub(_tyhjenna, teksti)
    teksti = KOODILOHKO.sub(_koodilohko, teksti)
    teksti = NAYTTOKAAVA.sub(_merkitse, teksti)
    teksti = RIVIKOODI.sub(_merkitse, teksti)
    teksti = RIVIKAAVA.sub(_merkitse, teksti)
    teksti = VIITEMAARITYS.sub(_tyhjenna, teksti)
    rivit = []
    for nro, rivi in enumerate(teksti.split("\n"), 1):
        rivi = PAATE_KOODIN_PERASSA.sub(" ", rivi)
        rivi = PAATE_MERKIN_PERASSA.sub(" ", rivi)
        rivi = LINKIN_KOHDE.sub("] ", rivi)
        rivi = VIITELINKKI.sub("] ", rivi)
        rivi = URL.sub(" ", rivi)
        rivi = ATTRIBUUTIT.sub(" ", rivi)
        rivi = HTML.sub(" ", rivi)
        rivi = TIEDOSTONIMI.sub(" ", rivi)
        rivi = KOROSTUS.sub("", rivi)
        if rivi.strip():
            rivit.append((nro, rivi))
    return rivit


def ohitettava(sana: str) -> bool:
    """Lyhenteet, tunnisteet ja yksittäiset kirjaimet jätetään väliin."""
    if len(sana) <= 1 or any(m.isdigit() or m == "_" for m in sana):
        return True
    if sana.isupper() or sum(1 for m in sana if m.isupper()) >= 2:
        return True
    return re.search(r"[a-zåäö][A-ZÅÄÖ]", sana) is not None


class Oikolukija:
    """Voikko ja projektin sanalista yhdessä."""

    def __init__(self, sanalista: set[str]) -> None:
        import libvoikko
        self._voikko = libvoikko.Voikko("fi")
        self._sanalista = sanalista
        self._tunnetut: dict[str, bool] = {}
        self._ehdotukset: dict[str, list[str]] = {}
        self.kaytetyt: set[str] = set()

    def _voikko_tuntee(self, sana: str) -> bool:
        if sana not in self._tunnetut:
            self._tunnetut[sana] = (self._voikko.spell(sana)
                                    or self._voikko.spell(sana.lower()))
        return self._tunnetut[sana]

    def _listalla(self, sana: str) -> bool:
        for muoto in (sana, sana.lower()):
            if muoto in self._sanalista:
                self.kaytetyt.add(muoto)
                return True
        return False

    def tuntemattomat(self, sana: str) -> list[str]:
        """Palauttaa sanan tuntemattomat osat (tyhjä, jos sana kelpaa)."""
        sana = sana.replace("’", "'")
        if self._voikko_tuntee(sana):
            return []
        huonot = []
        for osa in sana.split("-"):
            vartalo = TAIVUTUSRAJA.split(osa)[0]
            for muoto in dict.fromkeys((osa, vartalo)):
                if (ohitettava(muoto) or self._voikko_tuntee(muoto)
                        or self._listalla(muoto)):
                    break
            else:
                huonot.append(vartalo)
        return huonot

    def ehdotukset(self, sana: str) -> list[str]:
        if sana not in self._ehdotukset:
            self._ehdotukset[sana] = list(self._voikko.suggest(sana))[:3]
        return self._ehdotukset[sana]


def lue_sanalista() -> tuple[list[str], set[str]]:
    """Palauttaa sanalistan kommenttirivit ja sanat."""
    kommentit, sanat = [], set()
    if SANALISTA.exists():
        for rivi in SANALISTA.read_text(encoding="utf-8").splitlines():
            if rivi.startswith("#"):
                kommentit.append(rivi)
            elif rivi.strip():
                sanat.add(rivi.strip())
    return kommentit, sanat


def kirjoita_sanalista(kommentit: list[str], sanat: set[str]) -> None:
    # Isolla alkava muoto on turha, jos sama sana on listalla pienellä.
    sanat = {s for s in sanat if s == s.lower() or s.lower() not in sanat}
    jarjestetyt = sorted(sanat, key=lambda s: (s.lower(), s))
    SANALISTA.write_text("\n".join(kommentit + jarjestetyt) + "\n",
                         encoding="utf-8")


def markdown_tiedostot(polut: list[str]) -> list[str]:
    tulos = subprocess.run(["git", "ls-files", "--", *polut],
                           capture_output=True, text=True, check=True)
    return [t for t in tulos.stdout.splitlines()
            if t.endswith(".md") and "/esimerkit/" not in f"/{t}"]


def main() -> int:
    jasennin = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    jasennin.add_argument("polut", nargs="*", metavar="POLKU")
    jasennin.add_argument("--hyvaksy", action="store_true",
                          help="lisää tuntemattomat sanat sanalistaan")
    jasennin.add_argument("--karsi", action="store_true",
                          help="poista sanalistasta käyttämättömät sanat")
    valinnat = jasennin.parse_args()
    if valinnat.karsi and valinnat.polut:
        jasennin.error("--karsi käy läpi koko repositorion; älä anna polkua")

    kommentit, sanalista = lue_sanalista()
    try:
        lukija = Oikolukija(sanalista)
    except (ImportError, OSError) as virhe:
        print(f"Voikkoa ei löydy ({virhe}). Asenna: {ASENNUSOHJE}",
              file=sys.stderr)
        return 2

    if valinnat.karsi:
        # Sana on käyttämätön vasta, kun sitä ei ole missään tiedostossa.
        os.chdir(SANALISTA.parent.parent)
    try:
        tiedostot = markdown_tiedostot(valinnat.polut)
    except subprocess.CalledProcessError:
        print("Oikoluku on ajettava git-repositoriossa.", file=sys.stderr)
        return 2

    loydot: list[tuple[str, int, str]] = []
    sanoja = 0
    for tiedosto in tiedostot:
        teksti = pathlib.Path(tiedosto).read_text(encoding="utf-8")
        for nro, rivi in proosarivit(teksti):
            for osuma in SANA.finditer(rivi):
                sanoja += 1
                for huono in lukija.tuntemattomat(osuma.group(0)):
                    loydot.append((tiedosto, nro, huono))
    eri_sanat = {sana for _, _, sana in loydot}

    if valinnat.karsi:
        turhat = sanalista - lukija.kaytetyt
        kirjoita_sanalista(kommentit, sanalista - turhat)
        print(f"Sanalistasta poistettiin {len(turhat)} käyttämätöntä sanaa.")
    if valinnat.hyvaksy:
        kirjoita_sanalista(kommentit, sanalista | eri_sanat)
        print(f"Sanalistaan lisättiin {len(eri_sanat)} sanaa "
              f"({SANALISTA.name}). Tarkista lisäykset: git diff.")
        return 0

    maarat = collections.Counter(sana for _, _, sana in loydot)
    for tiedosto, nro, sana in loydot:
        ehdotukset = ", ".join(lukija.ehdotukset(sana))
        vihje = f" (ehdotus: {ehdotukset})" if ehdotukset else ""
        print(f"{tiedosto}:{nro}: {sana}{vihje}")
    if loydot:
        print(f"VIRHE: {len(maarat)} tuntematonta sanaa "
              f"({len(loydot)} esiintymää). Korjaa kirjoitusvirheet ja "
              f"lisää oikeat sanat sanalistaan: oikoluku.py --hyvaksy")
        return 1
    print(f"OK: oikoluku, {len(tiedostot)} tiedostoa, {sanoja} sanaa.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
