"""Johdinresistanssi: kaksi-, kolmi- ja nelijohdinkytkentä."""

from anturit import pt100_lampotila
from spice import simuloi

VIRTA = 1e-3
tulos = simuloi("06-johtimet.cir").arvot

# @alku kytkennat
kaksi = tulos["v(s2)"] / VIRTA
# Kolmijohdin: menojohtimen jännitehäviö mitataan (s3 - m3) ja oletetaan
# paluujohdin samanlaiseksi, joten häviö vähennetään kahdesti.
menojohdin = tulos["v(s3)"] - tulos["v(m3)"]
kolme = (tulos["v(s3)"] - 2.0 * menojohdin) / VIRTA
nelja = tulos["nelja"] / VIRTA

print(f"{'kytkentä':<14}{'R [ohm]':>10}{'t [°C]':>9}{'virhe [°C]':>12}")
for nimi, r in (("kaksijohdin", kaksi), ("kolmijohdin", kolme),
                ("nelijohdin", nelja)):
    t = float(pt100_lampotila(r))
    print(f"{nimi:<14}{r:>10.3f}{t:>9.2f}{t - 100.0:>+12.2f}")
# @loppu kytkennat
