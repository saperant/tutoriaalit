"""Konvoluutio käsin: suodin liukuu kuvan yli.

Sama pieni suodin lasketaan jokaisessa kuvan kohdassa. Reunan
tunnistava suodin antaa suuren arvon siellä, missä kuvassa on reuna,
riippumatta siitä, missä kohdassa kuvaa reuna on."""

import numpy as np
import numpy.typing as npt

Taulukko = npt.NDArray[np.float64]


# @alku konvoluutio
def konvoluutio(kuva: Taulukko, suodin: Taulukko) -> Taulukko:
    """Jokainen tuloksen alkio on suotimen ja sen alle jäävän kuvan
    ikkunan pistetulo. Tulos on suotimen verran kuvaa pienempi."""
    kk, kl = suodin.shape
    korkeus = kuva.shape[0] - kk + 1
    leveys = kuva.shape[1] - kl + 1
    tulos = np.empty((korkeus, leveys))
    for i in range(korkeus):
        for j in range(leveys):
            tulos[i, j] = np.sum(kuva[i:i + kk, j:j + kl] * suodin)
    return tulos
# @loppu konvoluutio


# @alku poolaus
def maksimipoolaus(kartta: Taulukko) -> Taulukko:
    """Jokaisesta 2 x 2 -lohkosta jää suurin arvo."""
    korkeus, leveys = kartta.shape[0] // 2, kartta.shape[1] // 2
    lohkot = kartta[:2 * korkeus, :2 * leveys].reshape(korkeus, 2,
                                                       leveys, 2)
    return np.asarray(lohkot.max(axis=(1, 3)))
# @loppu poolaus


def tulosta(nimi: str, taulukko: Taulukko) -> None:
    print(nimi)
    for rivi in taulukko:
        print("  " + " ".join(f"{arvo:>2.0f}" for arvo in rivi))


# @alku ajo
def main() -> None:
    kuva = np.zeros((6, 7))
    kuva[:, 3:] = 1.0             # oikea puoli valkoinen: pystyreuna
    kuva[4:, :] = 0.0             # kaksi alinta riviä tyhjiä
    pystyreuna = np.array([[-1.0, 0.0, 1.0],
                           [-1.0, 0.0, 1.0],
                           [-1.0, 0.0, 1.0]])
    tulosta("kuva (6 x 7)", kuva)
    kartta = konvoluutio(kuva, pystyreuna)
    tulosta("piirrekartta (4 x 5)", kartta)
    tulosta("poolattu (2 x 2)", maksimipoolaus(kartta))

    siirretty = np.roll(kuva, 1, axis=1)
    siirretty[:, 0] = 0.0
    sama = np.allclose(konvoluutio(siirretty, pystyreuna)[:, 1:],
                       kartta[:, :-1])
    print("kuvan siirto siirtää piirrekarttaa saman verran:",
          "kyllä" if sama else "ei")
    print()
    print("parametreja 8 x 8 -kuvalle, 8 piirrettä:")
    print(f"  täysin kytketty kerros (64 -> 8 x 6 x 6): "
          f"{64 * 8 * 36 + 8 * 36}")
    print(f"  konvoluutiokerros (8 suodinta, 3 x 3):   {8 * 9 + 8}")
# @loppu ajo


if __name__ == "__main__":
    main()
