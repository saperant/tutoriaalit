"""Unicode: UTF-8, normalisointi ja kirjainkoon käsittely."""
import unicodedata

teksti = "cafe\u0301"  # e + yhdistävä aksentti, NFD-muoto
nfc = unicodedata.normalize("NFC", teksti)
nfd = unicodedata.normalize("NFD", teksti)
print(f"merkkejä: NFC {len(nfc)}, NFD {len(nfd)}")
print(f"tavut UTF-8: {len(nfc.encode('utf-8'))}")
sama = nfc == unicodedata.normalize("NFC", nfd)
print(f"NFC ja NFD sama merkkijono: {sama}")
print(f"İ casefold: {'İ'.casefold()!r}, {len('İ'.casefold())} merkkiä")
print(f"ß: upper {'ß'.upper()!r}, casefold {'ß'.casefold()!r}")
