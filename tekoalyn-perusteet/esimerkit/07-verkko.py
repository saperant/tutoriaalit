"""Rajoiteverkko Graphviz-kaaviona: solmut ovat muuttujia, kaaret
rajoitteita, ja väri on neljän värin ratkaisusta."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "kirjasto"))
from csp import RAJAT, Mittarit, karttavaritys, ratkaise  # noqa: E402

SAVYT = ("#D98880", "#85C1E9", "#A9DFBF", "#F7DC6F")

# @alku verkko
tulos = ratkaise(karttavaritys(4), Mittarit())
assert tulos is not None
print("graph {")
print("  layout=neato; overlap=false; splines=true;")
print('  node [shape=ellipse, style=filled, fontsize=13];')
for maa, vari in tulos.items():
    print(f'  "{maa}" [fillcolor="{SAVYT[vari]}"];')
for a, b in RAJAT:
    print(f'  "{a}" -- "{b}";')
print("}")
# @loppu verkko
