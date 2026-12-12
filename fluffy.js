/* Fluffy-generator. FL_FARGER settes inn av bygg.py fra data/fluffy-farger.json:
   [{kode, serie, navn, hex, lager}] – navn og fargekoder er Bambu Labs egne. */
const kr = n => new Intl.NumberFormat("nb-NO",{style:"currency",currency:"NOK",maximumFractionDigits:0}).format(n);
/* Pris per bokstav: [vanlig, fra 6 bokstaver] */
const FL_PRIS = {hylle10:[50,45], hylle12:[55,50], vegg:[50,45]};
const flPris = (antall,type) => antall * FL_PRIS[type][antall >= 6 ? 1 : 0];
/* Frakt med Posten (posten.no, fra 1.1.2026). Hvor mange bokstaver som får plass i
   Norgespakke liten (35 × 25 × 12 cm) er anslått ut fra målene på bokstavene med polstring. */
const FL_FRAKT = {liten: 76, stor: 140};
const FL_PAKKE_MAKS = {hylle10: 6, hylle12: 3, vegg: 6};
const flFrakt = (antall, type) => antall <= FL_PAKKE_MAKS[type]
  ? {kr: FL_FRAKT.liten, navn: "Norgespakke liten"} : {kr: FL_FRAKT.stor, navn: "Norgespakke stor"};
const FL_TYPER = {hylle10:"Til hylla, 10 cm", hylle12:"Til hylla, 12 cm", vegg:"Til veggen, 12 cm, flate"};
const FL_FIL = {"Æ":"AE","Ø":"OE","Å":"AA"};
const FL_SERIE = {"PLA Matte":"Matte","PLA Basic":"Blanke","PLA Pure":"Pure","PLA Silk+":"Silke","PLA Translucent":"Gjennomskinnelige","PLA Marble":"Marmor","PLA Wood":"Tre","PLA Glow":"Selvlysende"};
/* Utgangsmiks: pastell og farger som popper, bare farger på lager */
const FL_MIKS = [11201, 11601, 11400, 10204, 11700, 11502, 11300, 17200, 17600, 13507];

/* Lagerstatus: Google Sheets-arket «Fluffy lagerliste» (publisert som CSV) overstyrer JSON-filen.
   Kolonner: Serie, Farge, Kode, Hex, På lager, Kan bestilles. Tom URL = bruk bare JSON. */
const FL_LAGER_URL = "";
const flFarge = kode => FL_FARGER.find(f => f.kode === kode);
/* Tomas 12.12: alle farger vises. Ikke på lager = kan bestilles inn (lengre leveringstid). */
const flSynlig = f => true;
let flLager = FL_FARGER.filter(f => f.lager);
async function flHentLager(){
  if(!FL_LAGER_URL) return false;
  try{
    const r = await fetch(FL_LAGER_URL, {cache: "no-store"}); if(!r.ok) return false;
    const rader = (await r.text()).trim().split(/\r?\n/).map(l => l.split(","));
    const hode = rader.shift().map(h => h.trim().toLowerCase());
    const iK = hode.indexOf("kode"), iL = hode.indexOf("på lager"), iB = hode.indexOf("kan bestilles");
    if(iK < 0 || iL < 0) return false;
    const ja = v => /^(true|sann|ja|x|1)$/i.test((v || "").trim());
    for(const rad of rader){
      const f = flFarge(+rad[iK]); if(!f) continue;
      f.lager = ja(rad[iL]); f.bestilles = !f.lager;
    }
    flLager = FL_FARGER.filter(f => f.lager);
    return true;
  }catch(e){ return false; }
}
/* Første synlige farge å falle tilbake på hvis en valgt farge blir skjult */
const flReserve = () => (FL_MIKS.map(flFarge).find(f => f && f.lager) || flLager[0] || FL_FARGER.find(flSynlig)).kode;

/* ---------- farging av Blender-bildene ---------- */
const flBilder = {};
const flSett = () => document.querySelector("input[name=fl-type]:checked").value === "vegg" ? "vegg" : "hylle";
function flLast(b, sett){
  const k = sett + b;
  if(!flBilder[k]){
    flBilder[k] = new Promise((ok, feil) => {
      const im = new Image(); im.onload = () => ok(im); im.onerror = feil;
      im.src = "/bilder/fluffy/" + sett + "/" + (FL_FIL[b] || b) + ".webp";
    });
  }
  return flBilder[k];
}
const flCache = {};
async function flFarget(b, f){
  const sett = flSett(), nokkel = sett + b + f.kode;
  if(flCache[nokkel]) return flCache[nokkel];
  const im = await flLast(b, sett);
  const c = document.createElement("canvas"); c.width = im.naturalWidth; c.height = im.naturalHeight;
  const x = c.getContext("2d"); x.drawImage(im, 0, 0);
  const d = x.getImageData(0, 0, c.width, c.height), p = d.data;
  const h = parseInt(f.hex.slice(1), 16), R = h >> 16, G = h >> 8 & 255, B = h & 255;
  const lum = (0.299*R + 0.587*G + 0.114*B) / 255;
  const glans = f.serie === "PLA Silk+" ? 0.5 : f.serie === "PLA Matte" ? 0.2 : 0.35;
  const alfa = f.serie === "PLA Translucent" ? 0.82 : 1;
  for(let i = 0; i < p.length; i += 4){
    if(!p[i+3]) continue;
    const s = p[i] / 212;                       /* lys/skygge fra Blender, 1 = flate i fullt lys */
    const lys = Math.max(0, s - 0.97) * 255 * glans * 3 + (1 - lum) * 38 * Math.max(0, s - 0.8);
    p[i]   = Math.min(255, R * Math.min(s, 1.05) + lys);
    p[i+1] = Math.min(255, G * Math.min(s, 1.05) + lys);
    p[i+2] = Math.min(255, B * Math.min(s, 1.05) + lys);
    p[i+3] = p[i+3] * alfa;
  }
  x.putImageData(d, 0, 0);
  return flCache[nokkel] = c.toDataURL();
}

/* ---------- tilstand ---------- */
const fl = {
  tekst: "EMMA",
  modus: "hver",          /* "hver" = egen farge per bokstav, "alle" = én farge */
  felles: 11201,
  farger: [],             /* fargekode per bokstavposisjon (uten mellomrom) */
  valgt: 0                /* hvilken bokstav som får neste farge */
};
const flRen = t => t.toUpperCase().replace(/[^A-ZÆØÅ ]/g, "").slice(0, 14);
const flBokstaver = () => [...fl.tekst].filter(b => b !== " ");
function flFyll(){
  const n = flBokstaver().length;
  const miks = FL_MIKS.filter(k => flFarge(k).lager);
  while(fl.farger.length < n) fl.farger.push(miks.length ? miks[fl.farger.length % miks.length] : flReserve());
  fl.farger = fl.farger.map(k => flSynlig(flFarge(k)) ? k : flReserve());
  if(!flSynlig(flFarge(fl.felles))) fl.felles = flReserve();
  fl.farger.length = n;
  if(fl.valgt >= n) fl.valgt = Math.max(0, n - 1);
}
const flFargeFor = i => flFarge(fl.modus === "alle" ? fl.felles : fl.farger[i]);

/* ---------- tegning ---------- */
let flTegnNr = 0;
async function flTegn(){
  const nr = ++flTegnNr, hylle = document.getElementById("fl-hylle");
  const type = document.querySelector("input[name=fl-type]:checked").value;
  hylle.classList.toggle("vegg", type === "vegg");
  let i = 0;
  const deler = await Promise.all([...fl.tekst].map(async b => {
    if(b === " ") return `<span class="fl-mellom" aria-hidden="true"></span>`;
    const idx = i++, f = flFargeFor(idx), src = await flFarget(b, f);
    const aktiv = fl.modus === "hver" && idx === fl.valgt;
    return `<button type="button" class="fl-b${aktiv ? " aktiv" : ""}" data-i="${idx}" title="${b}: ${f.navn}" aria-label="Bokstav ${b}, ${f.navn}${fl.modus === "hver" ? ". Trykk for å velge farge" : ""}"><img src="${src}" alt=""></button>`;
  }));
  if(nr !== flTegnNr) return;
  hylle.innerHTML = deler.join("") || `<span class="fl-tom">Skriv et navn</span>`;
  hylle.querySelectorAll("img").forEach(im => im.complete || im.addEventListener("load", flSkaler, {once: true}));
  flSkaler();
}
/* bokstavhøyde så hele navnet får plass uten å bli klemt */
function flSkaler(){
  const hylle = document.getElementById("fl-hylle"), imgs = [...hylle.querySelectorAll(".fl-b img")];
  if(!imgs.length) return;
  const mellom = hylle.querySelectorAll(".fl-mellom").length;
  const bredde = hylle.clientWidth - 28 - imgs.length * 3;
  const forhold = imgs.reduce((sum, im) => sum + (im.naturalWidth / im.naturalHeight || 0.8), 0) + mellom * 0.3;
  hylle.style.setProperty("--fl-h", Math.max(16, Math.min(130, bredde / forhold)) + "px");
}
window.addEventListener("resize", flSkaler);

function flPalett(){
  const grupper = {};
  for(const f of FL_FARGER.filter(flSynlig)){ const g = f.lager ? f.serie : "bestilles"; (grupper[g] = grupper[g] || []).push(f); }
  const prikk = f => `<button type="button" class="fl-prikk${f.serie === "PLA Translucent" ? " gjennom" : ""}${f.serie === "PLA Silk+" ? " silke" : ""}" data-kode="${f.kode}" style="--c:${f.hex}" title="${f.navn} · ${f.serie}" aria-label="${f.navn}, ${f.serie}${f.lager ? "" : ", bestilles inn"}"></button>`;
  const rekke = ["PLA Matte","PLA Pure","PLA Basic","PLA Silk+","PLA Translucent","PLA Marble","PLA Wood","PLA Glow"];
  let html = rekke.filter(s => grupper[s]).map(s => `<div class="fl-gruppe"><span class="fl-gnavn">${FL_SERIE[s]}</span><div class="fl-prikker">${grupper[s].map(prikk).join("")}</div></div>`).join("");
  if(grupper.bestilles) html += `<details class="fl-mer" open><summary>Ikke på lager – kan bestilles inn (${grupper.bestilles.length})</summary><p class="fl-note">Disse fargene er ikke på lager nå. De bestilles fra Bambu Lab, så leveringstiden blir lengre. Du får dato i ordrebekreftelsen.</p><div class="fl-prikker">${grupper.bestilles.map(prikk).join("")}</div></details>`;
  document.getElementById("fl-palett").innerHTML = html;
}

function flOppdater(){
  flFyll();
  const type = document.querySelector("input[name=fl-type]:checked").value;
  const bokst = flBokstaver(), antall = bokst.length;
  document.querySelectorAll("#fl-palett .fl-prikk").forEach(el => {
    const k = +el.dataset.kode, på = fl.modus === "alle" ? k === fl.felles : k === fl.farger[fl.valgt];
    el.classList.toggle("på", på); el.setAttribute("aria-pressed", på);
  });
  const aktiv = flFargeFor(fl.modus === "alle" ? 0 : fl.valgt);
  document.getElementById("fl-hint").textContent = fl.modus === "hver"
    ? (antall ? `Velg farge til «${bokst[fl.valgt]}». Trykk på en bokstav i bildet for å bytte bokstav.` : "")
    : "Fargen brukes på hele navnet.";
  document.getElementById("fl-fargenavn").innerHTML = aktiv ? `<b>${aktiv.navn}</b> · ${aktiv.serie}${aktiv.lager ? "" : " · bestilles inn (lengre leveringstid)"}` : "";
  document.getElementById("fl-info").textContent = `${antall} ${antall === 1 ? "bokstav" : "bokstaver"} · ${FL_TYPER[type]}`;
  const frakt = flFrakt(antall, type), sum = flPris(antall, type);
  document.getElementById("fl-pris").textContent = antall ? kr(sum) : "";
  document.getElementById("fl-frakt").textContent = antall ? `Frakt med Posten: ${kr(frakt.kr)} (${frakt.navn}) · Totalt ${kr(sum + frakt.kr)}` : "";
  const timer = antall * 4, dogn = Math.ceil(timer / 24);
  document.getElementById("fl-tid").textContent = antall ? `Hver bokstav printes for seg og tar ca. 4 timer, så dette navnet tar ca. ${timer} timer å lage${timer > 24 ? ` (ca. ${dogn} døgn)` : ""} før det sendes.` : "";
  const pp = FL_PRIS[type]; document.getElementById("fl-prisinfo").textContent = `${pp[0]} kr per bokstav, ${pp[1]} kr per bokstav fra 6 bokstaver. Endelig pris og frakt står i ordrebekreftelsen.`;
  const bestilles = bokst.some((b, i) => !flFargeFor(i).lager);
  document.getElementById("fl-bestillesinfo").hidden = !bestilles;
  /* bestillingslenke */
  const linjer = fl.modus === "alle"
    ? [`Farge: ${aktiv ? aktiv.navn + " (" + aktiv.serie + ")" : ""}`]
    : ["Farger:", ...bokst.map((b, i) => { const f = flFargeFor(i); return `  ${i + 1}. ${b} – ${f.navn} (${f.serie})${f.lager ? "" : " – bestilles inn"}`; })];
  const onske = document.getElementById("fl-onske").value.trim();
  const tekst = `Fluffy bokstaver\nTekst: ${fl.tekst.trim()}\nAntall bokstaver: ${antall}\nVariant: ${FL_TYPER[type]}\n${linjer.join("\n")}${onske ? "\nØnsker en farge som ikke står i listen: " + onske : ""}\nPris: ${kr(sum)}\nFrakt: ${kr(frakt.kr)} (${frakt.navn})\nTotalt: ${kr(sum + frakt.kr)}\n\nØnsket leveringsdato: `;
  document.getElementById("fl-bestill").href = "/?bestilling=" + encodeURIComponent(tekst) + "#bestill";
  flTegn();
}

{
  flPalett();
  const tekstEl = document.getElementById("fl-tekst"), feil = document.getElementById("fl-feil");
  tekstEl.addEventListener("input", () => {
    const raw = tekstEl.value.toUpperCase(), ren = flRen(raw);
    feil.hidden = raw.replace(/[^A-ZÆØÅ ]/g, "") === raw;
    if(!feil.hidden) feil.textContent = "Bare bokstaver kan brukes. Tall og tegn skriver du i forespørselen.";
    fl.tekst = ren; flOppdater();
  });
  document.querySelectorAll("input[name=fl-type]").forEach(el => el.addEventListener("change", flOppdater));
  document.querySelectorAll("input[name=fl-modus]").forEach(el => el.addEventListener("change", () => {
    fl.modus = document.querySelector("input[name=fl-modus]:checked").value;
    if(fl.modus === "alle") fl.felles = fl.farger[fl.valgt] || fl.felles;
    flOppdater();
  }));
  document.getElementById("fl-palett").addEventListener("click", e => {
    const el = e.target.closest(".fl-prikk"); if(!el) return;
    const k = +el.dataset.kode;
    fl.endret = true;
    if(fl.modus === "alle") fl.felles = k;
    else { fl.farger[fl.valgt] = k; const n = flBokstaver().length; if(fl.valgt < n - 1) fl.valgt++; }
    flOppdater();
  });
  document.getElementById("fl-hylle").addEventListener("click", e => {
    const el = e.target.closest(".fl-b"); if(!el || fl.modus !== "hver") return;
    fl.valgt = +el.dataset.i; flOppdater();
  });
  document.getElementById("fl-bland").addEventListener("click", () => {
    const pool = flLager.filter(f => ["PLA Matte","PLA Pure","PLA Basic","PLA Silk+"].includes(f.serie) && !/Black|Charcoal|Brown|Chocolate|Cocoa|White|Silver|Caramel|Latte|Terracotta/.test(f.navn));
    const sm = [...pool].sort(() => Math.random() - 0.5);
    fl.endret = true; fl.modus = "hver"; document.querySelector("input[name=fl-modus][value=hver]").checked = true;
    fl.farger = flBokstaver().map((_, i) => sm[i % sm.length].kode);
    flOppdater();
  });
  document.getElementById("fl-onske").addEventListener("input", flOppdater);
  flOppdater();
  flHentLager().then(ok => { if(ok){ if(!fl.endret) fl.farger = []; flPalett(); flOppdater(); } });
}
