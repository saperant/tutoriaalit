"""Tiivistää Yosysin `stat -width` -raportin: kertojat, summaimet,
multiplekserien ja kiikkujen bitit. Yosys ajetaan karkealla tasolla
(proc, opt, wreduce), joten luvut kuvaavat RTL:n rakennetta eivätkä
vielä tiettyä FPGA- tai ASIC-kirjastoa.

Valitsimella --ice40 tiivistää myös synth_ice40:n tuloksen: hakutaulut
(SB_LUT4), muistibittiketjun solut (SB_CARRY) ja kiikut."""

from __future__ import annotations

import re
import sys
from pathlib import Path


def tiivista(raportti: str) -> list[str]:
    solut: dict[str, list[tuple[int, int]]] = {}
    for osuma in re.finditer(r"^\s+\$(\w+?)_(\d+)\s+(\d+)$", raportti,
                             re.MULTILINE):
        laji, leveys, kpl = osuma.groups()
        solut.setdefault(laji, []).append((int(leveys), int(kpl)))

    def maara(*lajit: str) -> int:
        return sum(m for laji in lajit for _, m in solut.get(laji, []))

    def bitit(*lajit: str) -> int:
        return sum(w * m for laji in lajit for w, m in solut.get(laji, []))

    kertojat = ", ".join(f"{m} x {w} bittiä"
                         for w, m in sorted(solut.get("mul", [])))
    kiikut = [laji for laji in solut if "dff" in laji]
    return [f"kertojat {maara('mul')}" + (f" ({kertojat})" if kertojat
                                          else ""),
            f"summaimet ja vähentimet {maara('add', 'sub')}",
            f"multiplekserit {bitit('mux', 'pmux')} bittiä",
            f"kiikut {bitit(*kiikut)} bittiä"]


def ice40(raportti: str, karkea: str) -> list[str]:
    """iCE40-solut sekä karkean tason leveimmät kertoja ja summain."""
    solut = {laji: int(kpl) for laji, kpl in re.findall(
        r"^\s+(SB_\w+)\s+(\d+)$", raportti, re.MULTILINE)}
    kiikut = sum(kpl for laji, kpl in solut.items() if "DFF" in laji)

    def levein(*lajit: str) -> int:
        return max((int(w) for laji, w in re.findall(
            r"^\s+\$(\w+?)_(\d+)\s+\d+$", karkea, re.MULTILINE)
            if laji in lajit), default=0)

    return [f"leveimmät: kertoja {levein('mul')} bittiä, summain "
            f"{levein('add', 'sub')} bittiä",
            f"iCE40: LUT4 {solut.get('SB_LUT4', 0)}, "
            f"SB_CARRY {solut.get('SB_CARRY', 0)}, kiikut {kiikut}"]


if __name__ == "__main__":
    if sys.argv[1] == "--ice40":
        print("\n".join(ice40(Path(sys.argv[2]).read_text("utf-8"),
                              Path(sys.argv[3]).read_text("utf-8"))))
    else:
        print("\n".join(tiivista(Path(sys.argv[1]).read_text("utf-8"))))
