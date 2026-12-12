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
# Sett til True når Tomas har godkjent Fluffy-siden (venter på sjekk i Blender)
FLUFFY_LIVE = False
FLUFFY_URL = "/fluffy-bokstaver/" if FLUFFY_LIVE else "/#kategori-fluffy"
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

SPORT = [
    {
        "slug": "bottle-secureloop",
        "under": "triatlon",
        "navn": "Bottle Secureloop",
        "kort": "Sikring for flasken i BTA- eller BTS-holder",
        "pris": 199,
        "bilde": "bottle-secureloop.jpg",
        "alt": "Bottle Secureloop, flaskesikring i PETG med strikk, på korken til en sykkelflaske",
        "bilde2": "dare-tsrf-bta.jpg",
        "alt2": "To flasker i holder mellom aerobarene på en Dare TSRf, der Bottle Secureloop er testet",
        "fil": "https://makerworld.com/en/models/3296181-bottle-secureloop",
        "meta": "Bottle Secureloop holder flasken på plass i BTA- og BTS-holderen. Universelle hull, PETG, 3 mm strikk. 199 kr. Designet og printet i Oslo.",
        "ingress": "En liten sikring som holder flasken på plass i holderen mellom aerobarene (BTA) eller bak setet (BTS). Flasken blir sittende når veien er humpete, og du får den ut med én hånd.",
        "fakta": [("Pris", "199 kr"), ("Materiale", "PETG"), ("Feste", "Tre størrelser, universelle hull"), ("Strikk", "3 mm"), ("Testet på", "Dare TSRf med Profile Design RM-10"), ("Print selv", "Gratis fil på MakerWorld")],
        "tekst": [
            "Flasker kan sprette ut av holderen på humper, kumlokk og skjøter i asfalten. En mistet flaske koster væske på langturen og kan gi straff i konkurranse.",
            "Hullåpningene er universelle, så Bottle Secureloop passer skruehullene på vanlige flaskeholdere. Den kommer med tre størrelser feste og en strikk på 3 mm, og er printet i PETG, som tåler sol, regn og varme bedre enn PLA.",
            "Jeg har testet den på en Dare TSRf, med doble flaskeholdere fra Profile Design RM-10.",
        ],
        "passer": ["Triatlon og tempo med flaske mellom aerobarene (BTA)", "Flaskeholder bak setet (BTS)", "Langturer på dårlig vei"],
        "faq": [
            ("Passer den på flaskeholderen min?", "Ja, så lenge flaskeholderen har vanlige skruehull. Hullåpningene er universelle, og den kommer med tre størrelser feste."),
            ("Hva er den testet på?", "En Dare TSRf med doble flaskeholdere fra Profile Design RM-10."),
            ("Hva er den laget av?", "PETG, med en strikk på 3 mm."),
            ("Kan jeg printe den selv?", "Ja. Filen ligger gratis på MakerWorld."),
            ("Kan jeg returnere den?", "Ja. Du har 14 dagers angrerett på ferdige produkter fra butikken."),
        ],
    },
    {
        "slug": "hjulstotte-for-rulle",
        "under": "sykkel",
        "navn": "Hjulstøtte for rulle",
        "kort": "Støtte for forhjulet når sykkelen står på rulle",
        "pris": None,
        "bilde": "hjulstativ-svart.jpg",
        "bilde2": "hjulstativ-lys.jpg",
        "alt": "Svart hjulstøtte for rulle med RnT Maker-logo",
        "alt2": "Lys hjulstøtte for rulle",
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
    },
]
UNDER = {"sykkel": "Sykkel", "triatlon": "Triatlon"}
KAT = {"navn": "Sport", "url": "/sport/"}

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
      <a href="{FLUFFY_URL}">Fluffy bokstaver</a>
      <a href="/sport/">Sport</a>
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
        <li><a href="{FLUFFY_URL}">Fluffy bokstaver</a></li>
        <li><a href="/sport/">Sport</a></li>
        <li><a href="/#kategorier">Alle kategorier</a></li>
      </ul>
    </div>
    <div>
      <strong>Info</strong>
      <ul>
        <li><a href="/#vilkar">Kjøpsvilkår</a></li>
        <li><a href="/#bestill">Spesialbestilling</a></li>
        <li><a href="/blogg/">Blogg</a></li>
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
    sti = f"{KAT['url']}{p['under']}/{p['slug']}/"
    crumbs, crumbs_ld = brodsmuler([("Forside", "/"), (KAT["navn"], KAT["url"]), (UNDER[p["under"]], KAT["url"] + "#" + p["under"]), (p["navn"], sti)])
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
    rel = [q for q in SPORT if q["slug"] != p["slug"]]
    relatert = "".join(
        f'<a class="item" href="{KAT["url"]}{q["under"]}/{q["slug"]}/" style="text-decoration:none"><div class="item-img"><img src="/bilder/{q["bilde"]}" alt="{e(q["alt"])}" loading="lazy"></div><div class="item-body"><h3>{e(q["navn"])}</h3><p>{e(q["kort"])}</p><span class="price">{kr(q["pris"]) if q["pris"] else "Ta kontakt for pris"}</span></div></a>'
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
    <h2 style="font-size:1.8rem;margin-bottom:20px">Mer innen sport</h2>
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
    sti = KAT["url"]
    crumbs, crumbs_ld = brodsmuler([("Forside", "/"), (KAT["navn"], sti)])

    def kort(p):
        url = f'{sti}{p["under"]}/{p["slug"]}/'
        pris = kr(p["pris"]) if p["pris"] else "Ta kontakt for pris"
        return (f'<a class="item" href="{url}" style="text-decoration:none"><div class="item-img"><img src="/bilder/{p["bilde"]}" alt="{e(p["alt"])}" loading="lazy"></div>'
                f'<div class="item-body"><h3>{e(p["navn"])}</h3><p>{e(p["kort"])}</p><div class="item-foot"><span class="price">{pris}</span><span class="btn small">Se produktet</span></div></div></a>')

    deler = ""
    intro = {"sykkel": "Til trening på rulle innendørs.", "triatlon": "Til triatlon og tempo, testet på en Dare TSRf."}
    for u, navn in UNDER.items():
        varer = "".join(kort(p) for p in SPORT if p["under"] == u)
        deler += f'<section id="{u}" style="padding-top:24px"><div class="wrap"><h2 style="font-size:1.8rem">{navn}</h2><p class="sec-intro" style="margin-bottom:20px">{intro[u]}</p><div class="grid">{varer}</div></div></section>'
    faq_liste = [
        ("Hva er utstyret laget av?", "Bottle Secureloop er printet i PETG, som tåler sol, regn og varme bedre enn PLA."),
        ("Kan jeg printe utstyret selv?", "Bottle Secureloop ligger som gratis fil på MakerWorld."),
        ("Hvor sender dere?", "Med Posten/Bring i hele Norge. Ferdige varer sendes innen 3–5 virkedager etter betaling."),
        ("Trenger du noe annet til sykkelen?", "Send en forespørsel med bilde og mål, så får du forslag og pris før noe printes."),
    ]
    faq, faq_ld = faq_html(faq_liste)
    innhold = f"""
<div class="wrap">{crumbs}</div>
<div class="page-head"><div class="wrap">
  <h1>Sport</h1>
  <p class="lead">Utstyr til sykkel og triatlon som jeg har designet og testet. Designet og printet i Oslo.</p>
  <p style="margin-top:14px"><a class="btn small ghost" href="#sykkel">Sykkel</a> <a class="btn small ghost" href="#triatlon">Triatlon</a></p>
</div></div>
{deler}
<section style="padding-top:24px">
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
            {"@type": "ListItem", "position": i + 1, "url": DOMENE + sti + p["under"] + "/" + p["slug"] + "/", "name": p["navn"]} for i, p in enumerate(SPORT)
        ],
    }
    return side(
        sti,
        "Sport: utstyr til sykkel og triatlon | RnT Maker",
        "3D-printet sportsutstyr designet i Oslo: Bottle Secureloop flaskesikring til triatlon (199 kr) og hjulstøtte for rulle. Sendes i hele Norge.",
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
        ("Hva koster Fluffy bokstaver?", "Til hylla, 10 cm: 50 kr per bokstav. Til hylla, 12 cm: 55 kr per bokstav. Til veggen: 50 kr per bokstav. Fra 6 bokstaver går prisen ned 5 kr per bokstav. Frakt kommer i tillegg. Frakt med Posten kommer i tillegg: 76 kr for Norgespakke liten eller 140 kr for Norgespakke stor, etter hvor mange bokstaver det er. Kalkulatoren viser frakten."),
        ("Hvor lang tid tar det?", "Hver bokstav printes for seg og tar ca. 4 timer. Et navn på fire bokstaver tar dermed ca. 16 timer å lage før det sendes."),
        ("Hvilke bokstaver kan jeg velge?", "Alle bokstaver fra A til Å, også Æ, Ø og Å. Mellomrom er gratis. Tall og tegn kan du spørre om i bestillingen."),
        ("Hva er bokstavene laget av?", "PLA fra Bambu Lab. Du kan velge mellom matte, blanke, silkeglinsende, gjennomskinnelige og selvlysende farger, og gi hver bokstav sin egen farge. Fargene som ikke er på lager bestilles inn, og da blir leveringstiden lengre."),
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

<section id="fluffy" class="fluffy fl-stil-b" style="padding-top:32px">
  <div class="fl-blobb fl-blobb1" aria-hidden="true"></div><div class="fl-blobb fl-blobb2" aria-hidden="true"></div>
  <div class="wrap">
    <h2 class="fl-tittel">Lag navnet ditt</h2>
    <p class="fl-under">Myke 3D-printede bokstaver til hylla eller veggen. Velg én farge til hele navnet, eller egen farge på hver bokstav.</p>
    <div class="fl-grid">
      <div class="fl-preview" aria-live="polite">
        <span class="fl-merke">Din forhåndsvisning</span>
        <div class="fl-scene"><div id="fl-hylle" class="fl-hylle"></div></div>
        <div class="fl-meta"><span id="fl-info"></span><b id="fl-pris"></b></div>
        <p class="fl-frakt" id="fl-frakt"></p>
        <p class="fl-note" id="fl-prisinfo"></p>
        <p class="fl-note" id="fl-tid"></p>
        <p class="fl-note" id="fl-bestillesinfo" hidden>Noen av fargene bestilles inn fra Bambu Lab, så leveringstiden blir lengre. Du får dato i ordrebekreftelsen.</p>
      </div>
      <form class="fl-form" id="fl-form" onsubmit="return false">
        <div class="field">
          <label for="fl-tekst">Skriv navnet</label>
          <input id="fl-tekst" maxlength="14" autocomplete="off" value="EMMA" spellcheck="false">
          <p class="fl-note">Alle bokstaver A–Å, også Æ, Ø og Å. Mellomrom er gratis.</p>
          <p class="fl-feil" id="fl-feil" hidden></p>
        </div>
        <fieldset>
          <legend>Størrelse</legend>
          <div class="valg">
            <label><input type="radio" name="fl-type" value="hylle10" checked><span><b>Hylle 10 cm</b><small>Stående · 50 kr/bokstav</small></span></label>
            <label><input type="radio" name="fl-type" value="hylle12"><span><b>Hylle 12 cm</b><small>Stående · 55 kr/bokstav</small></span></label>
            <label><input type="radio" name="fl-type" value="vegg"><span><b>Vegg 12 cm</b><small>Flate · 50 kr/bokstav</small></span></label>
          </div>
        </fieldset>
        <fieldset>
          <legend>Farger</legend>
          <div class="fl-modus">
            <label><input type="radio" name="fl-modus" value="hver" checked><span>Egen farge per bokstav</span></label>
            <label><input type="radio" name="fl-modus" value="alle"><span>Én farge til alt</span></label>
            <button type="button" class="fl-bland" id="fl-bland">Bland farger for meg</button>
          </div>
          <p class="fl-hint" id="fl-hint"></p>
          <div id="fl-palett" class="fl-palett"></div>
          <p class="fl-note" id="fl-fargenavn"></p>
          <p class="fl-note">Fargenavnene er Bambu Labs egne. Fargene på skjermen er omtrentlige.</p>
          <div class="field" style="margin-top:10px">
            <label for="fl-onske">Finner du ikke fargen du vil ha?</label>
            <input id="fl-onske" maxlength="80" autocomplete="off" placeholder="For eksempel «mørk grønn» eller et Bambu-fargenavn">
            <p class="fl-note">Skriv den her, så sjekker jeg om jeg kan skaffe den. Den kommer med i bestillingen.</p>
          </div>
        </fieldset>
        <div><a class="btn" id="fl-bestill" href="/#bestill">Bestill navnet</a></div>
        <p class="fl-note">Du får ordrebekreftelse med totalpris, frakt og leveringstid på e-post før noe er bindende. Navnebokstaver lages etter dine ønsker, og angreretten gjelder derfor ikke.</p>
      </form>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2 style="font-size:1.8rem;margin-bottom:20px">Størrelser og priser</h2>
    <div style="overflow-x:auto">
    <table class="tbl">
      <thead><tr><th>Variant</th><th>Høyde</th><th>Per bokstav</th><th>Fra 6 bokstaver</th></tr></thead>
      <tbody>
        <tr><td>Til hylla, stående</td><td>10 cm</td><td>50 kr</td><td>45 kr</td></tr>
        <tr><td>Til hylla, stående</td><td>12 cm</td><td>55 kr</td><td>50 kr</td></tr>
        <tr><td>Til veggen, flate (henges med dobbeltsidig teip)</td><td>12 cm</td><td>50 kr</td><td>45 kr</td></tr>
      </tbody>
    </table>
    </div>
    <p class="fl-note" style="margin-top:10px">Frakt med Posten: 76 kr (Norgespakke liten) eller 140 kr (Norgespakke stor), etter hvor mange bokstaver det er. Mellomrom er gratis.</p>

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
        "description": "Ballongformede navnebokstaver i PLA, til hylla (10 eller 12 cm, stående) eller veggen (12 cm, flate). A–Z og ÆØÅ, mange farger fra Bambu Lab, egen farge per bokstav. Pris per bokstav.",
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
    farger = json.load(open("data/fluffy-farger.json", encoding="utf-8"))
    js = "const FL_FARGER = " + json.dumps(farger, ensure_ascii=False) + ";\n" + open("fluffy.js", encoding="utf-8").read()
    return side(
        sti,
        "Fluffy bokstaver: navn til hylle og vegg | RnT Maker",
        "Ballongformede navnebokstaver til hylle eller vegg. Fra 50 kr per bokstav, 45 kr fra 6 bokstaver. A–Å, egen farge per bokstav. Se navnet ditt før du bestiller.",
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
    if FLUFFY_LIVE:
        stier.append(fluffyside())
    stier.append(kategoriside())
    for p in SPORT:
        stier.append(produktside(p))
    from blogg import bloggsider
    stier += bloggsider()
    sitemap(stier)
    print("\n".join(stier))
