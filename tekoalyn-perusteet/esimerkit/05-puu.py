"""Alfa–beeta-karsinta pienessä puussa: tuloste on Graphviz-kaavio."""

import math

# @alku puu
# MAX-juuri, kolme MIN-solmua, kullakin kolme lehteä (arvot MAXille).
PUU = [[5, 8, 6], [3, 9, 7], [6, 4, 2]]
# @loppu puu

rivit = ["digraph {", "  nodesep=0.25; ranksep=0.5;",
         '  node [shape=box, width=0.5, height=0.35];']
alfa = -math.inf
for i, lehdet in enumerate(PUU):
    beeta = math.inf
    tutkittu = 0
    for j, arvo in enumerate(lehdet):
        tutkittu = j + 1
        rivit.append(f'  l{i}{j} [label="{arvo}"];')
        rivit.append(f"  min{i} -> l{i}{j};")
        beeta = min(beeta, arvo)
        if beeta <= alfa:
            break                        # MAX ei valitse tätä haaraa
    for j in range(tutkittu, len(lehdet)):
        rivit.append(f'  l{i}{j} [label="{lehdet[j]}", style="dashed",'
                     ' fontcolor="#8A9499", color="#8A9499"];')
        rivit.append(f'  min{i} -> l{i}{j} [style=dashed, color="#8A9499"];')
    merkki = "=" if tutkittu == len(lehdet) else "≤"
    rivit.append(f'  min{i} [label="MIN {merkki} {beeta}",'
                 ' shape=invtriangle, width=0.9, height=0.6];')
    rivit.append(f"  max -> min{i};")
    alfa = max(alfa, beeta)
rivit.append(f'  max [label="MAX = {alfa}", shape=triangle, width=0.9,'
             ' height=0.6];')
rivit.append("}")
print("\n".join(rivit))
