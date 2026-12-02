# Build the restaurant website (site/index.html + site/img/) from data/menu.json.
# Same data, descriptions and translations as the printed menu (tools/build_menu.py),
# styled after the grand-opening flyer (deep green, gold, Kaushan Script / Playfair / Montserrat).
# Bilingual EN / PT-PT: every text exists as <span class="en"> + <span class="pt">, toggled by <html lang>.
# Usage: python3 tools/build_site.py   (then open site/index.html)
import json, html, os, re, shutil
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site")
menu = json.load(open(os.path.join(ROOT, "data/menu.json")))

# Reuse DESC / DESC_PT / PHRASE_PT from the printed-menu builder (only its top part,
# so the print build does not run). Keep those dicts above "PAGE_TITLE = {}" there.
_src = open(os.path.join(ROOT, "tools/build_menu.py")).read().split("PAGE_TITLE = {}")[0]
_ns = {"__file__": os.path.join(ROOT, "tools/build_menu.py")}
exec(_src, _ns)
DESC, DESC_PT, PHRASE_PT = _ns["DESC"], _ns["DESC_PT"], _ns["PHRASE_PT"]
def pt(x): return PHRASE_PT.get(x, x)

# ---- business facts (from the flyer; edit here) ----
PHONE = "+351 920 048 467"
TEL = "+351920048467"
STREET = "Rua do Benformoso"
DHABA_NO, CHAI_NO = "76", "84"
CITY = "Lisboa"
MAPS_Q = "Rua+do+Benformoso+76,+Lisboa"
OPENING = ("A taste of Lahore in Lisbon", "O sabor de Lahore em Lisboa")
SITE_URL = ""  # set when the domain is known (used for canonical / social tags)

def e(s): return html.escape(str(s or ""))
def bi(en, ptx=None, tag="span"):
    ptx = en if ptx in (None, "") else ptx
    if ptx == en: return e(en)
    return f'<{tag} class="en">{e(en)}</{tag}><{tag} class="pt" lang="pt-PT">{e(ptx)}</{tag}>'
def fmt(x): return f"€{x:.2f}"

# ---- images: copy owner photos at web size ----
SRC_IMG = os.path.join(ROOT, "menu/v4/img")
os.makedirs(os.path.join(OUT, "img"), exist_ok=True)
PHOTOS = set()
for f in os.listdir(SRC_IMG):
    if not f.endswith(".jpg"): continue
    im = Image.open(os.path.join(SRC_IMG, f)).convert("RGB")
    im.thumbnail((560, 560))
    im.save(os.path.join(OUT, "img", f), quality=82, optimize=True, progressive=True)
    PHOTOS.add(f[:-4])

def name_of(it):
    n = "Three Types of Bhorta" if it["id"] == "three-bhorta" else it["name"]
    return n, it.get("name_pt") or n

def item_html(it, portions=None):
    en, ptn = name_of(it)
    lines = []
    if it.get("portion"):
        lines.append(bi(it["portion"].replace("seekh", "Seekh"), pt(it["portion"])))
    d = DESC.get(it["id"])
    if d: lines.append(bi(d, DESC_PT.get(it["id"])))
    if it.get("served_with"):
        sw = it["served_with"].replace(" + ", ", ")
        lines.append(bi("with " + sw, "com " + pt(it["served_with"])))
    tags = ""
    if it.get("availability"):
        tags = f'<span class="tag">{bi(it["availability"], pt(it["availability"]))}</span>'
    # price block
    if it.get("price") is not None:
        price = f'<span class="price">{fmt(it["price"])}</span>'
    elif it.get("sizes"):
        price = '<span class="sizes">' + "".join(
            f'<span><small>{bi(n, pt(n))}</small>{fmt(v)}</span>' for n, v in it["sizes"]) + "</span>"
    elif it.get("portion_prices"):
        price = '<span class="sizes">' + "".join(
            f'<span><small>{bi(p, pt(p))}</small>{fmt(it["portion_prices"][p])}</span>'
            for p in (portions or []) if p in it["portion_prices"]) + "</span>"
    else:
        price = ""
    thumb = (f'<img class="thumb" src="img/{it["id"]}.jpg" alt="{e(en)}" loading="lazy" width="64" height="64">'
             if it["id"] in PHOTOS else "")
    desc = "".join(f'<p class="desc">{l}</p>' for l in lines)
    search = e(f"{en} {ptn} {d or ''}".lower())
    return (f'<li class="item" data-s="{search}">{thumb}<div class="ibody"><div class="irow">'
            f'<h4>{bi(en, ptn)} {tags}</h4><span class="dots"></span>{price}</div>{desc}</div></li>')

def page_html(p):
    pid = p["id"]
    title = bi(p["title"], p.get("title_pt"))
    sub = ""
    if p.get("timings"): sub = f'<p class="when">{p["timings"].replace(" - ", " – ")}</p>'
    pics = [d for d in p.get("photos", []) if d in PHOTOS]
    names = {i["id"]: name_of(i) for s in p["sections"] for i in s["items"]}
    strip = ""
    if pics:
        strip = '<div class="strip">' + "".join(
            f'<figure><img src="img/{d}.jpg" alt="{e(names.get(d, (d,))[0])}" loading="lazy" width="560" height="560">'
            f'<figcaption>{bi(*names[d]) if d in names else e(d)}</figcaption></figure>' for d in pics) + "</div>"
    secs = ""
    for s in p["sections"]:
        h = ""
        if len(p["sections"]) > 1 or s["title"] not in (p["title"],):
            if len(p["sections"]) > 1: h = f'<h3>{bi(s["title"], s.get("title_pt"))}</h3>'
        note = f'<p class="note">{bi(s["note"], s.get("note_pt"))}</p>' if s.get("note") else ""
        items = "".join(item_html(i, p.get("portions")) for i in s["items"])
        secs += f'<div class="sec">{h}{note}<ul>{items}</ul></div>'
    cls = "cols" if len(p["sections"]) > 1 else ""
    return (f'<section class="cat" id="m-{pid}"><header><h2>{title}</h2>{sub}</header>'
            f'{strip}<div class="secs {cls}">{secs}</div></section>')

pages = sorted(menu["pages"], key=lambda p: p.get("order", 99))
tabs = "".join(f'<a href="#m-{p["id"]}">{bi(p["title"], p.get("title_pt"))}</a>' for p in pages)
menu_html = "".join(page_html(p) for p in pages)

# ---- schema.org (Restaurant + menu) for Google ----
def menu_ld():
    secs = []
    for p in pages:
        its = []
        for s in p["sections"]:
            for i in s["items"]:
                price = i.get("price")
                if price is None and i.get("sizes"): price = i["sizes"][0][1]
                if price is None and i.get("portion_prices"): price = min(i["portion_prices"].values())
                its.append({"@type": "MenuItem", "name": name_of(i)[0],
                            **({"description": DESC[i["id"]]} if DESC.get(i["id"]) else {}),
                            "offers": {"@type": "Offer", "price": f"{price:.2f}", "priceCurrency": "EUR"}})
        secs.append({"@type": "MenuSection", "name": p["title"], "hasMenuItem": its})
    return {"@type": "Menu", "hasMenuSection": secs}
ld = {"@context": "https://schema.org", "@type": "Restaurant",
      "name": "Desi Dhaba by Taste of Lahore", "servesCuisine": ["Pakistani", "Bengali", "Indian"],
      "telephone": PHONE, "priceRange": "€",
      "address": {"@type": "PostalAddress", "streetAddress": f"{STREET}, {DHABA_NO}",
                  "addressLocality": CITY, "addressCountry": "PT"},
      "hasMenu": menu_ld(), "acceptsReservations": "True"}
if SITE_URL: ld["url"] = SITE_URL

CHIPS = [("Biryani",)*2, ("Nihari",)*2, ("Karahi",)*2, ("Seekh Kebab",)*2, ("Haleem",)*2, ("Bhorta",)*2,
         ("Shorisha Ilish",)*2, ("Halwa Puri",)*2, ("Ras Malai",)*2, ("Mango Lassi", "Lassi de Manga"), ("Chai",)*2]
chips = "".join(f'<li>{bi(*c)}</li>' for c in CHIPS)

def ring(did, label, cls):
    if did not in PHOTOS: return ""
    return f'<figure class="ring {cls}"><img src="img/{did}.jpg" alt="{e(label[0])}" width="560" height="560"><figcaption>{bi(*label)}</figcaption></figure>'

hero_rings = (ring("chicken-karachi-biryani", ("Karachi Biryani", "Biryani de Karachi"), "big")
              + ring("mix-platter", ("BBQ Platter", "Prato de Grelhados"), "r1")
              + ring("butter-chicken", ("Butter Chicken", "Frango com Manteiga"), "r2")
              + ring("three-bhorta", ("Bengali Bhorta", "Bhorta Bengali"), "r3")
              + ring("mango-lassi", ("Mango Lassi", "Lassi de Manga"), "r4"))

ICON = {
 "pin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm1 10.4 3.6 2.1-.8 1.4L11 13V6h2z"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.6a1 1 0 0 1-.25 1z"/></svg>',
 "cup": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8h13v5a6 6 0 0 1-6 6H10a6 6 0 0 1-6-6zm13 1h1.5a2.5 2.5 0 0 1 0 5H17v-2h1.5a.5.5 0 0 0 0-1H17zM3 21h16v1.5H3zM8 2.5c1 1 1 2 0 3s-1 2 0 3h-1.4c-1-1-1-2 0-3s1-2 0-3zm4 0c1 1 1 2 0 3s-1 2 0 3h-1.4c-1-1-1-2 0-3s1-2 0-3z"/></svg>',
}

CSS = open(os.path.join(ROOT, "tools/site.css")).read()
JS = open(os.path.join(ROOT, "tools/site.js")).read()

page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Desi Dhaba by Taste of Lahore · Pakistani & Bengali food in Lisbon</title>
<meta name="description" content="Authentic Pakistani & Bengali cuisine at Rua do Benformoso 76, Lisbon. Biryani, nihari, karahi, BBQ, bhorta, halwa puri breakfast from 8:00. Chai Mehfil next door at nº 84. Call {PHONE}.">
<meta property="og:title" content="Desi Dhaba by Taste of Lahore">
<meta property="og:description" content="Authentic Pakistani & Bengali cuisine · Rua do Benformoso 76, Lisboa">
<meta property="og:type" content="restaurant">
<meta property="og:image" content="img/chicken-karachi-biryani.jpg">
<meta name="theme-color" content="#123f17">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='30' fill='%23123f17' stroke='%23f2c94c' stroke-width='4'/%3E%3Ctext x='32' y='43' font-family='Georgia' font-size='30' font-weight='700' text-anchor='middle' fill='%23f2c94c'%3EDD%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Kaushan+Script&family=Montserrat:wght@400;500;600;700;800&family=Playfair+Display:ital,wght@0,700;1,700&display=swap" rel="stylesheet">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#menu">{bi("Skip to menu", "Saltar para o menu")}</a>
<header class="top">
  <a class="brand" href="#top"><b>Desi Dhaba</b><small>{bi("by Taste of Lahore", "by Taste of Lahore")}</small></a>
  <nav aria-label="Main">
    <a href="#menu">{bi("Menu", "Menu")}</a>
    <a href="#chai">Chai Mehfil</a>
    <a href="#visit">{bi("Visit", "Visitar")}</a>
  </nav>
  <div class="lang" role="group" aria-label="Language / Idioma">
    <button type="button" data-lang="en" aria-pressed="true">EN</button><button type="button" data-lang="pt" aria-pressed="false">PT</button>
  </div>
  <a class="btn gold small call-top" href="tel:{TEL}">{ICON["phone"]}<span>{bi("Call", "Ligar")}</span></a>
</header>

<main id="top">
<section class="hero">
  <div class="hero-text">
    <p class="kicker">{bi(*OPENING)}</p>
    <h1><span class="script">Desi Dhaba</span><span class="by">by Taste of Lahore</span></h1>
    <p class="lead"><span class="en">Authentic <b>Pakistani</b> &amp; <b>Bengali</b> Cuisine</span><span class="pt" lang="pt-PT">Autêntica cozinha <b>paquistanesa</b> e <b>bengali</b></span></p>
    <p class="sub">{bi(f"{STREET} nº {DHABA_NO}, {CITY} · Dine in & takeaway · Breakfast from 8:00",
                     f"{STREET} nº {DHABA_NO}, {CITY} · No local e take-away · Pequeno-almoço desde as 8:00")}</p>
    <div class="ctas">
      <a class="btn gold" href="#menu">{bi("See the menu", "Ver o menu")}</a>
      <a class="btn ghost" href="tel:{TEL}">{ICON["phone"]}{PHONE}</a>
      <a class="btn ghost" href="https://www.google.com/maps/search/?api=1&query={MAPS_Q}" target="_blank" rel="noopener">{ICON["pin"]}{bi("Directions", "Direções")}</a>
    </div>
    <ul class="chips">{chips}</ul>
  </div>
  <div class="hero-art">{hero_rings}
    <div class="badge"><b>8–12</b><span>{bi("DAILY", "DIÁRIO")}</span><small>{bi("Breakfast", "Pequeno-almoço")}</small></div>
  </div>
</section>

<section class="menu" id="menu" aria-labelledby="menu-h">
  <div class="menu-head">
    <h2 id="menu-h" class="script">{bi("Our Menu", "O Nosso Menu")}</h2>
    <p>{bi("All prices include VAT.", "Preços com IVA incluído.")}</p>
    <label class="search"><span class="sr">{bi("Search the menu", "Pesquisar no menu")}</span>
      <input type="search" id="q" placeholder="Search dishes… / Pesquisar pratos…" autocomplete="off"></label>
  </div>
  <nav class="tabs" aria-label="Menu sections">{tabs}</nav>
  <p class="empty" hidden>{bi("No dish matches that search.", "Nenhum prato corresponde à pesquisa.")}</p>
  {menu_html}
</section>

<section class="chai" id="chai">
  <div class="chai-art">{ring("cappuccino", ("Cappuccino", "Cappuccino"), "c1")}{ring("ras-malai", ("Ras Malai", "Ras Malai"), "c2")}</div>
  <div>
    <p class="kicker">{bi(f"Next door · {STREET} nº {CHAI_NO}", f"Mesmo ao lado · {STREET} nº {CHAI_NO}")}</p>
    <h2><span class="script">Chai Mehfil</span></h2>
    <p class="lead">{bi("Chai & Coffee", "Chá e Café")}</p>
    <p>{bi("Our sister café for karak chai, coffee, galão and sweets. Come for a cup after your meal, or start the day there.",
           "O nosso café irmão para karak chai, café, galão e doces. Venha beber uma chávena depois da refeição, ou comece lá o dia.")}</p>
  </div>
</section>

<section class="visit" id="visit">
  <h2 class="script">{bi("Visit us", "Visite-nos")}</h2>
  <div class="visit-grid">
    <div class="cards">
      <div class="card">{ICON["pin"]}<div><h3>{bi("Find us", "Morada")}</h3>
        <p><strong>Desi Dhaba</strong> · {STREET}, nº {DHABA_NO}<br><strong>Chai Mehfil</strong> · {STREET}, nº {CHAI_NO}<br>{CITY}, Portugal</p>
        <a href="https://www.google.com/maps/search/?api=1&query={MAPS_Q}" target="_blank" rel="noopener">{bi("Open in Google Maps", "Abrir no Google Maps")} →</a></div></div>
      <div class="card">{ICON["clock"]}<div><h3>{bi("Open", "Aberto")}</h3>
        <p>{bi("Every day from 8:00", "Todos os dias a partir das 8:00")}<br>{bi("Breakfast 8:00 – 12:00", "Pequeno-almoço 8:00 – 12:00")}</p></div></div>
      <div class="card">{ICON["phone"]}<div><h3>{bi("Call · Reservations", "Ligar · Reservas")}</h3>
        <p><a class="big" href="tel:{TEL}">{PHONE}</a><br>{bi("Dine in · Takeaway", "No local · Take-away")}</p></div></div>
    </div>
    <div class="map"><iframe title="Map: {STREET} {DHABA_NO}, {CITY}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
      src="https://maps.google.com/maps?q={MAPS_Q}&z=16&output=embed"></iframe></div>
  </div>
</section>
</main>

<footer class="foot">
  <p class="script">Desi Dhaba</p>
  <p>{bi("by Taste of Lahore", "by Taste of Lahore")} · {STREET} {DHABA_NO}, {CITY} · <a href="tel:{TEL}">{PHONE}</a></p>
  <p class="fine">{bi("Prices include VAT. Allergen information: please ask our staff.",
                      "Preços com IVA incluído. Informação sobre alergénios: pergunte à nossa equipa.")}</p>
</footer>
<a class="fab" href="tel:{TEL}" aria-label="Call {PHONE}">{ICON["phone"]}</a>
<script>{JS}</script>
</body>
</html>
"""
open(os.path.join(OUT, "index.html"), "w").write(page)
print("site/index.html", len(page) // 1024, "KB,", len(PHOTOS), "photos")
