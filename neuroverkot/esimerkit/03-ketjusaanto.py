"""Ketjusääntö laskentagraafissa: yksi neuroni ja neliövirhe.

Eteenpäin lasketaan arvot, taaksepäin derivaatat. Jokainen solmu
tarvitsee vain oman paikallisen derivaattansa ja seuraajaltaan tulevan
derivaatan."""

import math


# @alku eteen
def eteen(w: float, b: float, x: float, y: float) -> dict[str, float]:
    """Laskee häviön ja palauttaa kaikki välitulokset."""
    z = w * x + b
    a = math.tanh(z)
    e = a - y
    return {"z": z, "a": a, "e": e, "L": e * e}
# @loppu eteen


# @alku taakse
def taakse(arvot: dict[str, float], x: float) -> dict[str, float]:
    """Häviön derivaatta jokaisen solmun suhteen, lopusta alkuun."""
    d = {"L": 1.0}
    d["e"] = d["L"] * 2.0 * arvot["e"]            # L = e^2
    d["a"] = d["e"] * 1.0                         # e = a - y
    d["z"] = d["a"] * (1.0 - arvot["a"] ** 2)     # a = tanh(z)
    d["w"] = d["z"] * x                           # z = w x + b
    d["b"] = d["z"] * 1.0
    return d
# @loppu taakse


# @alku numeerinen
def numeerinen(w: float, b: float, x: float, y: float,
               eps: float = 1e-6) -> tuple[float, float]:
    """Sama derivaatta keskeisdifferenssillä: kaksi häviön laskentaa
    jokaista parametria kohti."""
    dw = (eteen(w + eps, b, x, y)["L"]
          - eteen(w - eps, b, x, y)["L"]) / (2 * eps)
    db = (eteen(w, b + eps, x, y)["L"]
          - eteen(w, b - eps, x, y)["L"]) / (2 * eps)
    return dw, db
# @loppu numeerinen


def main() -> None:
    w, b, x, y = 0.8, -0.2, 1.5, 0.5
    arvot = eteen(w, b, x, y)
    d = taakse(arvot, x)
    print("solmu     arvo  dL/d(solmu)")
    for nimi in ("z", "a", "e", "L"):
        print(f"{nimi:<5} {arvot[nimi]:>8.4f}  {d[nimi]:>11.4f}")
    print()
    dw, db = numeerinen(w, b, x, y)
    print(f"dL/dw: takaisinlevitys {d['w']:.6f}, differenssi {dw:.6f}")
    print(f"dL/db: takaisinlevitys {d['b']:.6f}, differenssi {db:.6f}")


if __name__ == "__main__":
    main()
