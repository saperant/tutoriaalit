// Taitopuun roolinäkymä.
//
// Ensin valitaan rooli, ja sen jälkeen näytetään vain roolin
// opintopolku: tutoriaalit vaiheittain opiskelujärjestyksessä
// materiaalilinkkeineen sekä roolin valinnaiset syvennykset. Vaihe on
// taidon taso: pisimmän esitietoketjun pituus, joten saman vaiheen
// tutoriaalit voi opiskella missä järjestyksessä tahansa.
//
// Osoitteet:  #                  roolin valinta
//             #rooli-<id>        roolin opintopolku
//             #materiaalit       kaikki materiaalit (valmis HTML, sivusto.py)
//             #taito-<id>        yksittäisen tutoriaalin tiedot
//             #polku-...         vanha karttalinkki, ohjataan kartalle
//
// Suoritetuiksi merkityt tutoriaalit tallentuvat selaimen
// localStorageen, ja niiden perusteella korostetaan seuraavaksi
// avautuvat.

(() => {
  "use strict";

  const TUNNIT_OP = 27;
  const SUORITETUT = "taitopuu-suoritetut";

  const tila = {
    data: null,
    taidot: new Map(),
    alueet: new Map(),
    roolit: new Map(),
    suoritetut: new Set(),
  };

  const $ = (id) => document.getElementById(id);
  const luku = (n) => n.toLocaleString("fi-FI");

  function h(tagi, ominaisuudet, ...lapset) {
    const e = document.createElement(tagi);
    for (const [k, v] of Object.entries(ominaisuudet || {})) {
      if (v === null || v === undefined || v === false) continue;
      if (k === "luokka") e.className = v;
      else if (k.startsWith("on")) e.addEventListener(k.slice(2), v);
      else e.setAttribute(k, v === true ? "" : v);
    }
    for (const l of lapset.flat(3)) {
      if (l === null || l === undefined || l === false) continue;
      e.append(l instanceof Node ? l : document.createTextNode(String(l)));
    }
    return e;
  }

  // ------------------------------------------------------------------
  // Taitopuun laskenta

  function sulkeuma(id, suunta) {
    const tulos = new Set();
    const pino = [...tila.taidot.get(id)[suunta]];
    while (pino.length) {
      const t = pino.pop();
      if (!tulos.has(t)) {
        tulos.add(t);
        pino.push(...tila.taidot.get(t)[suunta]);
      }
    }
    return tulos;
  }

  const esitiedot = (id) => sulkeuma(id, "edellyttaa");
  const jalkelaiset = (id) => sulkeuma(id, "seuraajat");

  function roolinPolku(rooli) {
    const polku = new Set();
    for (const t of rooli.tavoitteet) {
      polku.add(t);
      for (const e of esitiedot(t)) polku.add(e);
    }
    return polku;
  }

  const opSumma = (ids) =>
    [...ids].reduce((a, id) => a + tila.taidot.get(id).laajuus, 0);

  const alueVari = (alue) => `var(--alue-${tila.alueet.get(alue).indeksi})`;

  const avoin = (id) => !tila.suoritetut.has(id) &&
    tila.taidot.get(id).edellyttaa.every((e) => tila.suoritetut.has(e));

  function jarjesta(ids) {
    return [...ids].map((id) => tila.taidot.get(id)).sort((a, b) =>
      a.taso - b.taso || tila.alueet.get(a.alue).indeksi -
      tila.alueet.get(b.alue).indeksi || a.nimi.localeCompare(b.nimi, "fi"));
  }

  // ------------------------------------------------------------------
  // Suoritetut

  function lataaSuoritetut() {
    try {
      const lista = JSON.parse(localStorage.getItem(SUORITETUT) || "[]");
      tila.suoritetut = new Set(lista.filter((id) => tila.taidot.has(id)));
    } catch (_) {
      tila.suoritetut = new Set();
    }
  }

  function merkitse(id, suoritettu) {
    if (suoritettu) tila.suoritetut.add(id);
    else tila.suoritetut.delete(id);
    try {
      localStorage.setItem(SUORITETUT, JSON.stringify([...tila.suoritetut]));
    } catch (_) { /* yksityinen selaus: merkinnät vain tälle käynnille */ }
  }

  // ------------------------------------------------------------------
  // Yhteiset osat

  // Sama järjestys ja nimet kuin valmiissa HTML:ssä (sivusto.py).
  const LINKIT = [
    ["pdf", "Tutoriaali (PDF)", "Koko tutoriaali"],
    ["pikaopas", "Pikaopas (PDF)", "Muutaman sivun tiivistelmä kokeneelle"],
    ["esimerkit", "Esimerkit + kontti (zip)",
      "Testatut esimerkit ja valmis devcontainer-määritys"],
    ["codespaces", "Codespaces", "Avaa esimerkit selaimessa"],
    ["lahde", "Lähdekoodi", "Tutoriaalin lähteet GitHubissa"],
  ];

  function materiaalilinkit(t) {
    const m = t.materiaalit;
    if (!m) return h("span", { luokka: "merkki" }, "Suunnitteilla");
    return LINKIT.filter(([avain]) => m[avain]).map(([avain, nimi, selite]) =>
      h("a", {
        luokka: `mlinkki mlinkki-${avain}`, href: m[avain], title: selite,
        target: m[avain].startsWith("http") ? "_blank" : null,
        rel: m[avain].startsWith("http") ? "noopener" : null,
      }, nimi));
  }

  function koostumus(ids) {
    // Ohut palkki, jossa kunkin alueen osuus polun opintopisteistä.
    const osuudet = new Map();
    for (const id of ids) {
      const t = tila.taidot.get(id);
      osuudet.set(t.alue, (osuudet.get(t.alue) || 0) + t.laajuus);
    }
    const alueet = [...osuudet].sort((a, b) =>
      tila.alueet.get(a[0]).indeksi - tila.alueet.get(b[0]).indeksi);
    return h("div", {
      luokka: "koostumus", role: "img",
      "aria-label": "Alueet: " + alueet.map(([a, op]) =>
        `${tila.alueet.get(a).nimi} ${op} op`).join(", "),
    }, alueet.map(([a, op]) => h("span", {
      style: `flex-grow:${op};background:${alueVari(a)}`,
      title: `${tila.alueet.get(a).nimi}: ${op} op`,
    })));
  }

  function edistyminen(ids) {
    const valmiina = [...ids].filter((id) => tila.suoritetut.has(id)).length;
    const osuus = ids.size ? valmiina / ids.size : 0;
    return h("div", { luokka: "edistyminen" },
      h("div", {
        luokka: "edistyminen-palkki", role: "progressbar",
        "aria-valuemin": "0", "aria-valuemax": String(ids.size),
        "aria-valuenow": String(valmiina), "aria-label": "Suoritettu",
      }, h("span", { style: `width:${(osuus * 100).toFixed(1)}%` })),
      h("span", { luokka: "edistyminen-teksti" },
        `${valmiina}/${ids.size} suoritettu`));
  }

  // ------------------------------------------------------------------
  // Roolin valinta

  function piirraRoolikortit() {
    $("roolikortit").replaceChildren(...tila.data.roolit.map((r) => {
      const polku = roolinPolku(r);
      const op = opSumma(polku);
      const suoritettu = [...polku].some((id) => tila.suoritetut.has(id));
      return h("a", {
        luokka: "roolikortti", href: `#rooli-${r.id}`, "data-id": r.id,
      },
      h("h2", null, r.nimi),
      h("p", null, r.kuvaus),
      koostumus(polku),
      h("div", { luokka: "roolikortti-ala" },
        h("span", { luokka: "data" },
          `${polku.size} tutoriaalia · ${luku(op)} op`),
        suoritettu ? edistyminen(polku) :
          h("span", { luokka: "nuoli", "aria-hidden": "true" }, "→")));
    }));
  }

  // ------------------------------------------------------------------
  // Roolin opintopolku

  function kortti(t, polku, rooli) {
    const tavoite = rooli.tavoitteet.includes(t.id);
    const suoritettu = tila.suoritetut.has(t.id);
    const esi = t.edellyttaa.map((e) => tila.taidot.get(e));
    const puuttuvat = polku ? [] :
      [...esitiedot(t.id)].filter((e) => !roolinPolku(rooli).has(e));
    const valintaId = `suoritettu-${t.id}`;
    return h("article", {
      luokka: "kortti" + (tavoite ? " tavoite" : "") +
        (suoritettu ? " suoritettu" : "") + (avoin(t.id) ? " avoin" : ""),
      "data-id": t.id, style: `--vari:${alueVari(t.alue)}`,
    },
    h("div", { luokka: "kortti-paa" },
      h("span", { luokka: "kortti-alue" }, tila.alueet.get(t.alue).nimi),
      h("span", { luokka: "data" }, `${t.laajuus} op`)),
    h("h4", null, h("button", {
      type: "button", luokka: "tiedot-nappi",
      onclick: () => avaaTiedot(t.id),
    }, t.nimi)),
    h("div", { luokka: "merkit" },
      tavoite && h("span", { luokka: "merkki tavoite-merkki" }, "Roolin tavoite"),
      !suoritettu && avoin(t.id) && tila.suoritetut.size > 0 &&
        h("span", { luokka: "merkki avoin-merkki" }, "Voit aloittaa")),
    h("p", { luokka: "kuvaus" }, t.kuvaus),
    esi.length > 0 && h("p", { luokka: "esitieto" }, "Edellyttää: ",
      esi.map((e, i) => [i ? ", " : "", e.nimi])),
    puuttuvat.length > 0 && h("p", { luokka: "esitieto puuttuu" },
      "Vaatii lisäksi: ",
      jarjesta(puuttuvat).map((e, i) => [i ? ", " : "", e.nimi])),
    h("div", { luokka: "linkkirivi" }, materiaalilinkit(t)),
    h("label", { luokka: "suoritus", for: valintaId },
      h("input", {
        type: "checkbox", id: valintaId, checked: suoritettu,
        onchange: (ev) => {
          merkitse(t.id, ev.target.checked);
          piirraRooli(rooli.id, t.id);
        },
      }), "Suoritettu"));
  }

  function kytkeKorostus(alue, ids) {
    // Kortin päällä näytetään, mitä se edellyttää ja mitä se avaa.
    const korosta = (id) => {
      const esi = id ? esitiedot(id) : new Set();
      const jalk = id ? jalkelaiset(id) : new Set();
      alue.classList.toggle("korostus", Boolean(id));
      for (const k of alue.querySelectorAll(".kortti")) {
        const kid = k.dataset.id;
        k.classList.toggle("k-itse", kid === id);
        k.classList.toggle("k-esi", Boolean(id) && esi.has(kid));
        k.classList.toggle("k-jatko", Boolean(id) && jalk.has(kid));
      }
    };
    alue.addEventListener("pointerover", (ev) => {
      const k = ev.target.closest(".kortti");
      if (k && ev.pointerType === "mouse" && ids.has(k.dataset.id)) {
        korosta(k.dataset.id);
      }
    });
    alue.addEventListener("pointerleave", () => korosta(null));
    alue.addEventListener("focusin", (ev) => {
      const k = ev.target.closest(".kortti");
      korosta(k ? k.dataset.id : null);
    });
    alue.addEventListener("focusout", (ev) => {
      if (!alue.contains(ev.relatedTarget)) korosta(null);
    });
  }

  function piirraRooli(rid, kohdistus) {
    const rooli = tila.roolit.get(rid);
    const polku = roolinPolku(rooli);
    const op = opSumma(polku);
    const taidot = jarjesta(polku);
    const vaiheet = new Map();
    for (const t of taidot) {
      if (!vaiheet.has(t.taso)) vaiheet.set(t.taso, []);
      vaiheet.get(t.taso).push(t);
    }
    const valinnaiset = jarjesta(rooli.valinnaiset);

    const kopioi = h("button", {
      type: "button", luokka: "nappi",
      onclick: async () => {
        try {
          await navigator.clipboard.writeText(location.href);
          kopioi.textContent = "Linkki kopioitu";
        } catch (_) {
          kopioi.textContent = "Kopioi osoiteriviltä";
        }
        setTimeout(() => { kopioi.textContent = "Kopioi linkki"; }, 2000);
      },
    }, "Kopioi linkki");

    const valitsin = h("select", {
      id: "roolivalitsin",
      onchange: (ev) => { location.hash = `rooli-${ev.target.value}`; },
    }, tila.data.roolit.map((r) => h("option", {
      value: r.id, selected: r.id === rid,
    }, r.nimi)));

    const polkuAlue = h("ol", { luokka: "vaiheet" },
      [...vaiheet].map(([taso, ryhma]) => h("li", { luokka: "vaihe" },
        h("div", { luokka: "vaihe-nro", "aria-hidden": "true" }, taso),
        h("div", { luokka: "vaihe-sisalto" },
          h("h3", null, `Vaihe ${taso}`,
            h("span", { luokka: "data" },
              ` · ${ryhma.length} tutoriaalia · ${opSumma(ryhma.map((t) => t.id))} op`)),
          h("div", { luokka: "kortit" }, ryhma.map((t) => kortti(t, true, rooli)))))));
    kytkeKorostus(polkuAlue, polku);

    const sisalto = [
      h("div", { luokka: "rooli-ylarivi" },
        h("a", { href: "#", luokka: "paluu" }, "← Kaikki roolit"),
        h("label", { luokka: "valitsin", for: "roolivalitsin" },
          h("span", null, "Rooli"), valitsin)),
      h("div", { luokka: "rooli-otsake" },
        h("div", null,
          h("p", { luokka: "ylaotsake" }, "Roolin opintopolku"),
          h("h1", { id: "rooli-otsikko" }, rooli.nimi),
          h("p", { luokka: "rooli-kuvaus" }, rooli.kuvaus)),
        h("div", { luokka: "mittarit" },
          h("div", { luokka: "mittari" }, h("b", null, polku.size),
            h("span", null, "tutoriaalia")),
          h("div", { luokka: "mittari" }, h("b", null, luku(op)),
            h("span", null, `op ≈ ${luku(op * TUNNIT_OP)} h`)),
          h("div", { luokka: "mittari" }, h("b", null, vaiheet.size),
            h("span", null, "vaihetta")))),
      koostumus(polku),
      h("div", { luokka: "rooli-toiminnot" },
        edistyminen(polku),
        h("div", { luokka: "napit" },
          kopioi,
          h("a", { luokka: "nappi", href: `kartta.html#rooli-${rid}` },
            "Näytä kartalla"))),
      h("p", { luokka: "ohje" },
        "Opiskele vaiheet järjestyksessä; saman vaiheen tutoriaalit ovat " +
        "toisistaan riippumattomia. Merkitse suoritetut, niin seuraavaksi " +
        "avautuvat korostuvat. Kortin päällä näet, mitä se edellyttää " +
        "(vihreä) ja mitä se avaa (oranssi)."),
      polkuAlue,
      valinnaiset.length > 0 && h("section", { luokka: "valinnaiset" },
        h("h2", null, "Valinnaiset syvennykset"),
        h("p", { luokka: "ohje" },
          "Syventävät tutoriaalit polun jälkeen tai sen rinnalla. " +
          "Jos syvennys vaatii polun ulkopuolisia esitietoja, ne on " +
          "mainittu kortissa."),
        h("div", { luokka: "kortit" },
          valinnaiset.map((t) => kortti(t, false, rooli)))),
    ];
    const nakyma = $("nakyma-rooli");
    nakyma.setAttribute("aria-labelledby", "rooli-otsikko");
    nakyma.replaceChildren(...sisalto.flat(3).filter(Boolean));
    document.title = `${rooli.nimi} · Taitopuu`;
    if (kohdistus) {
      const k = nakyma.querySelector(`#suoritettu-${CSS.escape(kohdistus)}`);
      if (k) k.focus({ preventScroll: true });
    }
  }

  // ------------------------------------------------------------------
  // Tutoriaalin tiedot

  function avaaTiedot(id) {
    const t = tila.taidot.get(id);
    const ikkuna = $("tietoikkuna");
    const m = t.materiaalit;
    const roolit = tila.data.roolit.filter((r) => roolinPolku(r).has(id));
    const valinnaisena = tila.data.roolit.filter(
      (r) => r.valinnaiset.includes(id));
    const siru = (tid) => h("button", {
      type: "button", luokka: "siru",
      onclick: () => avaaTiedot(tid),
    }, h("span", { luokka: "piste",
      style: `background:${alueVari(tila.taidot.get(tid).alue)}` }),
    tila.taidot.get(tid).nimi);
    const roolilinkki = (r, lisa) => h("a", {
      luokka: "siru", href: `#rooli-${r.id}`,
      onclick: () => ikkuna.close(),
    }, r.nimi + (lisa || ""));

    ikkuna.style.setProperty("--vari", alueVari(t.alue));
    ikkuna.replaceChildren(...[
      h("div", { luokka: "tieto-paa" },
        h("span", { luokka: "kortti-alue" }, tila.alueet.get(t.alue).nimi),
        h("button", {
          type: "button", luokka: "sulje", "aria-label": "Sulje",
          onclick: () => ikkuna.close(),
        }, "×")),
      h("h2", { id: "tieto-otsikko" }, t.nimi),
      h("p", { luokka: "data" },
        `${t.laajuus} op · ≈ ${luku(t.laajuus * TUNNIT_OP)} h · taso ${t.taso}`),
      h("p", null, t.kuvaus),
      h("div", { luokka: "linkkirivi suuri" }, materiaalilinkit(t)),
      m && m.luvut.length > 0 && [
        h("h3", null, "Sisältö"),
        h("ol", { luokka: "lista" }, m.luvut.map((l) => h("li", null, l))),
      ],
      !m && [
        h("h3", null, "Suunniteltu sisältö"),
        h("ul", { luokka: "lista" }, t.aiheet.map((a) => h("li", null, a))),
      ],
      h("h3", null, "Edellyttää"),
      t.edellyttaa.length
        ? h("div", { luokka: "sirut" }, t.edellyttaa.map(siru))
        : h("p", null, "Ei esitietoja: hyvä aloituskohta."),
      t.seuraajat.length > 0 && [
        h("h3", null, "Avaa tien"),
        h("div", { luokka: "sirut" }, t.seuraajat.map(siru)),
      ],
      (roolit.length > 0 || valinnaisena.length > 0) && [
        h("h3", null, "Roolit"),
        h("div", { luokka: "sirut" },
          roolit.map((r) => roolilinkki(r)),
          valinnaisena.map((r) => roolilinkki(r, " (valinnainen)"))),
      ],
      h("dl", { luokka: "tieto" },
        h("dt", null, "Testaus"), h("dd", null, t.testaus),
        h("dt", null, "AMK-vastine"), h("dd", null, t.amk)),
    ].flat(3).filter(Boolean));
    if (!ikkuna.open) ikkuna.showModal();
    ikkuna.scrollTop = 0;
  }

  // ------------------------------------------------------------------
  // Kaikki materiaalit: haku suodattaa valmiin HTML-luettelon.

  function suodata() {
    const sanat = $("haku").value.toLowerCase().split(/\s+/).filter(Boolean);
    let osumia = 0;
    for (const ryhma of document.querySelectorAll(".alueryhma")) {
      let ryhmassa = 0;
      for (const rivi of ryhma.querySelectorAll(".aineisto")) {
        const osuu = sanat.every((s) => rivi.dataset.haku.includes(s));
        rivi.hidden = !osuu;
        if (osuu) ryhmassa++;
      }
      ryhma.hidden = ryhmassa === 0;
      osumia += ryhmassa;
    }
    $("haku-tulos").textContent = sanat.length
      ? (osumia ? `${osumia} tutoriaalia vastaa hakua.` :
        "Haulla ei löytynyt tutoriaaleja.")
      : "";
  }

  // ------------------------------------------------------------------
  // Näkymät

  function naytaNakyma(nimi) {
    for (const n of ["roolit", "rooli", "materiaalit"]) {
      $(`nakyma-${n}`).hidden = n !== nimi;
    }
    const valikko = nimi === "materiaalit" ? "materiaalit" : "roolit";
    for (const n of ["roolit", "materiaalit"]) {
      const linkki = $(`valikko-${n}`);
      if (n === valikko) linkki.setAttribute("aria-current", "page");
      else linkki.removeAttribute("aria-current");
    }
    $("valikko-kartta").href = "kartta.html";
  }

  function reitita() {
    const hash = decodeURIComponent(location.hash.slice(1));
    if (hash.startsWith("polku-")) {
      // Kartalla rakennetut polut jaettiin aiemmin etusivun osoitteella.
      location.replace("kartta.html#" + hash);
      return;
    }
    if (hash === "materiaalit" || hash.startsWith("taito-")) {
      naytaNakyma("materiaalit");
      document.title = "Kaikki materiaalit · Taitopuu";
      const id = hash.slice(6);
      if (tila.data && tila.taidot.has(id)) {
        const rivi = $(`taito-${id}`);
        if (rivi) {
          rivi.hidden = false;
          rivi.closest(".alueryhma").hidden = false;
          rivi.scrollIntoView({ block: "center" });
        }
        avaaTiedot(id);
      }
      return;
    }
    const rid = hash.startsWith("rooli-") ? hash.slice(6) : null;
    if (!tila.data) {
      naytaNakyma(rid ? "rooli" : "roolit");
      return;
    }
    if (rid && tila.roolit.has(rid)) {
      piirraRooli(rid);
      naytaNakyma("rooli");
      $("valikko-kartta").href = `kartta.html#rooli-${rid}`;
      window.scrollTo(0, 0);
      return;
    }
    piirraRoolikortit();
    naytaNakyma("roolit");
    document.title = "Taitopuu: tutoriaalit rooleittain";
  }

  function kytke() {
    window.addEventListener("hashchange", reitita);
    $("haku").addEventListener("input", () => {
      if ($("nakyma-materiaalit").hidden) {
        history.pushState(null, "", "#materiaalit");
        reitita();
      }
      suodata();
    });
    $("haku").addEventListener("keydown", (ev) => {
      if (ev.key === "Escape") {
        $("haku").value = "";
        suodata();
      }
    });
    // Luettelon nimi avaa tutoriaalin tiedot.
    $("nakyma-materiaalit").addEventListener("click", (ev) => {
      const linkki = ev.target.closest(".tiedot-linkki");
      if (!linkki || !tila.data) return;
      ev.preventDefault();
      history.replaceState(null, "", linkki.getAttribute("href"));
      avaaTiedot(linkki.closest(".aineisto").dataset.id);
    });
    const ikkuna = $("tietoikkuna");
    ikkuna.addEventListener("close", () => {
      if (location.hash.startsWith("#taito-")) {
        history.replaceState(null, "", "#materiaalit");
      }
    });
    // Klikkaus ikkunan ulkopuolelle (taustaan) sulkee sen.
    ikkuna.addEventListener("click", (ev) => {
      if (ev.target === ikkuna) ikkuna.close();
    });
  }

  function alusta(data) {
    tila.data = data;
    for (const t of data.taidot) tila.taidot.set(t.id, t);
    for (const a of data.alueet) tila.alueet.set(a.id, a);
    for (const r of data.roolit) tila.roolit.set(r.id, r);
    lataaSuoritetut();
    const valmiit = data.taidot.filter((t) => t.materiaalit).length;
    $("tunnus-ala").textContent =
      `${data.roolit.length} roolia · ${valmiit} tutoriaalia`;
    reitita();
    document.documentElement.dataset.valmis = "true";
  }

  kytke();
  reitita();
  fetch("taitopuu.json")
    .then((r) => {
      if (!r.ok) throw new Error(`HTTP ${r.status}`);
      return r.json();
    })
    .then(alusta)
    .catch((virhe) => {
      $("roolikortit").replaceChildren(h("p", { luokka: "ohje" },
        `Roolien lataus epäonnistui (${virhe.message}). Kaikki ` +
        "materiaalit ovat silti saatavilla: ",
        h("a", { href: "#materiaalit" }, "Kaikki materiaalit"), "."));
    });
})();
