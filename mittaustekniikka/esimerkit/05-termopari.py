"""Termopari mittaa lämpötilaeroa: kylmäliitos on tunnettava."""

from anturit import SEEBECK_K, termopari_jannite, termopari_lampotila

# @alku kylmaliitos
KUUMA = 300.0
for kylma in (0.0, 25.0, 31.0):
    jannite = termopari_jannite(KUUMA, kylma)
    print(f"kylmäliitos {kylma:4.1f} °C: jännite {1e3 * jannite:6.3f} mV")

# Liitin on todellisuudessa 31 °C:ssa, mutta ohjelma olettaa 25 °C.
jannite = termopari_jannite(KUUMA, 31.0)
print(f"oletus 25 °C:   {termopari_lampotila(jannite, 25.0):.1f} °C")
print(f"mitattu 31 °C:  {termopari_lampotila(jannite, 31.0):.1f} °C")
# @loppu kylmaliitos

# @alku erottelu
# Mitä jännitemittaukselta vaaditaan 0,1 °C:n erottelukykyyn?
print(f"0,1 °C vastaa {1e6 * 0.1 * SEEBECK_K:.1f} uV:n muutosta")
# @loppu erottelu
