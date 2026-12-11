# -*- coding: utf-8 -*-
"""Bloggen på rntmaker.no (/blogg/ og ett innlegg per mappe).

Kjøres fra bygg.py. Nytt innlegg: legg en ordbok til i INNLEGG (nyeste øverst)
med en funksjon som lager brødteksten, og kjør  python3 bygg.py.
Skriv bare fakta Tomas har bekreftet. Forfatter er «RnT Maker».
"""
import bygg
from bygg import DOMENE, e, jsonld, brodsmuler, side

URL = "/blogg/"
MND = ["januar", "februar", "mars", "april", "mai", "juni", "juli", "august", "september", "oktober", "november", "desember"]


def dato_tekst(iso):
    a, m, d = iso.split("-")
    return f"{int(d)}. {MND[int(m) - 1]} {a}"


# ---------- Fluffy-illustrasjon (samme tegning som kalkulatoren på forsiden) ----------
def _lys(hexs, amt):
    n = int(hexs[1:], 16)
    r, g, b = n >> 16, n >> 8 & 255, n & 255
    f = lambda c: max(0, min(255, round(c + (255 - c) * amt if amt > 0 else c * (1 + amt))))
    return f"rgb({f(r)},{f(g)},{f(b)})"


def puff(tekst, farge, flat, etikett, pid):
    n = len(tekst)
    W, H = max(420, n * 112 + 90), (230 if flat else 260)
    fs, y, hylle = 150, (165 if flat else 180), H - 44
    hylle_svg = "" if flat else f'<rect y="{hylle}" width="{W}" height="{H - hylle}" fill="#EED8C6"/><rect y="{hylle}" width="{W}" height="5" fill="#E3C6B0"/>'
    return (
        f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{e(etikett)}">'
        f'<defs><linearGradient id="{pid}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{_lys(farge, .28)}"/><stop offset="1" stop-color="{_lys(farge, -.12)}"/></linearGradient>'
        f'<filter id="{pid}b" x="-15%" y="-15%" width="130%" height="150%"><feGaussianBlur in="SourceAlpha" stdDeviation="9" result="blur"/>'
        f'<feSpecularLighting in="blur" surfaceScale="7" specularConstant=".75" specularExponent="16" lighting-color="#ffffff" result="spec"><fePointLight x="{W * .3}" y="-260" z="260"/></feSpecularLighting>'
        f'<feComposite in="spec" in2="SourceAlpha" operator="in" result="glans"/><feComposite in="SourceGraphic" in2="glans" operator="arithmetic" k1="0" k2="1" k3=".9" k4="0" result="lit"/>'
        f'<feDropShadow in="lit" dx="0" dy="{5 if flat else 11}" stdDeviation="{5 if flat else 8}" flood-color="#6B4A3A" flood-opacity=".3"/></filter></defs>'
        f'<rect width="{W}" height="{H}" fill="{"#F7EEE7" if flat else "#FFF8F2"}"/>{hylle_svg}'
        f'<text x="{W / 2}" y="{y}" font-family="Fredoka,system-ui,sans-serif" font-weight="700" font-size="{fs}" text-anchor="middle" letter-spacing="{round(fs * .09)}" '
        f'fill="url(#{pid}g)" stroke="url(#{pid}g)" stroke-width="{round(fs * .16)}" stroke-linejoin="round" paint-order="stroke" filter="url(#{pid}b)">{e(tekst)}</text></svg>'
    )


# ---------- Innlegg ----------
def kropp_ide():
    return f"""
<div class="kort-svar"><strong>Kort fortalt</strong><p>Du sender en skisse, et bilde, mål eller bare en beskrivelse. Jeg tegner en 3D-modell, gir deg pris og leveringstid, vanligvis innen 2–3 dager, og printer først når du har godkjent. Du betaler med Vipps og får delen med posten.</p></div>

<h2>1. Det starter med et behov</h2>
<p>De fleste bestillinger starter med noe som mangler: en holder som ikke finnes, en del som skal passe til noe du allerede har, eller en idé du har gått og tenkt på. Du trenger ikke kunne tegne. En kladd på et ark, et bilde med en linjal ved siden av eller noen mål holder.</p>
<p>Det viktigste jeg trenger å vite er <strong>hva delen skal brukes til</strong>. Skal den bære vekt, stå ute, tåle varme eller bare se fin ut på hylla? Svaret bestemmer både form, materiale og hvordan den skal printes.</p>

<h2>2. Mål, mål og mål</h2>
<p>Skal noe passe til noe annet, er målene alt. Jeg måler med skyvelære der jeg kan, og bruker datablad når delen skal passe til et produkt jeg ikke har selv. Mål som kan endre seg legger jeg inn som parametre i modellen, så jeg raskt kan lage en litt større eller mindre variant uten å tegne alt på nytt.</p>

<h2>3. Fra skisse til 3D-modell</h2>
<p>Tekniske deler med presise mål tegner jeg i Autodesk Fusion. Mykere, organiske former, som fluffy bokstaver og figurer, lager jeg i Blender. Allerede på skjermen tenker jeg på printen:</p>
<ul>
  <li><strong>Ingen unødvendig support.</strong> Jeg former delen slik at den kan printes uten støttemateriale. Det gir penere flater og mindre avfall.</li>
  <li><strong>Lagene på tvers av kraften.</strong> En 3D-print er svakest mellom lagene, så jeg velger retningen delen printes i ut fra hvordan den skal belastes.</li>
  <li><strong>Riktig klaring.</strong> Deler som skal skyves sammen eller klikkes på plass trenger litt luft. Hvor mye avhenger av materialet.</li>
  <li><strong>Avrundede kanter.</strong> Det ser bedre ut, er behageligere å ta i og gir mindre spenninger i delen.</li>
</ul>

<figure class="bilder-to">
  <img src="/bilder/bottle-secureloop.jpg" alt="Bottle Secureloop, flaskesikring i PETG med strikk, på korken til en sykkelflaske" loading="lazy" width="800" height="1000">
  <img src="/bilder/dare-tsrf-bta.jpg" alt="To flasker i holder mellom aerobarene på en Dare TSRf, der Bottle Secureloop er testet" loading="lazy" width="800" height="1000">
  <figcaption><a href="/sport/triatlon/bottle-secureloop/">Bottle Secureloop</a> startet som mitt eget behov på sykkelen. Den er printet i PETG og testet på en Dare TSRf.</figcaption>
</figure>

<h2>4. Pris før noe printes</h2>
<p>Når modellen er klar, får du et forslag med pris og leveringstid, vanligvis innen 2–3 dager. Prisen avhenger mest av hvor mye tegnearbeid som trengs, hvor stor delen er og hvor lenge printeren jobber. Ingenting er bindende før du har godtatt ordrebekreftelsen.</p>

<h2>5. Testprint og printing</h2>
<p>Jeg printer på en Bambu Lab X2D. Skal delen passe nøyaktig til noe, printer jeg ofte et lite utsnitt først for å sjekke målene, før hele delen printes. Er delen større enn printeren, deler jeg den opp og lager den slik at bitene kan settes sammen.</p>
<p>Materialet velger jeg etter bruken:</p>
<div class="tabell"><table class="tbl">
  <thead><tr><th>Materiale</th><th>Passer til</th></tr></thead>
  <tbody>
    <tr><td>PLA</td><td>Pynt, interiør og ting som står innendørs</td></tr>
    <tr><td>PETG</td><td>Utstyr som skal brukes og tåle mer, for eksempel på sykkelen ute i sol og regn</td></tr>
    <tr><td>TPU</td><td>Fleksible deler som skal bøye seg eller dempe</td></tr>
  </tbody>
</table></div>

<h2>6. Kontroll og levering</h2>
<p>Før delen sendes, sjekker jeg mål, passform og finish. Du betaler med Vipps og får varen med Posten/Bring.</p>

<h2>Hvorfor jeg jobber sånn</h2>
<p>Jeg designer alt selv og tester det på egne printere til det fungerer i hverdagen, ikke bare ser fint ut på skjermen. Mange av designene deler jeg også gratis på <a href="https://makerworld.com/en/@TomasT/upload" rel="noopener" target="_blank">MakerWorld</a>, så du kan printe dem selv om du har printer.</p>

<div class="cta">
  <h2>Har du en idé?</h2>
  <p>Send en skisse, et bilde eller en beskrivelse. Du får pris før noe printes.</p>
  <a class="btn" href="/#bestill">Send en forespørsel</a>
  <a class="btn ghost" href="/#kategorier">Se butikken</a>
</div>
"""


def kropp_fluffy():
    rader = [("EMMA", 4), ("NOAH", 4), ("OLIVIA", 6), ("JOHANNES", 8)]
    pris = lambda n, vanlig, fra6: n * (fra6 if n >= 6 else vanlig)
    tr = "".join(
        f'<tr><td>{navn}</td><td class="tall">{n}</td><td class="tall">{pris(n, 50, 45)} kr</td><td class="tall">{pris(n, 55, 50)} kr</td><td class="tall">ca. {n * 4} timer</td></tr>'
        for navn, n in rader)
    emma = puff("EMMA", "#E9B9C4", False, "Illustrasjon: navnet EMMA i rosa fluffy bokstaver, stående på en hylle", "pe")
    noah = puff("NOAH", "#A9C8E4", True, "Illustrasjon: navnet NOAH i lyseblå fluffy bokstaver, flate til veggen", "pn")
    return f"""
<div class="kort-svar"><strong>Kort fortalt</strong><p>Fluffy bokstaver koster 50 kr per bokstav, og 45 kr per bokstav når navnet har 6 bokstaver eller flere. De finnes stående til hylla (10 eller 12 cm høye) og flate til veggen (12 cm høye). Hver bokstav printes for seg i PLA og tar ca. 4 timer.</p></div>

<figure>{emma}<figcaption>Slik ser navnet ut i kalkulatoren på forsiden: EMMA i rosa, til hylla.</figcaption></figure>

<h2>Stående eller til veggen?</h2>
<h3>Til hylla</h3>
<p>Stående bokstaver passer på hylla, i vinduskarmen eller på kommoden. Du velger mellom 10 og 12 cm høyde.</p>
<h3>Til veggen</h3>
<p>Veggbokstavene er flate på baksiden og 12 cm høye. De henges opp med dobbeltsidig teip, så du slipper å bore.</p>

<figure>{noah}<figcaption>NOAH i lyseblått, flate bokstaver til veggen.</figcaption></figure>

<h2>Hva koster et navn?</h2>
<p>Prisen er per bokstav. Mellomrom er gratis. Fra 6 bokstaver går prisen per bokstav ned.</p>
<div class="tabell"><table class="tbl">
  <thead><tr><th>Navn</th><th class="tall">Bokstaver</th><th class="tall">Hylle 10 cm / vegg</th><th class="tall">Hylle 12 cm</th><th class="tall">Printtid</th></tr></thead>
  <tbody>{tr}</tbody>
</table></div>
<p>Frakt kommer i tillegg og står i ordrebekreftelsen.</p>

<h2>Hvilke farger finnes?</h2>
<p>Du kan velge mellom åtte myke farger: rosa, smørgul, salvie, lyseblå, lavendel, fersken, hvit og terrakotta. I kalkulatoren ser du navnet i fargen du velger før du bestiller.</p>

<h2>Hvilke bokstaver kan jeg bruke?</h2>
<p>Alle bokstaver fra A til Å, også Æ, Ø og Å. Du kan skrive opptil 14 tegn i kalkulatoren. Vil du ha tall eller andre tegn, skriver du det i forespørselen, så ser jeg på det.</p>

<h2>Hvor lang tid tar det?</h2>
<p>Hver bokstav printes for seg og tar ca. 4 timer. Et navn på fire bokstaver tar dermed rundt 16 timer å lage før det sendes. Trenger du det til en bestemt dag, skriv datoen i bestillingen.</p>

<h2>Til hva passer det?</h2>
<ul>
  <li>Navn på barnerommet, over senga eller på hylla</li>
  <li>Dåpsgave eller navnefest</li>
  <li>Bursdagsgave</li>
  <li>Dørskilt eller pynt med et ord du er glad i</li>
</ul>

<h2>Slik bestiller du</h2>
<ol class="steg">
  <li>Skriv navnet i kalkulatoren, og velg størrelse og farge.</li>
  <li>Trykk «Bestill dette navnet». Skjemaet fylles ut for deg.</li>
  <li>Du får ordrebekreftelse med totalpris, frakt og leveringstid på e-post. Ingenting er bindende før du har godtatt den.</li>
  <li>Du betaler med Vipps, og bokstavene sendes med posten.</li>
</ol>
<p>Fordi bokstavene lages med teksten du velger, gjelder ikke angreretten. Les mer i <a href="/#vilkar">kjøpsvilkårene</a>.</p>

<div class="cta">
  <h2>Lag navnet ditt</h2>
  <p>Skriv navnet, velg farge og størrelse, og se pris og printtid med en gang.</p>
  <a class="btn" href="{bygg.FLUFFY_URL}">Åpne kalkulatoren</a>
</div>
"""


INNLEGG = [
    {
        "slug": "fra-ide-til-ferdig-del",
        "dato": "2026-12-11",
        "tittel": "Fra idé til ferdig del: slik lager jeg en 3D-printet del",
        "title": "Fra idé til ferdig 3D-printet del: bak kulissene | RnT Maker",
        "beskrivelse": "Bak kulissene hos RnT Maker i Oslo: fra skisse og mål til 3D-modell, testprint og ferdig del. Slik går en spesialbestilling, steg for steg.",
        "ingress": "Hvordan blir en idé til en ting du kan holde i hånda? Her viser jeg hva som skjer fra du sender en skisse til delen ligger i postkassen.",
        "bilde": "dare-tsrf-bta.jpg",
        "kortbilde": '<img src="/bilder/dare-tsrf-bta.jpg" alt="To flasker i holder mellom aerobarene på en triatlonsykkel" loading="lazy">',
        "kropp": kropp_ide,
    },
    {
        "slug": "navn-bokstaver-barnerom",
        "dato": "2026-12-11",
        "tittel": "Navn til barnerommet: fluffy bokstaver til hylle og vegg",
        "title": "Navn til barnerommet: 3D-printede fluffy bokstaver | RnT Maker",
        "beskrivelse": "Fluffy bokstaver med navnet du vil ha, til hylla eller veggen. Fra 50 kr per bokstav, 45 kr fra 6 bokstaver. Størrelser, farger, pris og printtid.",
        "ingress": "Fluffy bokstaver er myke, ballongformede bokstaver med navnet du velger. Her er alt du trenger å vite om størrelser, farger, pris og hvor lang tid det tar.",
        "bilde": "fluffy-bokstaver.png",
        "kortbilde": '<img src="/bilder/fluffy-bokstaver.png" alt="Navnet EMMA i rosa fluffy bokstaver" loading="lazy">',
        "kropp": kropp_fluffy,
    },
]


def innleggside(p):
    sti = f"{URL}{p['slug']}/"
    crumbs, crumbs_ld = brodsmuler([("Forside", "/"), ("Blogg", URL), (p["tittel"], sti)])
    andre = "".join(f'<li><a href="{URL}{q["slug"]}/">{e(q["tittel"])}</a></li>' for q in INNLEGG if q is not p)
    innhold = f"""
<div class="wrap">{crumbs}</div>
<article class="wrap artikkel">
  <h1>{e(p['tittel'])}</h1>
  <p class="lead">{e(p['ingress'])}</p>
  <p class="meta">Av RnT Maker · <time datetime="{p['dato']}">{dato_tekst(p['dato'])}</time></p>
  {p['kropp']()}
  <div class="flere">
    <h2>Flere innlegg</h2>
    <ul>{andre}<li><a href="{URL}">Alle innlegg</a></li></ul>
  </div>
</article>
"""
    ld = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": p["tittel"],
        "description": p["beskrivelse"],
        "inLanguage": "nb-NO",
        "datePublished": p["dato"],
        "dateModified": p.get("endret", p["dato"]),
        "image": DOMENE + "/bilder/" + p["bilde"],
        "url": DOMENE + sti,
        "mainEntityOfPage": DOMENE + sti,
        "author": {"@id": DOMENE + "/#org"},
        "publisher": {"@id": DOMENE + "/#org"},
    }
    return side(sti, p["title"], p["beskrivelse"], p["bilde"], innhold, crumbs_ld + "\n" + jsonld(ld))


def oversikt():
    crumbs, crumbs_ld = brodsmuler([("Forside", "/"), ("Blogg", URL)])
    kort = "".join(f"""
  <a class="kort" href="{URL}{p['slug']}/">
    <div class="kort-bilde">{p['kortbilde']}</div>
    <div class="kort-tekst">
      <time datetime="{p['dato']}">{dato_tekst(p['dato'])}</time>
      <h2>{e(p['tittel'])}</h2>
      <p>{e(p['ingress'])}</p>
      <span class="les">Les innlegget →</span>
    </div>
  </a>""" for p in INNLEGG)
    innhold = f"""
<div class="wrap">{crumbs}</div>
<div class="page-head"><div class="wrap">
  <h1>Blogg</h1>
  <p class="lead">Bak kulissene på verkstedet, nye design og tips om 3D-printing. Skrevet av RnT Maker i Oslo.</p>
</div></div>
<section style="padding-top:24px"><div class="wrap innlegg-liste">{kort}
</div></section>
"""
    ld = {
        "@context": "https://schema.org",
        "@type": "Blog",
        "name": "RnT Maker – blogg",
        "url": DOMENE + URL,
        "inLanguage": "nb-NO",
        "publisher": {"@id": DOMENE + "/#org"},
        "blogPost": [{"@type": "BlogPosting", "headline": p["tittel"], "url": f"{DOMENE}{URL}{p['slug']}/", "datePublished": p["dato"]} for p in INNLEGG],
    }
    return side(URL, "Blogg om 3D-printing og design | RnT Maker",
                "Bak kulissene hos RnT Maker i Oslo: hvordan en idé blir til en 3D-printet del, nye design og tips om materialer og bestilling.",
                "hero-bred.jpg", innhold, crumbs_ld + "\n" + jsonld(ld))


def bloggsider():
    return [oversikt()] + [innleggside(p) for p in INNLEGG]
