# Build the printable menu (menu/v4/menu.html) from data/menu.json. (v1-v3 frozen in build_menu_v1.py .. build_menu_v3.py)
# v4 = v3 + the owner's photos in the circles (cropped by tools/crop_photos.py into menu/v4/img/<dish-id>.jpg).
# Style follows "Menu format.avif": cream page, green wavy band, script page title,
# dotted-leader item rows, round photo frames. Prices/photos are placeholders for now.
import json, html, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
menu = json.load(open(os.path.join(ROOT, "data/menu.json")))

# Short descriptions (draft — owner to check)
DESC = {
    "halwa-puri": "",
    "dal-bhaji-naan": "Spiced dal bhaji with one fresh naan",
    "chana-naan": "Slow-cooked chickpea curry with one naan",
    "aloo-paratha-chai": "Potato-stuffed paratha with a cup of chai",
    "anda-paratha-chai": "Egg paratha with a cup of chai",
    "qeema-paratha-chai": "Minced-meat stuffed paratha with a cup of chai",
    "plain-paratha": "Flaky, buttery layered paratha",
    "mutton-leg-roast": "Whole mutton leg, marinated and slow-roasted",
    "mutton-korma": "Tender mutton in a rich, aromatic korma gravy",
    "mutton-white-karahi": "Mutton in a creamy black-pepper white karahi",
    "chicken-korma": "Chicken in a rich, aromatic korma gravy",
    "chicken-white-karahi": "Chicken in a creamy black-pepper white karahi",
    "butter-chicken": "Chicken in a smooth tomato, butter and cream sauce",
    "chicken-chatpata": "Tangy, spicy chatpata-style chicken",
    "charkul-karahi": "House-style karahi",
    "daal-mash": "Buttery white lentils (urad dal)",
    "daal-makhni": "Black lentils slow-cooked with butter and cream",
    "rajma": "Red kidney beans in a spiced tomato gravy",
    "palak-paneer": "Paneer cubes in a smooth spinach gravy",
    "mix-vegetable": "Seasonal vegetables cooked desi style",
    "tadka-daal": "Yellow lentils finished with a sizzling tadka",
    "lahori-chana": "Lahore-style spiced chickpeas",
    "chicken-chana": "Chickpeas cooked with chicken",
    "kofta-chana": "Chickpeas with soft meatball koftas",
    "haleem": "Slow-cooked lentils, grains and meat",
    "nihari": "Slow-cooked spiced beef stew",
    "paya": "Traditional slow-cooked trotters",
    "chicken-karachi-biryani": "Karachi-style biryani with aloo and boiled egg",
    "mutton-karachi-biryani": "Karachi-style biryani with tender mutton",
    "beef-kabuli-pulao": "Afghan-style pulao with carrots and raisins",
    "beef-pulao": "Fragrant rice cooked in beef yakhni",
    "murgh-pulao": "Fragrant rice cooked with chicken",
    "veg-khichri": "Comforting rice and lentils with vegetables",
    "plain-rice": "Steamed basmati rice",
    "seekh-kabab-beef": "", "seekh-kabab-chicken": "", "chicken-tikka": "", "malai-boti": "", "chicken-wings": "",
    "beef-tikka-boti": "Chargrilled marinated beef pieces",
    "camaro-grill": "Grilled prawns",
    "salmon-fish": "Grilled salmon fillet",
    "dorada-grill": "Grilled whole sea bream",
    "three-bhorta": "Three kinds of Bangla bhorta (mash)",
    "goru-bhuri-bhuna": "", "kolija-bhuna": "",
    "mutton-karahi": "Mutton cooked karahi-style with tomato and green chilli",
    "aloo-beef-keema": "Minced beef cooked with potatoes",
    "beef-karahi": "Beef cooked karahi-style with tomato and green chilli",
    "shorisha-ilish": "Hilsa fish in a mustard sauce",
    "lacha-paratha": "Crispy, flaky layered paratha",
    "mix-sweet": "Assorted mithai",
    "murgh-pulao": "",
}

# Portuguese (pt-PT) translations. Dish names live in data/menu.json as name_pt (only where the
# name is not already a proper name); descriptions and repeated phrases are here.
DESC_PT = {
    "dal-bhaji-naan": "Dal bhaji temperado com um naan fresco",
    "chana-naan": "Caril de grão-de-bico cozinhado lentamente, com um naan",
    "aloo-paratha-chai": "Paratha recheado com batata e uma chávena de chai",
    "anda-paratha-chai": "Paratha com ovo e uma chávena de chai",
    "qeema-paratha-chai": "Paratha recheado com carne picada e uma chávena de chai",
    "mutton-korma": "Carneiro tenro num molho korma rico e aromático",
    "mutton-white-karahi": "Carneiro num karahi branco cremoso com pimenta preta",
    "chicken-korma": "Frango num molho korma rico e aromático",
    "chicken-white-karahi": "Frango num karahi branco cremoso com pimenta preta",
    "butter-chicken": "Frango num molho suave de tomate, manteiga e natas",
    "chicken-chatpata": "Frango picante e acidulado, ao estilo chatpata",
    "charkul-karahi": "Karahi ao estilo da casa",
    "daal-mash": "Lentilhas brancas com manteiga (urad dal)",
    "rajma": "Feijão-vermelho num molho de tomate condimentado",
    "palak-paneer": "Cubos de paneer num molho cremoso de espinafres",
    "mix-vegetable": "Legumes da época cozinhados ao estilo desi",
    "tadka-daal": "Lentilhas amarelas finalizadas com tadka (tempero quente)",
    "lahori-chana": "Grão-de-bico condimentado ao estilo de Lahore",
    "chicken-chana": "Grão-de-bico cozinhado com frango",
    "kofta-chana": "Grão-de-bico com almôndegas kofta",
    "haleem": "Lentilhas, cereais e carne cozinhados lentamente",
    "nihari": "Guisado de vaca condimentado, cozinhado lentamente",
    "paya": "Mãozinhas cozinhadas lentamente, receita tradicional",
    "chicken-karachi-biryani": "Biryani ao estilo de Karachi com batata e ovo cozido",
    "mutton-karachi-biryani": "Biryani ao estilo de Karachi com carneiro tenro",
    "beef-kabuli-pulao": "Pulao afegão com cenoura e passas",
    "beef-pulao": "Arroz aromático cozinhado em caldo de vaca",
    "veg-khichri": "Arroz e lentilhas com legumes",
    "plain-rice": "Arroz basmati cozido a vapor",
    "beef-tikka-boti": "Pedaços de vaca marinados e grelhados no carvão",
    "three-bhorta": "Três tipos de bhorta bengali (puré)",
    "mutton-karahi": "Carneiro cozinhado em karahi com tomate e malagueta verde",
    "aloo-beef-keema": "Carne de vaca picada cozinhada com batata",
    "shorisha-ilish": "Sável (ilish) em molho de mostarda",
    "lacha-paratha": "Paratha estaladiço e folhado",
    "mix-sweet": "Doces tradicionais sortidos (mithai)",
    "salmon-fish": "Filete de salmão grelhado",
    "dorada-grill": "Dourada inteira grelhada",
}
PHRASE_PT = {
    "Two Puri, Chana & Halwa": "dois puris, chana e halwa",
    "Two Naan / Paratha": "dois naans ou parathas",
    "Two Naan + Salad + Raita": "dois naans, salada e raita",
    "Two Naan + Raita + Salad": "dois naans, raita e salada",
    "Rice + Chicken Roast + Egg + Salad": "arroz, frango assado, ovo e salada",
    "Boiled Egg": "ovo cozido", "Rice + Dal": "arroz e dal", "Rice": "arroz",
    "2 seekh": "2 espetadas", "1 seekh": "1 espetada",
    "1 seekh of each of the six BBQ items": "1 espetada de cada um dos seis grelhados",
    "Can": "Lata", "Glass": "Copo", "Jug": "Jarro", "Half": "Meia", "Full": "Inteira", "Quarter": "Quarto",
    "Sat & Sun only": "Só sáb. e dom.", "Friday only": "Só à sexta", "Wednesday only": "Só à quarta",
    "Website": "Site", "Google Review": "Avaliação Google", "Menu": "Menu", "Wi-Fi": "Wi-Fi",
}
def pt(x): return PHRASE_PT.get(x, x)

PAGE_TITLE = {}
BRAND_SUB = menu.get("brand_sub", "")
NAMES = {i["id"]: i["name"] for p in menu["pages"] for s in p["sections"] for i in s["items"]}
NAMES_PT = {i["id"]: i.get("name_pt", "") for p in menu["pages"] for s in p["sections"] for i in s["items"]}
NAMES["three-bhorta"] = "Three Types of Bhorta"

def fmt(x): return f"€{x:.2f}"

def esc(s): return html.escape(s or "")

def desc_for(it):
    # list of (english, portuguese) pairs; html-escaped
    parts = []
    if it.get("portion"): parts.append((esc(it["portion"].replace("seekh", "Seekh")), esc(pt(it["portion"]))))
    d = DESC.get(it["id"], "")
    if d: parts.append((esc(d), esc(DESC_PT.get(it["id"], ""))))
    if it.get("served_with"): parts.append((esc("with " + it["served_with"].replace(" + ", ", ").replace(", Dal", " & Dal")), esc("com " + pt(it["served_with"]))))
    if it.get("sizes"): parts.append(("  ·  ".join(f"{esc(n)}{'' if pt(n) == n else ' / ' + esc(pt(n))} <b>{fmt(v)}</b>" for n, v in it["sizes"]), ""))
    return parts

def item_html(it, featured=False, portions=None):
    name = it["name"]
    if it["id"] == "three-bhorta": name = "Three Types of Bhorta"
    tag = "".join(f'<span class="tag">{esc(it[k])} · {esc(pt(it[k]))}</span>' for k in ("tag", "availability") if it.get(k))
    pp = it.get("portion_prices")
    if portions and pp: price = '<span class="prices">' + "".join(f'<span class="price pc">{fmt(pp[x]) if x in pp else ""}</span>' for x in portions) + "</span>"
    elif it.get("price") is not None: price = f'<span class="price">{fmt(it["price"])}</span>'
    else: price = ""
    parts = desc_for(it)
    d = "".join(f'<div class="desc">{en}{f"<i>{p}</i>" if p else ""}</div>' for en, p in parts)
    npt = it.get("name_pt", "")
    npt = f'<div class="npt">{esc(npt)}</div>' if npt else ""
    cls = "item featured" if featured else "item"
    return f'<div class="{cls}"><div class="row"><span class="name">{esc(name)}{tag}</span><span class="dots"></span>{price}</div>{npt}{d}</div>'

def section_html(sec, page):
    items = sec["items"]
    po = page.get("portions")
    ph = ('<span class="phead">' + "".join(f'<span class="pc">{esc(x)}<i>{esc(pt(x))}</i></span>' for x in po) + "</span>") if po and any(i.get("portion_prices") for i in items) else ""
    tpt = f'<small>{esc(sec["title_pt"])}</small>' if sec.get("title_pt") else ""
    head = f'<h3><span>{esc(sec["title"])}{tpt}</span>{ph}</h3>' if len(page["sections"]) > 1 else ""
    note = f'<div class="note">{esc(sec["note"])}<i>{esc(sec.get("note_pt", ""))}</i></div>' if sec.get("note") and len(page["sections"]) > 1 else ""
    return f'<div class="sec">{head}{note}{"".join(item_html(i, portions=po) for i in items)}</div>'

WAVES = """
<svg class="bg" viewBox="0 0 210 297" preserveAspectRatio="none" aria-hidden="true">
  <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3f9a2f"/><stop offset="1" stop-color="#1f6b25"/></linearGradient></defs>
  <path d="M84 0 H210 V60 C188 70 160 58 136 48 C108 36 88 22 84 0 Z" fill="url(#g)"/>
  <path d="M0 74 C40 58 80 92 130 80 C165 72 190 60 210 66 V246 C180 236 150 262 110 258 C70 254 40 236 0 248 Z" fill="url(#g)"/>
  <path d="M0 70 C40 54 80 88 130 76 C165 68 190 56 210 62" fill="none" stroke="#e6efb4" stroke-width="2.2"/>
  <path d="M0 252 C40 240 70 258 110 262 C150 266 180 240 210 250" fill="none" stroke="#e6efb4" stroke-width="2.2"/>
  <path d="M0 257 C40 246 70 263 110 267 C150 271 180 246 210 256" fill="none" stroke="#9cc95a" stroke-width="0.8"/>
</svg>"""

IMG_DIR = os.path.join(ROOT, "menu/v4/img")

def photo(did, cls):
    label = NAMES.get(did, did)
    if os.path.exists(os.path.join(IMG_DIR, did + ".jpg")):
        lpt = NAMES_PT.get(did, "")
        return f'<div class="photo has {cls}" style="background-image:url(img/{did}.jpg)" role="img" aria-label="{esc(label)}"><em>{esc(label)}{f"<i>{esc(lpt)}</i>" if lpt else ""}</em></div>'
    return f'<div class="photo {cls}"><span>{esc(label)}</span></div>'

def page_html(p, total):
    pid = p["id"]
    title = PAGE_TITLE.get(pid, p["title"])
    all_items = [i for s in p["sections"] for i in s["items"]]
    featured = next((i for i in all_items if i.get("featured_top")), None)
    if p.get("photos"):
        nt = p.get("top_photos", 1)
        top_names, bottom_names = p["photos"][:nt], p["photos"][nt:]
        hero_name = top_names[0]
    else:
        hero = featured or all_items[0]
        hero_name, bottom_names = hero["id"], [i["id"] for i in all_items if i is not hero][:2]
        top_names = [hero_name]
    pics_cls = f"pics n{len(bottom_names)}"

    top_note = ""
    if p.get("timings"):
        t = esc(p["timings"]).replace(" - ", " – ")
        top_note = f'<div class="pill">Served daily {t}<i>Servido diariamente das {t.replace(" – ", " às ")}</i></div>'
    single = len(p["sections"]) == 1
    if single and p["sections"][0].get("note"): top_note = f'<div class="pill">{esc(p["sections"][0]["note"])}<i>{esc(p["sections"][0].get("note_pt", ""))}</i></div>'

    if single:
        items = [i for i in all_items if i is not featured]
        half = (len(items) + 1) // 2
        cols = [items[:half], items[half:]]
        feat = f'<div class="featrow">{item_html(featured, True)}</div>' if featured else ""
        body = feat + '<div class="cols">' + "".join(f'<div class="col">{"".join(item_html(i) for i in c)}</div>' for c in cols) + "</div>"
    else:
        groups = {}
        for k, sct in enumerate(p["sections"]): groups.setdefault(sct.get("side", k), []).append(sct)
        body = '<div class="cols">' + "".join('<div class="col">' + "".join(section_html(sct, p) for sct in g) + "</div>" for g in groups.values()) + "</div>"

    if single: longest = (len(all_items) - (1 if featured else 0) + 1) // 2 + (1 if featured else 0)
    else:
        cnt = {}
        for k, sct in enumerate(p["sections"]): cnt[sct.get("side", k)] = cnt.get(sct.get("side", k), 0) + len(sct["items"]) + (1 if p.get("side") else 0)
        longest = max(cnt.values())
    dense = " dense" if longest > 7 else (" roomy" if longest <= 4 else "")
    sub = ""
    qr = p.get("qr_codes")
    qr_html = ('<div class="qrs">' + "".join(f'<div class="qr"><div class="qrbox">QR</div><div class="qrl">{esc(q)}{"" if pt(q) == q else "<i>" + esc(pt(q)) + "</i>"}</div></div>' for q in qr) + "</div>") if qr else ""
    return f"""
<section class="page{dense}{' hasqr' if qr else ''}{' portions' if p.get('portions') else ''}{' twoline' if len(title) >= 16 else ''}{' longtitle' if len(title) > 11 and '&' not in title and ' ' in title and len(title) < 16 else ''}">
  {WAVES}
  <header>
    {photo(hero_name, "hero")}{"".join(photo(n, "hero2") for n in top_names[1:])}
    <div class="titles">
      <div class="brand">DESI DHABA</div>
      <div class="brandsub">{esc(BRAND_SUB)}</div>
      <div class="h1pt">{esc(p.get("title_pt", ""))}</div>
      <h1>{esc(title)}</h1>
      {f'<div class="sub">{esc(sub)}</div>' if sub else ''}
    </div>
  </header>
  <main>{top_note}{body}</main>
  <footer>
    <div class="{pics_cls}">{"".join(photo(n, "small") for n in bottom_names)}</div>
    {qr_html}
    <div class="foot">
      <div class="fbrand">Desi Dhaba</div>
      <div class="fsub">{esc(BRAND_SUB)}</div>
      <div class="ftext">Breakfast 8:00 – 12:00<i>Pequeno-almoço 8:00 – 12:00</i></div>
      <div class="vat">Preços com IVA incluído · Prices include VAT</div>
      <div class="pageno">{p["order"]} / {total}</div>
    </div>
  </footer>
</section>"""

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
:root { --cream:#fbf7ea; --green:#2a7f2c; --deep:#1c5e22; --lime:#e6efb4; --ink:#1f2a1c; }
body { background:#d9d6cc; font-family:'Montserrat',sans-serif; color:#fff; }
.page { width:210mm; height:297mm; position:relative; overflow:hidden; background:var(--cream);
  margin:10mm auto; page-break-after:always; break-after:page; box-shadow:0 4px 18px rgba(0,0,0,.18); }
@media print { body{background:none} .page{margin:0; box-shadow:none} }
.bg { position:absolute; inset:0; width:100%; height:100%; }
header { position:absolute; top:0; left:0; right:0; height:82mm; }
.titles { position:absolute; right:12mm; top:9mm; text-align:right; width:110mm; }
.brand { font-weight:800; letter-spacing:.32em; font-size:11pt; color:#fff; }
.brandsub { font-size:7.5pt; letter-spacing:.22em; text-transform:uppercase; color:var(--lime); font-weight:600; margin-top:.6mm; }
.fsub { font-size:7pt; letter-spacing:.18em; text-transform:uppercase; color:var(--green); font-weight:600; margin-top:-1mm; }
.sec + .sec { margin-top:4mm; }
h3 { display:flex; align-items:flex-end; justify-content:space-between; }
.phead { display:flex; gap:1.5mm; font-family:Montserrat,sans-serif; font-size:6.8pt; font-weight:700; text-transform:uppercase; letter-spacing:.04em; color:var(--lime); padding-bottom:1.5mm; }
.prices { display:flex; gap:1.5mm; }
.pc { width:13mm; text-align:right; }
.desc b { color:var(--lime); font-weight:800; }
.hero2 { left:60mm; top:40mm; width:40mm; height:40mm; }
.hero2 span { font-size:7pt; padding:0 4mm; }
.qrs { position:absolute; right:10mm; bottom:22mm; display:flex; gap:2.5mm; }
.qr { width:17mm; text-align:center; }
.qrbox { width:17mm; height:17mm; background:#fff; border:0.5mm dashed var(--green); border-radius:1.5mm; display:flex; align-items:center; justify-content:center; font-weight:800; font-size:8pt; color:var(--green); }
.qrl { font-size:5.6pt; font-weight:700; color:var(--deep); text-transform:uppercase; letter-spacing:.03em; margin-top:.8mm; line-height:1.1; }
.hasqr .foot { bottom:5mm; }
.hasqr .fbrand { font-size:15pt; display:inline; } .hasqr .fsub { display:inline; margin-left:2mm; }
.hasqr .ftext, .hasqr .pageno { display:none; }
.longtitle h1 { font-size:40pt !important; }
.twoline h1 { font-size:38pt !important; line-height:.95; margin-top:1mm; margin-left:auto; max-width:68mm; }
.twoline .h1pt { margin-top:1.5mm; }
.portions main { bottom:60mm; }
.portions .cols { gap:8mm; } .portions .col + .col { padding-left:8mm; }
.portions .pc { width:12.5mm; } .portions .prices, .portions .phead { gap:1mm; }
.portions .phead { font-size:7.4pt; }
.portions .name { font-size:9.6pt !important; letter-spacing:0; }
.portions .price { font-size:9.6pt !important; }
.portions .dots { min-width:2mm; }
.portions .item { margin-bottom:6.5mm !important; }
.portions .desc { font-size:8pt !important; margin-top:.8mm !important; }
.portions h3 { font-size:28pt; margin-bottom:4mm; }
.portions .sec + .sec { margin-top:8mm; }
.portions .tag { font-size:6pt; }
h1 { font-family:'Kaushan Script',cursive; font-weight:400; font-size:46pt; line-height:1.05; color:#fff; margin-top:2mm;
  text-shadow:0 2px 6px rgba(0,0,0,.18); }
.page:not(.dense) h1 { font-size:50pt; }
.roomy .item { margin-bottom:11mm; } .roomy .name { font-size:13pt; } .roomy .price { font-size:13pt; } .roomy .desc { font-size:10pt; margin-top:1.4mm; }
.roomy h3 { font-size:28pt; margin-bottom:6mm; } .roomy .pill { font-size:10.5pt; margin-bottom:8mm; }
.page:not(.dense):not(.roomy) .item { margin-bottom:5mm; } .page:not(.dense):not(.roomy) .name { font-size:11.5pt; } .page:not(.dense):not(.roomy) .desc { font-size:9pt; }
main { padding-top:4mm; }
.sub { font-size:9pt; letter-spacing:.2em; text-transform:uppercase; color:var(--lime); font-weight:700; margin-top:1mm; }
.photo { position:absolute; border-radius:50%; background:
   radial-gradient(circle at 35% 30%, #fff 0, #f1ecd9 60%, #e4dcc2 100%);
   border:2.2mm solid #fff; box-shadow:0 3px 10px rgba(0,0,0,.18);
   display:flex; align-items:center; justify-content:center; text-align:center; }
.photo span { font-size:8pt; font-weight:600; color:#9a8f6e; letter-spacing:.06em; text-transform:uppercase; padding:0 6mm; }
.photo span::before { content:'Photo · '; color:#b9ae8c; font-weight:500; }
.photo.has { background-size:cover; background-position:center; background-color:#fff; }
.photo.has em { position:absolute; left:50%; bottom:-2.6mm; transform:translateX(-50%); white-space:nowrap; font-style:normal;
  background:#fff; color:var(--deep); font-size:6.6pt; font-weight:800; letter-spacing:.08em; text-transform:uppercase;
  padding:.7mm 2.6mm; border-radius:3mm; box-shadow:0 1px 4px rgba(0,0,0,.18); }
.npt { font-size:7.8pt; font-style:italic; color:var(--lime); margin-top:.3mm; letter-spacing:.01em; }
.desc i, .pill i, .note i, .ftext i { display:block; font-style:italic; opacity:.85; }
.desc i { font-size:.95em; }
.pill i { font-weight:500; font-size:.9em; }
.ftext i { font-weight:600; font-size:.92em; letter-spacing:.06em; }
.h1pt { font-size:9pt; font-weight:700; letter-spacing:.18em; text-transform:uppercase; color:#fff; margin-top:2.5mm; opacity:.9; }
h3 small { display:block; font-family:Montserrat,sans-serif; font-size:8pt; font-style:italic; letter-spacing:.06em; text-transform:uppercase; color:#eaf3d6; margin-top:-.5mm; }
.phead i, .qrl i, .photo.has em i { display:block; font-style:italic; font-weight:600; opacity:.85; }
.phead i { font-size:.9em; text-transform:none; }
.photo.has em i { font-size:.92em; letter-spacing:.04em; text-transform:none; text-align:center; }
.photo.has em { text-align:center; }
.vat { font-size:6.5pt; color:#8a9a7a; margin-top:1mm; letter-spacing:.04em; }
.hero { left:10mm; top:6mm; width:66mm; height:66mm; }
main { position:absolute; top:86mm; left:13mm; right:13mm; bottom:62mm; display:flex; flex-direction:column; }
.dense main { top:80mm; bottom:56mm; }
.pill { align-self:flex-start; background:var(--lime); color:var(--deep); font-weight:700; font-size:9pt;
  padding:1.6mm 5mm; border-radius:20mm; margin-bottom:5mm; letter-spacing:.02em; }
.cols { display:flex; gap:12mm; flex:1; }
.col { flex:1; display:flex; flex-direction:column; }
.col + .col { border-left:0.3mm solid rgba(230,239,180,.45); padding-left:12mm; }
h3 { font-family:'Kaushan Script',cursive; font-weight:400; font-size:22pt; color:var(--lime); margin-bottom:3mm; }
.item { margin-bottom:5.2mm; }
.dense .item { margin-bottom:2.6mm; } .dense .name { font-size:9.6pt; } .dense h3 { font-size:24pt; }
.row { display:flex; align-items:baseline; gap:2mm; }
.name { font-weight:800; font-size:10.5pt; text-transform:uppercase; letter-spacing:.03em; }

.dots { flex:1; border-bottom:0.5mm dotted rgba(255,255,255,.7); transform:translateY(-1mm); min-width:6mm; }
.price { font-weight:800; font-size:10.5pt; color:var(--lime); white-space:nowrap; }
.dense .price { font-size:9pt; }
.desc { font-size:8.2pt; color:#eaf3d6; margin-top:.8mm; line-height:1.35; }
.dense .desc { font-size:7.8pt; margin-top:.5mm; }
.tag { display:inline-block; margin-left:2mm; background:#f6d743; color:#4a3b00; font-size:6.8pt; font-weight:800;
  padding:.4mm 2mm; border-radius:2mm; letter-spacing:.04em; vertical-align:middle; text-transform:uppercase; }
.featrow { margin-bottom:4mm; padding:2.5mm 5mm; border:0.4mm solid var(--lime); border-radius:3mm; background:rgba(255,255,255,.08); }
.featrow .item { margin:0; }
.featrow .name { font-size:14pt; }
.featrow .name::after { content:'House favourite · Favorito da casa'; margin-left:3mm; font-size:7pt; background:var(--lime); color:var(--deep);
  padding:.5mm 2mm; border-radius:2mm; vertical-align:middle; letter-spacing:.06em; }
.featrow .price { font-size:13pt; }
.featrow .desc { font-size:9pt; }
footer { position:absolute; left:0; right:0; bottom:0; height:52mm; }
.pics .small { width:54mm; height:54mm; bottom:5mm; }
.pics .small span { font-size:8.5pt; }
.pics .small:nth-child(1) { left:8mm; }
.pics .small:nth-child(2) { left:58mm; bottom:2mm; }
.pics.n3 .small { width:46mm; height:46mm; }
.pics.n3 .small:nth-child(2) { left:49mm; }
.pics.n3 .small:nth-child(3) { left:90mm; bottom:6mm; }
.pics.n4 .small { width:39mm; height:39mm; }
.pics.n4 .small:nth-child(1) { left:6mm; bottom:6mm; }
.pics.n4 .small:nth-child(2) { left:39mm; bottom:3mm; }
.pics.n4 .small:nth-child(3) { left:72mm; bottom:7mm; }
.pics.n4 .small:nth-child(4) { left:105mm; bottom:3mm; }
.pics.n4 .small em { font-size:5.8pt; }
.foot { position:absolute; right:12mm; bottom:9mm; text-align:right; color:var(--deep); }
.fbrand { font-family:'Kaushan Script',cursive; font-size:22pt; color:var(--green); }
.ftext { font-size:8.5pt; font-weight:700; letter-spacing:.08em; text-transform:uppercase; margin-top:1mm; }
.pageno { font-size:7.5pt; color:#8a9a7a; margin-top:2mm; letter-spacing:.1em; }
"""

pages = sorted(menu["pages"], key=lambda p: p["order"])
doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Desi Dhaba Menu</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Kaushan+Script&family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
{"".join(page_html(p, len(pages)) for p in pages)}
</body></html>"""
os.makedirs(os.path.join(ROOT, "menu/v4"), exist_ok=True)
open(os.path.join(ROOT, "menu/v4/menu.html"), "w").write(doc)
print("wrote menu/v4/menu.html,", len(pages), "pages")
