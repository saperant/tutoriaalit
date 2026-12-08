# Rakentaa ja testaa kaikki tutoriaalit.
# Sivusto kokoaa muiden hakemistojen PDF:t ja esimerkit, joten se
# käsitellään viimeisenä.
PAKETIT := $(filter-out sivusto,$(patsubst %/Makefile,%,$(wildcard */Makefile)))
TUTORIAALIT := $(PAKETIT) sivusto

.PHONY: kaikki testaa pdf oikoluku $(addprefix pdf/,$(PAKETIT))

# PDF:t ovat toisistaan riippumattomia, joten ne voi rakentaa
# rinnakkain: make -k -j4 pdf.
pdf: $(addprefix pdf/,$(PAKETIT))
	$(MAKE) -C sivusto pdf

$(addprefix pdf/,$(PAKETIT)): pdf/%:
	$(MAKE) -C $* pdf

# Testit ajetaan peräkkäin, koska monet käynnistävät palvelimia ja
# QEMU-koneita. Kaikki tutoriaalit käsitellään, vaikka jokin
# epäonnistuisi, ja lopuksi luetellaan epäonnistuneet.
# TESTATTAVAT rajaa testattavat paketit (CI testaa vain muuttuneet,
# ks. yhteiset/ci.py): make testaa TESTATTAVAT="sql opintopolut sivusto"
TESTATTAVAT ?= $(TUTORIAALIT)

kaikki testaa:
	@virheet=""; \
	for t in $(TESTATTAVAT); do \
	  $(MAKE) -C $$t $@ || virheet="$$virheet $$t"; \
	done; \
	if [ -n "$$virheet" ]; then echo "VIRHE ($@):$$virheet"; exit 1; fi

# Oikolukee kaikkien Markdown-tiedostojen proosan Voikolla. Hyväksytyt
# erikoissanat ovat tiedostossa yhteiset/oikoluku-sanat.txt (ks.
# yhteiset/oikoluku.py).
oikoluku:
	python3 yhteiset/oikoluku.py
