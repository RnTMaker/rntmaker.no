# -*- coding: utf-8 -*-
"""Bygger undersidene til rntmaker.no som ren HTML.

Kjør:  python3 bygg.py
Rediger produktdata i PRODUKTER og tekstene i sidene under, og kjør på nytt.
Alt innhold havner i HTML-en, slik at søkemotorer og KI-tjenester kan lese det
uten å kjøre JavaScript.
"""
import json, os, html
from datetime import date

DOMENE = "https://rntmaker.no"
I_DAG = date.today().isoformat()

ORG = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "@id": DOMENE + "/#org",
    "name": "RnT Maker",
    "url": DOMENE + "/",
    "description": "Lite design- og 3D-printverksted i Oslo. Egne design printet i PLA, PETG og TPU. Ferdige produkter, gratis filer og spesialbestilling.",
    "email": "rntmaker@gmail.com",
    "address": {"@type": "PostalAddress", "addressLocality": "Oslo", "addressCountry": "NO"},
    "areaServed": {"@type": "Country", "name": "Norge"},
    "sameAs": ["https://www.instagram.com/rntmaker/", "https://makerworld.com/en/@TomasT"],
}

RETUR = {
    "@type": "MerchantReturnPolicy",
    "applicableCountry": "NO",
    "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
    "merchantReturnDays": 14,
    "returnFees": "https://schema.org/ReturnFeesCustomerResponsibility",
}

SYKKEL = [
    {
        "slug": "bottle-secureloop",
        "navn": "Bottle Secureloop",
        "kort": "Sikring for flasken i BTA- eller BTS-holder",
        "pris": 199,
        "bilde": "bottle-secureloop.jpg",
        "alt": "Bottle Secureloop, flaskesikring i PETG med strikk, montert på en flaskeholder",
        "fil": "https://makerworld.com/en/models/3296181-bottle-secureloop",
        "meta": "Bottle Secureloop holder flasken på plass i BTA- og BTS-holderen. PETG, 3 mm strikk, tre størrelser feste. 199 kr. Designet og printet i Oslo.",
        "ingress": "En liten sikring som holder flasken på plass i holderen mellom aerobarene (BTA) eller bak setet (BTS). Flasken blir sittende når veien er humpete, og du får den ut med én hånd.",
        "fakta": [("Pris", "199 kr"), ("Materiale", "PETG"), ("Feste", "Tre størrelser"), ("Strikk", "3 mm"), ("Print selv", "Gratis fil på MakerWorld")],
        "tekst": [
            "Flasker kan sprette ut av holderen på humper, kumlokk og skjøter i asfalten. En mistet flaske koster væske på langturen og kan gi straff i konkurranse.",
            "Bottle Secureloop er printet i PETG, som tåler sol, regn og varme bedre enn PLA. Den kommer med tre størrelser feste og en strikk på 3 mm.",
        ],
        "passer": ["Triatlon og tempo med flaske mellom aerobarene (BTA)", "Flaskeholder bak setet (BTS)", "Langturer på dårlig vei"],
        "faq": [
            ("Hvilke flaskeholdere passer den på?", "Den er laget for vanlige flaskeholdere i BTA- og BTS-oppsett, og kommer med tre størrelser feste."),
            ("Hva er den laget av?", "PETG, med en strikk på 3 mm."),
            ("Kan jeg printe den selv?", "Ja. Filen ligger gratis på MakerWorld."),
            ("Kan jeg returnere den?", "Ja. Du har 14 dagers angrerett på ferdige produkter fra butikken."),
        ],
        "relatert": ["dare-tsrf-bta", "hjulstotte-rulle"],
    },
    {
        "slug": "dare-tsrf-bta",
        "navn": "Dare TSRf BTA",
        "kort": "Flaskeholderfeste mellom aerobarene",
        "pris": 590,
        "bilde": "dare-tsrf-bta.jpg",
        "alt": "Dare TSRf BTA, 3D-printet feste for flaskeholder mellom aerobarene",
        "fil": "https://makerworld.com/en/models/3296053-dare-tsrf-bta",
        "meta": "Feste for flaskeholder mellom aerobarene på Dare TSRf. Universelle hull for flaskeholderskruer, PETG med M5-muttere. 590 kr.",
        "ingress": "Et feste som setter flaskeholderen mellom aerobarene på Dare TSRf. Hullene er universelle, så du kan skru på flaskeholderen du allerede har.",
        "fakta": [("Pris", "590 kr"), ("Materiale", "PETG"), ("Muttere", "Innpressede M5"), ("Flaskeholder", "Universelle skruehull"), ("Testet med", "Profile Design RM-10"), ("Print selv", "Gratis fil på MakerWorld")],
        "tekst": [
            "Festet er laget for cockpiten på Dare TSRf. Hullåpningene for flaskeholderen er universelle, så de passer skruehullene på vanlige flaskeholdere.",
            "Det er printet i PETG med innpressede M5-muttere. Jeg har testet det med Profile Design RM-10.",
        ],
        "passer": ["Dare TSRf med aerobarer", "Triatlon og tempo der flasken skal sitte foran", "Deg som vil bruke flaskeholderen du allerede har"],
        "faq": [
            ("Passer flaskeholderen min?", "Ja, så lenge den har vanlige skruehull. Hullåpningene i festet er universelle."),
            ("Hva er det testet med?", "Profile Design RM-10."),
            ("Passer det andre sykler enn Dare TSRf?", "Festet er laget for Dare TSRf. Skriv hvilken sykkel og cockpit du har i bestillingen, så sjekker jeg målene."),
            ("Kan jeg printe det selv?", "Ja. Filen ligger gratis på MakerWorld."),
        ],
        "relatert": ["bottle-secureloop", "hjulstotte-rulle"],
    },
    {
        "slug": "hjulstotte-rulle",
        "navn": "Hjulstøtte for rulle",
        "kort": "Støtte for forhjulet når sykkelen står på rulle",
        "pris": None,
        "bilde": "hjulstativ-svart.jpg",
        "bilde2": "hjulstativ-lys.jpg",
        "alt": "Svart hjulstøtte for rulle med RnT Maker-logo, med forhjulet til en landeveissykkel",
        "alt2": "Lys hjulstøtte for rulle med forhjulet til en landeveissykkel",
        "fil": None,
        "meta": "Hjulstøtte for forhjulet når sykkelen står på rulle. For landeveishjul med dekk opp til 29 mm. Lys, eller svart med RnT Maker-logo.",
        "ingress": "En støtte for forhjulet når sykkelen står på rulle innendørs. Den holder hjulet stødig og i riktig høyde.",
        "fakta": [("Pris", "Ta kontakt for pris"), ("Dekk", "Landeveishjul opp til 29 mm"), ("Farger", "Lys, eller svart med RnT Maker-logo")],
        "tekst": [
            "Hjulstøtten er tilpasset landeveishjul med dekk opp til 29 mm. Den finnes i en lys utgave og i svart med RnT Maker-logo.",
        ],
        "passer": ["Innendørs trening på rulle", "Landeveissykler med dekk opp til 29 mm"],
        "faq": [
            ("Hvilke dekk passer den til?", "Landeveishjul med dekk opp til 29 mm."),
            ("Hvilke farger finnes?", "Lys, eller svart med RnT Maker-logo."),
            ("Hva koster den?", "Ta kontakt, så får du pris og frakt før noe er bindende."),
        ],
        "relatert": ["bottle-secureloop", "dare-tsrf-bta"],
    },
]

KAT_SYKKEL = {"navn": "Sykkel og triatlon", "url": "/sykkel-og-triatlon/"}

e = html.escape


def kr(n):
    return f"{n:,}".replace(",", " ") + " kr"


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"


def brodsmuler(ledd):
    """ledd: liste av (navn, url) – siste er gjeldende side."""
    li = []
    for i, (navn, url) in enumerate(ledd):
        if i < len(ledd) - 1:
            li.append(f'<li><a href="{url}">{e(navn)}</a></li>')
        else:
            li.append(f'<li aria-current="page">{e(navn)}</li>')
    data = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMENE + u} for i, (n, u) in enumerate(ledd)
        ],
    }
    return f'<nav class="crumbs" aria-label="Brødsmuler"><ol>{"".join(li)}</ol></nav>', jsonld(data)


def faq_html(faq):
    deler = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq)
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq
        ],
    }
    return f'<div class="faq">{deler}</div>', jsonld(data)


def side(sti, tittel, beskrivelse, bilde, innhold, ekstra_ld="", ekstra_js=""):
    url = DOMENE + sti
    og_bilde = DOMENE + "/bilder/" + bilde
    doc = f"""<!DOCTYPE html>
<html lang="nb">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(tittel)}</title>
<meta name="description" content="{e(beskrivelse)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(tittel)}">
<meta property="og:description" content="{e(beskrivelse)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_bilde}">
<meta property="og:locale" content="nb_NO">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Fredoka:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/stil.css">
{jsonld(ORG)}
{ekstra_ld}
</head>
<body class="page">
<a class="skip" href="#innhold">Hopp til innhold</a>
<header class="top">
  <div class="wrap">
    <a href="/" class="logo" aria-label="RnT Maker, til forsiden"><span><span class="r">R</span><span class="n">n</span><span class="t">T</span></span><span class="m">Maker</span></a>
    <button class="menu-btn" aria-expanded="false" aria-controls="nav">Meny</button>
    <nav class="nav" id="nav" aria-label="Hovedmeny">
      <a href="/#kategorier">Butikk</a>
      <a href="/fluffy-bokstaver/">Fluffy bokstaver</a>
      <a href="/sykkel-og-triatlon/">Sykkel og triatlon</a>
      <a href="/#vilkar">Vilkår</a>
      <a href="/#bestill" class="nav-cta">Bestill</a>
    </nav>
  </div>
</header>
<main id="innhold">
{innhold}
</main>
<footer>
  <div class="wrap">
    <div>
      <strong>RnT Maker</strong>
      Design og 3D-printing i Oslo. Sendes med Posten/Bring i hele Norge.<br>
      <a href="mailto:rntmaker@gmail.com">rntmaker@gmail.com</a>
    </div>
    <div>
      <strong>Butikk</strong>
      <ul>
        <li><a href="/fluffy-bokstaver/">Fluffy bokstaver</a></li>
        <li><a href="/sykkel-og-triatlon/">Sykkel og triatlon</a></li>
        <li><a href="/#kategorier">Alle kategorier</a></li>
      </ul>
    </div>
    <div>
      <strong>Info</strong>
      <ul>
        <li><a href="/#vilkar">Kjøpsvilkår</a></li>
        <li><a href="/#bestill">Spesialbestilling</a></li>
        <li><a href="https://www.instagram.com/rntmaker/" rel="noopener" target="_blank">Instagram</a></li>
        <li><a href="https://makerworld.com/en/@TomasT/upload" rel="noopener" target="_blank">MakerWorld</a></li>
      </ul>
    </div>
    <p class="small-print">© {date.today().year} RnT Maker</p>
  </div>
</footer>
<script>
const mb=document.querySelector(".menu-btn"),nav=document.getElementById("nav");
mb.addEventListener("click",()=>{{const o=nav.classList.toggle("open");mb.setAttribute("aria-expanded",o);}});
{ekstra_js}
</script>
</body>
</html>
"""
    mappe = sti.strip("/")
    os.makedirs(mappe, exist_ok=True)
    with open(os.path.join(mappe, "index.html"), "w", encoding="utf-8") as f:
        f.write(doc)
    return sti


def bestill_lenke(tekst):
    from urllib.parse import quote
    return "/?bestilling=" + quote(tekst) + "#bestill"


def produktside(p):
    sti = f"{KAT_SYKKEL['url']}{p['slug']}/"
    crumbs, crumbs_ld = brodsmuler([("Forside", "/"), (KAT_SYKKEL["navn"], KAT_SYKKEL["url"]), (p["navn"], sti)])
    faq, faq_ld = faq_html(p["faq"])
    fakta = "".join(f"<li><b>{e(k)}</b>{e(v)}</li>" for k, v in p["fakta"])
    tekst = "".join(f"<p>{e(t)}</p>" for t in p["tekst"])
    passer = "".join(f"<li>{e(t)}</li>" for t in p["passer"])
    if p["pris"]:
        kjop = f'<div class="buy"><span class="price">{kr(p["pris"])}</span><a class="btn" href="{bestill_lenke("Jeg vil bestille: " + p["navn"] + chr(10) + "Antall: 1" + chr(10) + "Farge: ")}">Bestill</a></div><p class="fl-note">Frakt kommer i tillegg og står i ordrebekreftelsen. Du betaler med Vipps når du har godtatt den.</p>'
    else:
        kjop = f'<div class="buy"><span class="price">Ta kontakt for pris</span><a class="btn" href="{bestill_lenke("Jeg vil gjerne ha pris på: " + p["navn"] + chr(10) + "Farge (lys eller svart): " + chr(10) + "Dekkbredde: ")}">Spør om pris</a></div><p class="fl-note">Du får pris og frakt i en ordrebekreftelse før noe er bindende.</p>'
    fil = f'<p><a class="file-link" href="{p["fil"]}" rel="noopener" target="_blank">Print selv: gratis fil på MakerWorld</a></p>' if p.get("fil") else ""
    ekstra_bilde = ""
    if p.get("bilde2"):
        ekstra_bilde = f'<div class="prod-img" style="margin-top:16px"><img src="/bilder/{p["bilde2"]}" alt="{e(p["alt2"])}" loading="lazy"></div>'
    rel = [q for q in SYKKEL if q["slug"] in p["relatert"]]
    relatert = "".join(
        f'<a class="item" href="{KAT_SYKKEL["url"]}{q["slug"]}/" style="text-decoration:none"><div class="item-img"><img src="/bilder/{q["bilde"]}" alt="{e(q["alt"])}" loading="lazy"></div><div class="item-body"><h3>{e(q["navn"])}</h3><p>{e(q["kort"])}</p><span class="price">{kr(q["pris"]) if q["pris"] else "Ta kontakt for pris"}</span></div></a>'
        for q in rel
    )
    innhold = f"""
<div class="wrap">{crumbs}</div>
<section>
  <div class="wrap prod">
    <div>
      <div class="prod-img"><img src="/bilder/{p['bilde']}" alt="{e(p['alt'])}" width="800" height="1000"></div>
      {ekstra_bilde}
    </div>
    <div>
      <h1 style="font-variation-settings:'wdth' 115;font-weight:800;font-size:clamp(2rem,4.4vw,3.2rem);line-height:1.02;letter-spacing:-.02em;margin:0">{e(p['navn'])}</h1>
      <p class="lead">{e(p['ingress'])}</p>
      {kjop}
      {fil}
      <ul class="facts" style="margin-top:24px">{fakta}</ul>
    </div>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap prose">
    <h2 style="font-size:1.8rem">Om produktet</h2>
    {tekst}
    <h2 style="font-size:1.8rem;margin-top:32px">Passer for</h2>
    <ul>{passer}</ul>
    <h2 style="font-size:1.8rem;margin-top:32px">Slik bestiller du</h2>
    <p>Trykk på knappen over og send forespørselen. Du får en ordrebekreftelse med totalpris, frakt og leveringstid på e-post. Ingenting er bindende før du har godtatt den. Du betaler med Vipps, og varen sendes med Posten/Bring innen 3–5 virkedager.</p>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap">
    <h2 style="font-size:1.8rem;margin-bottom:8px">Spørsmål og svar</h2>
    {faq}
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap">
    <h2 style="font-size:1.8rem;margin-bottom:20px">Mer til sykkelen</h2>
    <div class="related">{relatert}</div>
  </div>
</section>
"""
    prod_ld = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": p["navn"],
        "description": p["ingress"],
        "image": [DOMENE + "/bilder/" + p["bilde"]] + ([DOMENE + "/bilder/" + p["bilde2"]] if p.get("bilde2") else []),
        "brand": {"@type": "Brand", "name": "RnT Maker"},
        "url": DOMENE + sti,
    }
    mat = dict(p["fakta"]).get("Materiale")
    if mat:
        prod_ld["material"] = mat
    if p["pris"]:
        prod_ld["offers"] = {
            "@type": "Offer",
            "url": DOMENE + sti,
            "price": str(p["pris"]),
            "priceCurrency": "NOK",
            "availability": "https://schema.org/MadeToOrder",
            "seller": {"@id": DOMENE + "/#org"},
            "hasMerchantReturnPolicy": RETUR,
        }
    tittel = f"{p['navn']}, 3D-printet i Norge | RnT Maker"
    return side(sti, tittel, p["meta"], p["bilde"], innhold, crumbs_ld + "\n" + faq_ld + "\n" + jsonld(prod_ld))


def kategoriside():
    sti = KAT_SYKKEL["url"]
    crumbs, crumbs_ld = brodsmuler([("Forside", "/"), (KAT_SYKKEL["navn"], sti)])
    kort = "".join(
        f'<a class="item" href="{sti}{p["slug"]}/" style="text-decoration:none"><div class="item-img"><img src="/bilder/{p["bilde"]}" alt="{e(p["alt"])}" loading="lazy"></div><div class="item-body"><h3>{e(p["navn"])}</h3><p>{e(p["kort"])}</p><div class="item-foot"><span class="price">{kr(p["pris"]) if p["pris"] else "Ta kontakt for pris"}</span><span class="btn small">Se produktet</span></div></div></a>'
        for p in SYKKEL
    )
    faq_liste = [
        ("Hva er utstyret laget av?", "Utstyret som sitter på sykkelen ute, er printet i PETG. Det tåler sol, regn og varme bedre enn PLA."),
        ("Kan jeg printe utstyret selv?", "Bottle Secureloop og Dare TSRf BTA ligger som gratis filer på MakerWorld."),
        ("Hvor sender dere?", "Med Posten/Bring i hele Norge. Ferdige varer sendes innen 3–5 virkedager etter betaling."),
        ("Trenger du noe annet til sykkelen?", "Send en forespørsel med bilde og mål, så får du forslag og pris før noe printes."),
    ]
    faq, faq_ld = faq_html(faq_liste)
    innhold = f"""
<div class="wrap">{crumbs}</div>
<div class="page-head"><div class="wrap">
  <h1>Sykkel og triatlon</h1>
  <p class="lead">Sykkelutstyr jeg har designet og testet: flaskesikring, feste for flaskeholder mellom aerobarene og hjulstøtte til rulletrening. Designet og printet i Oslo.</p>
</div></div>
<section>
  <div class="wrap"><div class="grid">{kort}</div></div>
</section>
<section style="padding-top:0">
  <div class="wrap">
    <h2 style="font-size:1.8rem;margin-bottom:8px">Spørsmål og svar</h2>
    {faq}
  </div>
</section>
"""
    liste_ld = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": DOMENE + sti + p["slug"] + "/", "name": p["navn"]} for i, p in enumerate(SYKKEL)
        ],
    }
    return side(
        sti,
        "Sykkel og triatlon: flaskesikring og BTA-feste | RnT Maker",
        "3D-printet sykkelutstyr designet i Oslo: Bottle Secureloop (199 kr), Dare TSRf BTA (590 kr) og hjulstøtte for rulle. PETG, gratis filer på MakerWorld.",
        "bottle-secureloop.jpg",
        innhold,
        crumbs_ld + "\n" + faq_ld + "\n" + jsonld(liste_ld),
    )


def fluffyside():
    sti = "/fluffy-bokstaver/"
    crumbs, crumbs_ld = brodsmuler([("Forside", "/"), ("Fluffy bokstaver", sti)])
    PRIS = {"hylle10": (50, 45), "hylle12": (55, 50), "vegg": (50, 45)}

    def navnpris(n, t):
        return n * PRIS[t][1 if n >= 6 else 0]

    eksempler = ""
    for navn in ["EMMA", "NOAH", "OLIVIA", "JOHANNES"]:
        n = len(navn)
        eksempler += f"<tr><td>{navn}</td><td>{n}</td><td>{kr(navnpris(n,'hylle10'))}</td><td>{kr(navnpris(n,'hylle12'))}</td><td>{kr(navnpris(n,'vegg'))}</td><td>ca. {n*4} timer</td></tr>"
    faq_liste = [
        ("Hva koster Fluffy bokstaver?", "Til hylla, 10 cm: 50 kr per bokstav. Til hylla, 12 cm: 55 kr per bokstav. Til veggen: 50 kr per bokstav. Fra 6 bokstaver går prisen ned 5 kr per bokstav. Frakt kommer i tillegg."),
        ("Hvor lang tid tar det?", "Hver bokstav printes for seg og tar ca. 4 timer. Et navn på fire bokstaver tar dermed ca. 16 timer å lage før det sendes."),
        ("Hvilke bokstaver kan jeg velge?", "Alle bokstaver fra A til Å, også Æ, Ø og Å. Mellomrom er gratis. Tall og tegn kan du spørre om i bestillingen."),
        ("Hva er bokstavene laget av?", "PLA, i myke pastellfarger. Du kan velge mellom 8 farger i kalkulatoren."),
        ("Hvordan henger jeg opp veggbokstavene?", "Veggbokstavene er 12 cm høye og flate på baksiden, og henges opp med dobbeltsidig teip."),
        ("Har jeg angrerett?", "Nei. Navnebokstaver lages etter dine ønsker, og angreretten gjelder derfor ikke. Du får ordrebekreftelse med totalpris og frakt før noe er bindende."),
        ("Hvor sender dere?", "Med Posten/Bring i hele Norge."),
    ]
    faq, faq_ld = faq_html(faq_liste)
    innhold = f"""
<div class="wrap">{crumbs}</div>
<div class="page-head"><div class="wrap">
  <h1>Fluffy bokstaver</h1>
  <p class="lead">Myke, ballongformede bokstaver med navnet du vil ha. Stående til hylla, eller flate til veggen. Fra 50 kr per bokstav, og 45 kr per bokstav fra 6 bokstaver. Designet og printet i Oslo.</p>
</div></div>

<section id="fluffy" class="fluffy" style="padding-top:32px">
  <div class="wrap">
    <h2 style="font-size:1.8rem;margin-bottom:20px">Lag navnet ditt</h2>
    <div class="fl-grid">
      <div class="fl-preview" aria-live="polite">
        <div id="fl-svg"></div>
        <div class="fl-meta"><span id="fl-info"></span><b id="fl-pris"></b></div>
        <p class="fl-note" id="fl-prisinfo"></p>
        <p class="fl-note" id="fl-tid"></p>
      </div>
      <form class="fl-form" id="fl-form" onsubmit="return false">
        <fieldset>
          <legend>Hvor skal bokstavene stå?</legend>
          <div class="valg">
            <label><input type="radio" name="fl-type" value="hylle10" checked><span><b>Til hylla</b><small>10 cm høye, stående · 50 kr/bokstav</small></span></label>
            <label><input type="radio" name="fl-type" value="hylle12"><span><b>Til hylla</b><small>12 cm høye, stående · 55 kr/bokstav</small></span></label>
            <label><input type="radio" name="fl-type" value="vegg"><span><b>Til veggen</b><small>12 cm høye, flate · 50 kr/bokstav</small></span></label>
          </div>
        </fieldset>
        <div class="field">
          <label for="fl-tekst">Navn eller ord</label>
          <input id="fl-tekst" maxlength="14" autocomplete="off" value="EMMA" spellcheck="false">
          <p class="fl-note">Alle bokstaver A–Å, også Æ, Ø og Å. Mellomrom er gratis.</p>
          <p class="fl-feil" id="fl-feil" hidden></p>
        </div>
        <fieldset>
          <legend>Farge</legend>
          <div class="farger" id="fl-farger"></div>
          <p class="fl-note" id="fl-fargenavn"></p>
        </fieldset>
        <div><a class="btn" id="fl-bestill" href="/#bestill">Bestill dette navnet</a></div>
        <p class="fl-note">Du får ordrebekreftelse med totalpris, frakt og leveringstid på e-post før noe er bindende. Navnebokstaver lages etter dine ønsker, og angreretten gjelder derfor ikke.</p>
      </form>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2 style="font-size:1.8rem;margin-bottom:20px">Størrelser og priser</h2>
    <table class="tbl">
      <thead><tr><th>Variant</th><th>Høyde</th><th>Per bokstav</th><th>Fra 6 bokstaver</th></tr></thead>
      <tbody>
        <tr><td>Til hylla, stående</td><td>10 cm</td><td>50 kr</td><td>45 kr</td></tr>
        <tr><td>Til hylla, stående</td><td>12 cm</td><td>55 kr</td><td>50 kr</td></tr>
        <tr><td>Til veggen, flate (henges med dobbeltsidig teip)</td><td>12 cm</td><td>50 kr</td><td>45 kr</td></tr>
      </tbody>
    </table>
    <p class="fl-note" style="margin-top:10px">Frakt kommer i tillegg. Mellomrom er gratis.</p>

    <h2 style="font-size:1.8rem;margin:40px 0 20px">Hva koster et navn?</h2>
    <div style="overflow-x:auto">
    <table class="tbl">
      <thead><tr><th>Navn</th><th>Bokstaver</th><th>Hylle 10 cm</th><th>Hylle 12 cm</th><th>Vegg</th><th>Printtid</th></tr></thead>
      <tbody>{eksempler}</tbody>
    </table>
    </div>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap prose">
    <h2 style="font-size:1.8rem">Til hva?</h2>
    <p>Fluffy bokstaver passer som dåpsgave, til navnefest og bursdag, på barnerommet eller som skilt på døra. Hver bokstav printes for seg i PLA, i fargen du velger, og sendes med Posten/Bring.</p>
    <h2 style="font-size:1.8rem;margin-top:32px">Slik bestiller du</h2>
    <ol>
      <li>Skriv navnet, og velg variant og farge i kalkulatoren over.</li>
      <li>Trykk «Bestill dette navnet» og send forespørselen.</li>
      <li>Du får ordrebekreftelse med totalpris, frakt og leveringstid på e-post.</li>
      <li>Når du har godtatt og betalt med Vipps, printes bokstavene og sendes.</li>
    </ol>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <h2 style="font-size:1.8rem;margin-bottom:8px">Spørsmål og svar</h2>
    {faq}
  </div>
</section>
"""
    prod_ld = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": "Fluffy bokstaver",
        "description": "Ballongformede navnebokstaver i PLA, til hylla (10 eller 12 cm, stående) eller veggen (12 cm, flate). A–Z og ÆØÅ, 8 pastellfarger. Pris per bokstav.",
        "brand": {"@type": "Brand", "name": "RnT Maker"},
        "material": "PLA",
        "url": DOMENE + sti,
        "image": [DOMENE + "/bilder/fluffy-bokstaver.png"],
        "offers": {
            "@type": "AggregateOffer",
            "priceCurrency": "NOK",
            "lowPrice": "45",
            "highPrice": "55",
            "offerCount": "3",
            "availability": "https://schema.org/MadeToOrder",
            "seller": {"@id": DOMENE + "/#org"},
        },
    }
    js = open("fluffy.js", encoding="utf-8").read()
    return side(
        sti,
        "Fluffy bokstaver: navn til hylle og vegg | RnT Maker",
        "Ballongformede navnebokstaver til hylle eller vegg. Fra 50 kr per bokstav, 45 kr fra 6 bokstaver. A–Å, 8 pastellfarger. Se navnet ditt før du bestiller.",
        "fluffy-bokstaver.png",
        innhold,
        crumbs_ld + "\n" + faq_ld + "\n" + jsonld(prod_ld),
        js,
    )


def sitemap(stier):
    urls = "".join(
        f"  <url>\n    <loc>{DOMENE}{s}</loc>\n    <lastmod>{I_DAG}</lastmod>\n  </url>\n" for s in stier
    )
    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")


if __name__ == "__main__":
    stier = ["/"]
    stier.append(fluffyside())
    stier.append(kategoriside())
    for p in SYKKEL:
        stier.append(produktside(p))
    sitemap(stier)
    print("\n".join(stier))
