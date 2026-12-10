#!/usr/bin/env python3
"""Taitopuukartan verkkosivuston rakentaja.

Käyttö:  sivusto.py <repositorion juuri> <lähdehakemisto> <kohdehakemisto>

Lukee taitopuun (opintopolut/taitopuu.toml) ja kirjoittaa
kohdehakemistoon:

  index.html          roolinäkymä (GitHub Pages): ensin valitaan rooli,
                      sitten näytetään sen opintopolku ja materiaalit.
                      Kaikkien materiaalien luettelo on valmiina HTML:nä,
                      joten linkit toimivat ilman JavaScriptiä.
  kartta.html         koko taitopuu kartalla (asettelu lasketaan
                      selaimessa, asettelu.js)
  artefakti.html      roolinäkymä ilman HTML-runkoa (esikatselu)
  taitopuu.json       sivujen data: taidot, alueet, roolit, materiaalit
  teema.css, roolit.css, roolit.js, kartta.css, kartta.js, asettelu.js
  materiaalit/        tutoriaalien PDF:t ja esimerkkipaketit (zip), joissa
                      on mukana devcontainer-konfiguraatio
"""

from __future__ import annotations

import datetime
import html
import json
import re
import shutil
import sys
import tomllib
import zipfile
from pathlib import Path

import taitopuu as tp

ZIP_AIKA = (2026, 1, 1, 0, 0, 0)
RUNKO_ALKU = """<!doctype html>
<html lang="fi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
"""


def lukujen_otsikot(hakemisto: Path) -> list[str]:
    otsikot = []
    for md in sorted((hakemisto / "luvut").glob("*.md")):
        for rivi in md.read_text("utf-8").splitlines():
            if rivi.startswith("# "):
                # Pandocin attribuutit, esim. {.runko-johdanto}, pois.
                otsikot.append(re.sub(r"\s*\{[^}]*\}$", "",
                                      rivi[2:].strip()))
                break
    return otsikot


# Käännöstuotteet ja ladatut riippuvuudet eivät kuulu esimerkkipakettiin.
OHITETTAVAT = {"bin", "obj_dir", "target", "build", "dist", "node_modules",
               ".gradle", "compiled", "__pycache__", "test-results",
               ".pytest_cache", ".mypy_cache"}


def esimerkkipaketti(juuri: Path, tutoriaali: str, kohde: Path) -> bool:
    """Pakkaa tutoriaalin esimerkit ja devcontainer-konfiguraation."""
    esimerkit = juuri / tutoriaali / "esimerkit"
    konfiguraatio = juuri / ".devcontainer" / tutoriaali / "devcontainer.json"
    if not esimerkit.is_dir() or not konfiguraatio.exists():
        return False

    # Kontti käyttää samaa valmista kuvaa (image) kuin repositoriossa.
    # Dockerfile tulee mukaan, jotta kuvan voi rakentaa myös itse.
    asetukset = json.loads(konfiguraatio.read_text("utf-8"))
    asetukset.pop("workspaceFolder", None)

    juurikansio = f"{tutoriaali}-esimerkit"
    ohje = (f"# {tutoriaali}: esimerkit\n\n"
            "Tutoriaalin testatut esimerkkiohjelmat.\n\n"
            "## Käyttö kehityskontissa\n\n"
            "Avaa kansio Visual Studio Codessa ja valitse *Dev Containers: "
            "Reopen in Container*. Kontin kuva haetaan valmiina GitHubin "
            "konttirekisteristä (`image` tiedostossa "
            "`.devcontainer/devcontainer.json`). Kontissa on valmiina "
            "kääntäjät ja debuggeri, ja esimerkit käännetään "
            "automaattisesti.\n\n"
            "Kuvan voi rakentaa myös itse mukana tulevasta "
            "Dockerfilesta: korvaa kenttä `image` kentällä `build`, jonka "
            "`dockerfile` on `Dockerfile` ja `args` kohdan "
            "`customizations.tutoriaalit.args` arvo.\n\n"
            "## Käyttö ilman konttia\n\n"
            "Tarvittavat työkalut ja versiot on lueteltu tiedostossa "
            "`.devcontainer/devcontainer.json`. Jos kansiossa on "
            "Makefile, `make` rakentaa ja testaa esimerkit; muuten "
            "esimerkit ajetaan yksitellen tutoriaalin ohjeiden mukaan.\n\n"
            "Lisenssi: CC BY-SA 4.0.\n")

    kohde.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(kohde, "w", zipfile.ZIP_DEFLATED) as z:
        def lisaa(nimi: str, data: bytes):
            tieto = zipfile.ZipInfo(f"{juurikansio}/{nimi}", ZIP_AIKA)
            tieto.external_attr = 0o644 << 16
            tieto.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(tieto, data)

        for polku in sorted(esimerkit.rglob("*")):
            if polku.is_file() and not OHITETTAVAT.intersection(
                    polku.relative_to(esimerkit).parts):
                lisaa(polku.relative_to(esimerkit).as_posix(),
                      polku.read_bytes())
        lisaa(".devcontainer/devcontainer.json",
              (json.dumps(asetukset, ensure_ascii=False, indent=2)
               + "\n").encode("utf-8"))
        lisaa(".devcontainer/Dockerfile",
              (juuri / ".devcontainer" / "Dockerfile").read_bytes())
        lisaa("README.md", ohje.encode("utf-8"))
    return True


def rakenna_data(juuri: Path, kohde: Path) -> dict:
    toml = juuri / "opintopolut" / "taitopuu.toml"
    puu, virheet = tp.lataa(toml)
    if virheet:
        sys.exit("taitopuu ei ole eheä:\n" + "\n".join(virheet))
    asetukset = tomllib.loads(toml.read_text("utf-8")).get("sivusto", {})
    repo = asetukset["repo"]
    haara = asetukset.get("haara", "main")

    materiaalit = kohde / "materiaalit"
    materiaalit.mkdir(parents=True, exist_ok=True)

    taidot = []
    for t in puu.taidot.values():
        aineisto = None
        if t.valmis:
            d = t.tutoriaali
            aineisto = {
                "lahde": f"https://github.com/{repo}/tree/{haara}/{d}",
                "luvut": lukujen_otsikot(juuri / d),
            }
            pdf = juuri / d / f"{d}.pdf"
            if pdf.exists():
                shutil.copy(pdf, materiaalit / pdf.name)
                aineisto["pdf"] = f"materiaalit/{pdf.name}"
            pikaopas = juuri / d / f"{d}-pikaopas.pdf"
            if pikaopas.exists():
                shutil.copy(pikaopas, materiaalit / pikaopas.name)
                aineisto["pikaopas"] = f"materiaalit/{pikaopas.name}"
            paketti = materiaalit / f"{d}-esimerkit.zip"
            if esimerkkipaketti(juuri, d, paketti):
                aineisto["esimerkit"] = f"materiaalit/{paketti.name}"
                aineisto["codespaces"] = (
                    f"https://codespaces.new/{repo}?devcontainer_path="
                    f".devcontainer/{d}/devcontainer.json")
        taidot.append({
            "id": t.id, "nimi": t.nimi, "alue": t.alue,
            "kuvaus": t.kuvaus, "edellyttaa": t.edellyttaa,
            "seuraajat": sorted(t.seuraajat), "aiheet": t.aiheet,
            "laajuus": t.laajuus, "taso": t.taso, "testaus": t.testaus,
            "roadmap": t.roadmap, "amk": t.amk,
            "materiaalit": aineisto,
            **({"nippu": t.nippu} if t.nippu else {}),
        })

    opintopolut_pdf = juuri / "opintopolut" / "opintopolut.pdf"
    if opintopolut_pdf.exists():
        shutil.copy(opintopolut_pdf, materiaalit / opintopolut_pdf.name)

    alueet = [{"id": aid, "nimi": a["nimi"], "kuvaus": a["kuvaus"],
               "indeksi": i}
              for i, (aid, a) in enumerate(puu.alueet.items())]
    return {
        "meta": {
            "repo": f"https://github.com/{repo}",
            "generoitu": datetime.date.today().isoformat(),
            "opintopolut_pdf": ("materiaalit/opintopolut.pdf"
                                if opintopolut_pdf.exists() else None),
            "roadmap_haettu": puu.lahteet.get("roadmap_haettu"),
        },
        "alueet": alueet,
        "taidot": taidot,
        "roolit": [{"id": r.id, "nimi": r.nimi, "kuvaus": r.kuvaus,
                    "tavoitteet": r.tavoitteet,
                    "valinnaiset": r.valinnaiset}
                   for r in puu.roolit.values()],
    }


def materiaalilinkit(m: dict) -> str:
    """Tutoriaalin materiaalilinkit; sama järjestys kuin roolit.js:ssä."""
    linkit = [("pdf", "Tutoriaali (PDF)", "Koko tutoriaali"),
              ("pikaopas", "Pikaopas (PDF)", "Muutaman sivun tiivistelmä kokeneelle"),
              ("esimerkit", "Esimerkit + kontti (zip)",
               "Testatut esimerkit ja valmis devcontainer-määritys"),
              ("codespaces", "Codespaces", "Avaa esimerkit selaimessa"),
              ("lahde", "Lähdekoodi", "Tutoriaalin lähteet GitHubissa")]
    osat = []
    for avain, nimi, selite in linkit:
        if m.get(avain):
            ulkoinen = m[avain].startswith("http")
            osat.append(
                f'<a class="mlinkki mlinkki-{avain}" '
                f'href="{html.escape(m[avain])}" title="{selite}"'
                + (' target="_blank" rel="noopener"' if ulkoinen else "")
                + f">{nimi}</a>")
    return "".join(osat)


def materiaaliluettelo(data: dict) -> str:
    """Kaikki tutoriaalit alueittain valmiina HTML:nä (index.html)."""
    e = html.escape
    osat = ['<div class="luettelo" id="luettelo">']
    for alue in data["alueet"]:
        taidot = sorted((t for t in data["taidot"] if t["alue"] == alue["id"]),
                        key=lambda t: (t["taso"], t["nimi"]))
        osat.append(
            f'<section class="alueryhma" data-alue="{e(alue["id"])}" '
            f'style="--vari:var(--alue-{alue["indeksi"]})">'
            f'<h2><span class="piste"></span>{e(alue["nimi"])}'
            f' <span class="maara">{len(taidot)}</span></h2>'
            f'<p class="alue-kuvaus">{e(alue["kuvaus"])}</p>'
            '<ul class="aineistot">')
        for t in taidot:
            haku = " ".join([t["nimi"], t["kuvaus"], t["testaus"],
                             *t["aiheet"]]).lower()
            m = t["materiaalit"]
            osat.append(
                f'<li class="aineisto" id="taito-{e(t["id"])}" '
                f'data-id="{e(t["id"])}" data-haku="{e(haku)}">'
                '<div class="aineisto-paa">'
                f'<h3><a href="#taito-{e(t["id"])}" class="tiedot-linkki">'
                f'{e(t["nimi"])}</a></h3>'
                f'<span class="data">{t["laajuus"]} op</span></div>'
                f'<p>{e(t["kuvaus"])}</p>'
                '<div class="linkkirivi">'
                + (materiaalilinkit(m) if m else
                   '<span class="merkki">Suunnitteilla</span>')
                + "</div></li>")
        osat.append("</ul></section>")
    osat.append("</div>")
    return "\n".join(osat)


def kokonainen_sivu(sivu: str) -> str:
    paa, merkki, runko = sivu.partition("<!-- runko -->")
    if not merkki:
        sys.exit("sivusta puuttuu merkintä <!-- runko -->")
    return (RUNKO_ALKU + paa.strip() + "\n</head>\n<body>\n" + runko.strip()
            + "\n</body>\n</html>\n")


def main() -> int:
    if len(sys.argv) != 4:
        print(__doc__)
        return 2
    juuri, lahde, kohde = (Path(a).resolve() for a in sys.argv[1:])
    if kohde.exists():
        shutil.rmtree(kohde)
    kohde.mkdir(parents=True)

    data = rakenna_data(juuri, kohde)
    (kohde / "taitopuu.json").write_text(
        json.dumps(data, ensure_ascii=False, separators=(",", ":")), "utf-8")
    for nimi in ("teema.css", "roolit.css", "roolit.js",
                 "kartta.css", "kartta.js", "asettelu.js"):
        shutil.copy(lahde / nimi, kohde / nimi)

    roolit = (lahde / "roolit.html").read_text("utf-8")
    if "<!-- materiaalit -->" not in roolit:
        sys.exit("roolit.html: merkintä <!-- materiaalit --> puuttuu")
    roolit = roolit.replace("<!-- materiaalit -->", materiaaliluettelo(data))
    (kohde / "artefakti.html").write_text(roolit, "utf-8")
    (kohde / "index.html").write_text(kokonainen_sivu(roolit), "utf-8")
    (kohde / "kartta.html").write_text(
        kokonainen_sivu((lahde / "kartta.html").read_text("utf-8")), "utf-8")

    valmiit = sum(1 for t in data["taidot"] if t["materiaalit"])
    print(f"Sivusto: {kohde} ({len(data['taidot'])} taitoa, "
          f"{valmiit} valmista materiaalia)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
