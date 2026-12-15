# -*- coding: utf-8 -*-
"""
ricehuskproducts.com 目录站构建脚本（唯一模板源）
运行：python build_site.py
产出：本目录下 index/categories/products/about/contact/privacy/terms + sitemap.xml + robots.txt + assets/css + assets/js

边界（务必保持）：
- 全品类目录站，只按产品类型组织：碗/盘/杯/筷/饭盒/茶具
- 不碰砧板、不写场景指南、不做 OEM/定制能力页
- 卖点只用 BPA-free / plastic-free / reusable / SGS tested for food contact
- 全英文，不引流阿里国内站
"""
import os, json, html

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://ricehuskproducts.com"

# ---------- 数据 ----------
COMPANY = {
    "name": "Shenyang Kaixin Technology Co., Ltd.",
    "short": "Kaixin",
    "since": "2016",
    "email": "sophiexue@kaixinkeji.cn",
    "phone": "+8618302490920",
    "social": "sophiexue521@gmail.com",
    "address": "Room 1709, Building B20, No.858-20 Shangshengou Village, Hunnan District, Shenyang, Liaoning, China",
}

# 本站专用 Web3Forms key（绑定收件邮箱 sophiexue@kaixinkeji.cn，独立于其他站的共用 key）
WEB3FORMS_KEY = "35c4efc0-e6bb-4ad1-b7ca-ad090759f2c4"

CATEGORIES = [
    {"slug": "bowls",       "name": "Bowls",          "icon": "◡", "desc": "Rice, soup and noodle bowls in a range of capacities."},
    {"slug": "plates",      "name": "Plates",         "icon": "○", "desc": "Round, square and compartment plates for everyday serving."},
    {"slug": "cups",        "name": "Cups",           "icon": "▯", "desc": "Reusable cups and tumblers for hot and cold drinks."},
    {"slug": "chopsticks",  "name": "Chopsticks",     "icon": "Ⅱ", "desc": "Rice husk chopsticks and chopstick sets."},
    {"slug": "lunch-boxes", "name": "Lunch Boxes",    "icon": "▢", "desc": "Compact reusable boxes for meals on the go."},
    {"slug": "tea-sets",    "name": "Tea Sets",       "icon": "◍", "desc": "Tea cups and saucers made from rice husk fiber."},
    {"slug": "kids-tableware", "name": "Kids Tableware", "icon": "◇", "desc": "Children's dining sets: divided plate, bowl, cup and utensils in rice husk fiber."},
    {"slug": "cutting-boards", "name": "Cutting Boards", "icon": "▭", "desc": "Rice husk cutting boards in listed sizes and finishes."},
    {"slug": "rolling-pins", "name": "Rolling Pins",   "icon": "━", "desc": "Reusable rice husk rolling pins for dough and baking."},
    {"slug": "soap-dishes", "name": "Soap Dishes",     "icon": "▱", "desc": "Rice husk soap dishes and trays."},
    {"slug": "spoons",      "name": "Spoons",          "icon": "♧", "desc": "Reusable rice husk spoons and serving utensils."},
]

# 每条：slug, cat, name, code, img, specs(dict), intro, bullets(list)
PRODUCTS = [
    # ---- Bowls ----
    dict(slug="nesting-bowls", cat="bowls", name="Nesting Bowls, 4-Piece Set", code="KX-BWL-NEST", img="bowl-nesting-set.jpg",
         specs=[("Sizes", "Ø 12 / 14 / 16 / 18 cm"), ("Material", "Rice husk fiber, food-grade"), ("Capacity", "250 / 350 / 500 / 700 ml"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="Four bowls that stack neatly into one compact pile. The graded sizes cover snacks, rice, soup and noodles, and the natural grain keeps a consistent look across the set.",
         bullets=["Nest together for compact storage", "Four capacities in one set", "BPA-free and plastic-free"]),
    dict(slug="rice-bowl", cat="bowls", name="Rice Bowl", code="KX-BWL-RICE", img="rice-bowl-single.jpg",
         specs=[("Size", "Ø 12.6 × 6.5 cm"), ("Capacity", "420 ml"), ("Material", "Rice husk fiber, food-grade"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="A mid-size bowl shaped for everyday rice and soup. The rounded profile is easy to hold and the weight sits steady on the table.",
         bullets=["420 ml everyday capacity", "Rounded rim, comfortable grip", "Reusable and SGS tested for food contact"]),
    # ---- Plates ----
    dict(slug="square-plates", cat="plates", name="Square Plates", code="KX-PLT-SQR", img="square-plate-set.jpg",
         specs=[("Sizes", "20.5 / 23 / 28 cm"), ("Material", "Rice husk fiber, food-grade"), ("Shape", "Square"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="Square plates with a clean rim and a flat well. The straight edges make portions look tidy, and the three sizes work from side plates to shared dishes.",
         bullets=["Three diameters", "Stackable flat profile", "BPA-free and plastic-free"]),
    dict(slug="compartment-plate", cat="plates", name="Compartment Plate", code="KX-PLT-COMP", img="compartment-plate-green.jpg",
         specs=[("Size", "35.5 × 26 × 2.4 cm"), ("Material", "Rice husk fiber, food-grade"), ("Compartments", "3"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="A divided plate with three separate wells, so main dishes and sides stay apart. The raised outer rim helps keep sauces in place.",
         bullets=["Three divided sections", "Raised spill-resistant rim", "SGS tested for food contact"]),
    dict(slug="round-plates", cat="plates", name="Round Plates", code="KX-PLT-RND", img="round-plate-floral.jpg",
         specs=[("Sizes", "Ø 17.2 / 20.4 / 22.5 / 25.2 cm"), ("Material", "Rice husk fiber, food-grade"), ("Shape", "Round"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="A round plate with a subtle pressed pattern near the rim. Four diameters cover starter, main and shared serving sizes.",
         bullets=["Four diameters", "Lightweight stacked form", "Reusable and BPA-free"]),
    # ---- Cups ----
    dict(slug="cup-set", cat="cups", name="Cups, Natural Tone", code="KX-CUP-NAT", img="cup-natural-set.jpg",
         specs=[("Sizes", "10 / 12 / 14 / 16 oz"), ("Material", "Rice husk fiber, food-grade"), ("Color", "Natural rice husk"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="Straight-sided cups in the natural fiber tone. The wall keeps a comfortable thickness and the graded volumes suit water, tea and coffee.",
         bullets=["Four volume options", "Natural fiber finish", "Plastic-free and reusable"]),
    dict(slug="printed-cups", cat="cups", name="Cups, Printed Pattern", code="KX-CUP-PRT", img="cup-color-set.jpg",
         specs=[("Sizes", "10 / 12 / 14 / 16 oz"), ("Material", "Rice husk fiber, food-grade"), ("Finish", "Printed pattern"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="The same cup form with a surface pattern for added color. The print sits on the outer wall and the interior stays in the natural fiber tone.",
         bullets=["Patterned outer wall", "Four volume options", "SGS tested for food contact"]),
    # ---- Lunch boxes ----
    dict(slug="lunch-box", cat="lunch-boxes", name="Lunch Box with Lid", code="KX-LBX-STD", img="lunch-box-closed.jpg",
         specs=[("Size", "17.8 × 12.5 × 5.6 cm"), ("Material", "Rice husk fiber, food-grade"), ("Compartments", "2"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="A shallow rectangular box with a fitted lid. Two sections keep a main dish and a side separate, and the flat shape slides easily into a bag.",
         bullets=["Fitted lid", "Two sections", "BPA-free and reusable"]),
    dict(slug="lunch-box-divided", cat="lunch-boxes", name="Divided Lunch Box", code="KX-LBX-DIV", img="lunch-box-open.jpg",
         specs=[("Size", "17.8 × 12.5 × 5.6 cm"), ("Material", "Rice husk fiber, food-grade"), ("Compartments", "2"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="The same box shown open: a deep main well and a smaller divided section. Built for repeated daily use rather than single servings.",
         bullets=["Open-view divided layout", "Deep main well", "SGS tested for food contact"]),
    # ---- Chopsticks (占位，等图) ----
    dict(slug="rice-husk-chopsticks", cat="chopsticks", name="Rice Husk Chopsticks", code="KX-CHP-STD", img=None,
         specs=[("Length", "To be confirmed"), ("Material", "Rice husk fiber, food-grade"), ("Type", "Reusable"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="A reusable chopstick design in rice husk fiber. Detailed dimensions and images will be added once the product photography is available.",
         bullets=["Reusable design", "Plastic-free material", "SGS tested for food contact"], placeholder=True),
    dict(slug="chopsticks-set", cat="chopsticks", name="Chopstick Set", code="KX-CHP-SET", img=None,
         specs=[("Length", "To be confirmed"), ("Material", "Rice husk fiber, food-grade"), ("Type", "Multi-pair set"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="A multi-pair chopstick set for households and shared tables. Detailed dimensions and images will be added once the product photography is available.",
         bullets=["Multi-pair set", "BPA-free material", "Reusable"], placeholder=True),
    # ---- Tea sets (占位，等图) ----
    dict(slug="tea-cup", cat="tea-sets", name="Tea Cup", code="KX-TEA-CUP", img=None,
         specs=[("Capacity", "To be confirmed"), ("Material", "Rice husk fiber, food-grade"), ("Type", "Tea cup"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="A rice husk tea cup sized for everyday hot drinks. Detailed dimensions and images will be added once the product photography is available.",
         bullets=["For hot drinks", "Plastic-free material", "SGS tested for food contact"], placeholder=True),
    dict(slug="tea-saucer", cat="tea-sets", name="Tea Saucer", code="KX-TEA-SCR", img=None,
         specs=[("Size", "To be confirmed"), ("Material", "Rice husk fiber, food-grade"), ("Type", "Saucer"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="A matching saucer to sit under the tea cup. Detailed dimensions and images will be added once the product photography is available.",
         bullets=["Matching saucer", "BPA-free material", "Reusable"], placeholder=True),
    # ---- Kids tableware ----
    dict(slug="kids-dining-set", cat="kids-tableware", name="Kids Dining Set", code="KX-KID-SET", img="kids-dining-set.jpg",
         specs=[("Pieces", "Divided plate, bowl, cup, spoon, fork"), ("Bowl", "250 ml / 100 g"), ("Material", "Rice husk fiber, food-grade"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="A children's dining set built around a divided plate, with a bowl, cup, spoon and fork. The double-ear bowl is sized at 250 ml.",
         bullets=["Five-piece children's set", "Divided plate and double-ear bowl", "BPA-free and reusable"]),
    # ---- Cutting boards (目录级陈列，不写指南/养护/场景) ----
    dict(slug="cutting-board-natural", cat="cutting-boards", name="Rice Husk Cutting Board, Natural Set", code="KX-CBD-NAT", img="cutting-board-natural-set.jpg",
         specs=[("Sizes", "460 × 340 × 8.5 mm / 400 × 280 × 8.5 mm / 300 × 230 × 8.5 mm"), ("Material", "Rice husk fiber with food-grade starch binder"), ("Thickness", "8.5 mm"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="Rice husk cutting boards in three listed sizes with a hanging hole. Natural fiber finish, sold as a set.",
         bullets=["Three listed sizes", "8.5 mm thickness", "BPA-free and plastic-free"]),
    dict(slug="cutting-board-rim", cat="cutting-boards", name="Rice Husk Cutting Board with Colour Rim", code="KX-CBD-RIM", img="cutting-board-colour-rim.jpg",
         specs=[("Sizes", "460 × 340 × 8.5 mm / 400 × 280 × 8.5 mm / 300 × 230 × 8.5 mm"), ("Material", "Rice husk fiber with food-grade starch binder"), ("Thickness", "8.5 mm"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="A rice husk cutting board with a colour-trimmed rim and hanging hole. Listed in the same three sizes as the natural finish.",
         bullets=["Colour rim finish", "Three listed sizes", "Reusable and SGS tested for food contact"]),
    # ---- Rolling pins ----
    dict(slug="rolling-pin-pair", cat="rolling-pins", name="Rolling Pins, Pair", code="KX-RPN-PAIR", img="rolling-pin-pair.jpg",
         specs=[("Size", "280 mm"), ("Weight", "230 g each"), ("Material", "Rice husk fiber, food-grade"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="A pair of smooth, tapered rolling pins in rice husk fiber. Each measures 280 mm and weighs 230 g.",
         bullets=["Two pins per set", "280 mm length", "Smooth, lightweight finish"]),
    dict(slug="rolling-pin-single", cat="rolling-pins", name="Rolling Pin, Single", code="KX-RPN-SGL", img="rolling-pin-single.jpg",
         specs=[("Size", "280 mm"), ("Weight", "230 g"), ("Material", "Rice husk fiber, food-grade"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="A single tapered rolling pin for dough and baking. The 280 mm body has a smooth, ergonomic profile.",
         bullets=["280 mm length", "230 g weight", "Plastic-free and reusable"]),
    # ---- Soap dishes (占位，等图) ----
    dict(slug="soap-dish", cat="soap-dishes", name="Rice Husk Soap Dish", code="KX-SAP-DSH", img=None,
         specs=[("Size", "To be confirmed"), ("Material", "Rice husk fiber, food-grade"), ("Type", "Soap dish / tray"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="A rice husk soap dish for bar soap. Detailed dimensions and images will be added once the product photography is available.",
         bullets=["Rice husk fiber tray", "Reusable design", "Plastic-free material"], placeholder=True),
    # ---- Spoons (占位，等图) ----
    dict(slug="rice-husk-spoon", cat="spoons", name="Rice Husk Spoon", code="KX-SPN-STD", img=None,
         specs=[("Size", "To be confirmed"), ("Material", "Rice husk fiber, food-grade"), ("Type", "Reusable spoon"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="A reusable spoon in rice husk fiber. Detailed dimensions and images will be added once the product photography is available.",
         bullets=["Reusable spoon", "BPA-free material", "SGS tested for food contact"], placeholder=True),
    dict(slug="serving-spoon", cat="spoons", name="Serving Spoon", code="KX-SPN-SRV", img=None,
         specs=[("Size", "To be confirmed"), ("Material", "Rice husk fiber, food-grade"), ("Type", "Serving spoon"), ("Heat resistance", "−30 °C to 120 °C")],
         intro="A larger rice husk spoon for serving. Detailed dimensions and images will be added once the product photography is available.",
         bullets=["Serving size", "Plastic-free material", "Reusable"], placeholder=True),
]

PROD_BY_SLUG = {p["slug"]: p for p in PRODUCTS}
CAT_BY_SLUG = {c["slug"]: c for c in CATEGORIES}


# ---------- 工具 ----------
def w(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    return full


def product_url(p):
    return f"{SITE}/products/{p['slug']}.html"


def img_url(p):
    return f"{SITE}/assets/img/products/{p['img']}" if p["img"] else None


def esc(s):
    return html.escape(str(s), quote=True)


# ---------- 页面骨架 ----------
def head(title, desc, url, image=None, extra=""):
    og_img = f'  <meta property="og:image" content="{esc(image or SITE + "/assets/img/og-default.jpg")}">\n'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)} | Kaixin Rice Husk Products</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{esc(url)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)} | Kaixin Rice Husk Products">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{esc(url)}">
{og_img}<link rel="stylesheet" href="/assets/css/style.css">
{extra}</head>
'''


def nav(active=""):
    links = '<a href="/index.html" class="brand"><span class="brand-mark">KX</span><span class="brand-name">Rice Husk Products</span></a>'
    links += '<nav class="cat-nav">' + "".join(
        f'<a href="/categories/{c["slug"]}.html" class="{"active" if active==c["slug"] else ""}">{esc(c["name"])}</a>'
        for c in CATEGORIES) + "</nav>"
    links += '<a class="nav-cta" href="/contact.html">Request a Quote</a>'
    return f'<header class="site-head"><div class="head-inner">{links}</div></header>'


def footer():
    cats = "".join(f'<a href="/categories/{c["slug"]}.html">{esc(c["name"])}</a>' for c in CATEGORIES)
    return f'''<footer class="site-foot">
<div class="foot-grid">
  <div><div class="foot-brand">KX / RICE HUSK PRODUCTS</div><p>A product catalogue of rice husk tableware by {esc(COMPANY["name"])}, operating since {COMPANY["since"]}.</p></div>
  <div><div class="foot-h">Browse</div>{cats}</div>
  <div><div class="foot-h">Company</div><a href="/about.html">About</a><a href="/contact.html">Contact</a><a href="/privacy.html">Privacy</a><a href="/terms.html">Terms</a></div>
  <div><div class="foot-h">Enquiries</div><a href="mailto:{COMPANY['email']}">{COMPANY['email']}</a><a href="tel:{COMPANY['phone']}">{COMPANY['phone']}</a><p class="foot-addr">{esc(COMPANY["address"])}</p></div>
</div>
<div class="foot-bar">© {COMPANY["since"]}–2026 {esc(COMPANY["name"])}. All rights reserved.</div>
</footer>'''


def page(title, desc, url, active, body, image=None, extra=""):
    return head(title, desc, url, image, extra) + f'''<body>
{nav(active)}
<main>{body}</main>
{footer()}
<script src="/assets/js/main.js" defer></script>
</body>
</html>
'''


def product_card(p):
    if p["img"]:
        media = f'<img src="/assets/img/products/{esc(p["img"])}" alt="{esc(p["name"])}" loading="lazy">'
    else:
        media = '<div class="ph"><span>Image available on request</span></div>'
    size = p["specs"][0][1]
    return f'''<a class="pcard" href="/products/{esc(p["slug"])}.html">
  <div class="pcard-media">{media}<span class="tag">SGS tested</span></div>
  <div class="pcard-body"><div class="pcard-cat">{esc(CAT_BY_SLUG[p["cat"]]["name"])}</div>
  <div class="pcard-name">{esc(p["name"])}</div><div class="pcard-spec">{esc(size)}</div>
  <div class="pcard-code">{esc(p["code"])}</div></div>
</a>'''


def related(p, n=3):
    others = [x for x in PRODUCTS if x["cat"] == p["cat"] and x["slug"] != p["slug"]]
    others += [x for x in PRODUCTS if x["cat"] != p["cat"]]
    cards = "".join(product_card(x) for x in others[:n])
    return f'<section class="section"><div class="sec-head"><h2>Related products</h2></div><div class="grid">{cards}</div></section>'


# ---------- 各页 ----------
def build_home():
    cat_cards = "".join(
        f'''<a class="ccard" href="/categories/{c["slug"]}.html">
          <span class="ccard-icon">{c["icon"]}</span>
          <span class="ccard-name">{esc(c["name"])}</span>
          <span class="ccard-desc">{esc(c["desc"])}</span>
          <span class="ccard-count">{len([p for p in PRODUCTS if p["cat"]==c["slug"]])} products →</span>
        </a>''' for c in CATEGORIES)
    hot = [p for p in PRODUCTS if p["img"]][:6]
    body = f'''<section class="hero">
  <div class="hero-inner">
    <div class="eyebrow">PRODUCT CATALOGUE · SHENYANG KAIXIN TECHNOLOGY · SINCE 2016</div>
    <h1>Rice husk tableware,<br>listed by product type.</h1>
    <p class="hero-lead">A straightforward catalogue of reusable rice husk products — bowls, plates, cups, chopsticks, lunch boxes, tea sets, kids tableware, cutting boards, rolling pins, soap dishes and spoons. Each item is made from rice husk fiber and SGS tested for food contact.</p>
    <div class="hero-badges"><span>BPA-free</span><span>Plastic-free</span><span>Reusable</span><span>SGS tested</span></div>
  </div>
</section>
<section class="section"><div class="sec-head"><div><div class="eyebrow">01 / CATEGORIES</div><h2>Browse by category</h2></div></div>
<div class="cat-grid">{cat_cards}</div></section>
<section class="section"><div class="sec-head"><div><div class="eyebrow">02 / SELECTED ITEMS</div><h2>Products in this catalogue</h2></div><a class="text-link" href="/categories/bowls.html">Start with bowls →</a></div>
<div class="grid">{"".join(product_card(p) for p in hot)}</div></section>
<section class="cta-band"><div><div class="eyebrow">ENQUIRIES</div><h2>Need specifications or a quotation?</h2><p>Send a note with the product code and quantity. We will reply with the specification sheet and available options.</p></div><a class="btn" href="/contact.html">Contact us →</a></section>
'''
    return page("Rice Husk Products Catalogue", "Browse rice husk bowls, plates, cups, chopsticks, lunch boxes, kids tableware, cutting boards, rolling pins, soap dishes and spoons by product type. BPA-free, plastic-free, reusable and SGS tested for food contact.", SITE + "/index.html", "", body)


def build_category(c):
    ps = [p for p in PRODUCTS if p["cat"] == c["slug"]]
    cards = "".join(product_card(p) for p in ps)
    body = f'''<section class="page-top"><div class="eyebrow">CATALOGUE / {esc(c["name"]).upper()}</div>
<h1>{esc(c["name"])}</h1><p>{esc(c["desc"])}</p><div class="crumb"><a href="/index.html">Home</a> / {esc(c["name"])}</div></section>
<section class="section"><div class="sec-head"><div class="eyebrow">{len(ps)} LISTED PRODUCTS</div></div>
<div class="grid">{cards}</div></section>
<section class="cta-band"><div><div class="eyebrow">ENQUIRIES</div><h2>Ask about this category</h2><p>Tell us which product code you are looking at and we will send the specification sheet.</p></div><a class="btn" href="/contact.html">Contact us →</a></section>
'''
    return page(f'{c["name"]} — Rice Husk Products', c["desc"] + " BPA-free, plastic-free, reusable and SGS tested for food contact.", f'{SITE}/categories/{c["slug"]}.html', c["slug"], body)


def build_product(p):
    if p["img"]:
        media = f'<img src="/assets/img/products/{esc(p["img"])}" alt="{esc(p["name"])}">'
    else:
        media = '<div class="ph large"><span>Image available on request</span></div>'
    specs = "".join(f'<div class="spec-row"><span>{esc(k)}</span><strong>{esc(v)}</strong></div>' for k, v in p["specs"])
    bullets = "".join(f'<li>{esc(b)}</li>' for b in p["bullets"])
    c = CAT_BY_SLUG[p["cat"]]
    body = f'''<section class="page-top"><div class="eyebrow">CATALOGUE / {esc(c["name"]).upper()} / {esc(p["code"])}</div>
<h1>{esc(p["name"])}</h1><div class="crumb"><a href="/index.html">Home</a> / <a href="/categories/{c["slug"]}.html">{esc(c["name"])}</a> / {esc(p["name"])}</div></section>
<section class="section product-layout">
  <div class="product-media">{media}</div>
  <div class="product-info">
    <div class="eyebrow">PRODUCT CODE {esc(p["code"])}</div>
    <p class="lead">{esc(p["intro"])}</p>
    <h2>Specifications</h2><div class="spec-table">{specs}</div>
    <h2>Details</h2><ul class="bullets">{bullets}</ul>
    <div class="claims"><span>BPA-free</span><span>Plastic-free</span><span>Reusable</span><span>SGS tested for food contact</span></div>
    <a class="btn" href="/contact.html?product={esc(p["code"])}">Request a Quote →</a>
  </div>
</section>
{related(p)}
'''
    return page(f'{p["name"]} — {c["name"]}', p["intro"][:155], product_url(p), p["cat"], body, img_url(p))


def build_about():
    body = '''<section class="page-top"><div class="eyebrow">COMPANY</div><h1>About Kaixin Rice Husk Products</h1>
<p>A product catalogue from a rice husk tableware manufacturer in Shenyang, China.</p></section>
<section class="section prose"><h2>Who we are</h2>
<p>Shenyang Kaixin Technology Co., Ltd. has been making rice husk tableware since 2016. The company works with rice husk fiber to produce reusable items for everyday food service and home use.</p>
<h2>What this site covers</h2>
<p>This site is a product catalogue. It lists our rice husk products by type — bowls, plates, cups, chopsticks, lunch boxes, tea sets, kids tableware, cutting boards, rolling pins, soap dishes and spoons — with dimensions, materials and handling notes on each page. Entries are kept short and factual.</p>
<h2>Materials and testing</h2>
<p>Products on this site are made from rice husk fiber with a food-grade binder. They are BPA-free, plastic-free and reusable. Production is supported by SGS testing for food contact.</p>
<h2>Enquiries</h2>
<p>To ask about a product code, dimensions or availability, use the <a href="/contact.html">contact page</a>. We reply by email with the relevant specification sheet.</p>
</section>'''
    return page("About", "Shenyang Kaixin Technology Co., Ltd., making rice husk tableware since 2016. This site is a product catalogue organised by product type.", SITE + "/about.html", "", body)


def build_contact():
    body = f'''<section class="page-top"><div class="eyebrow">ENQUIRIES</div><h1>Contact</h1>
<p>Send a product code and quantity and we will reply with specifications and options.</p></section>
<section class="section contact-layout">
<form class="cform" id="inquiry-form" action="https://api.web3forms.com/submit" method="POST">
  <input type="hidden" name="access_key" value="{WEB3FORMS_KEY}">
  <input type="hidden" name="subject" value="ricehuskproducts.com enquiry">
  <div class="form-ok" id="form-ok" style="display:none"></div>
  <label>Name<input type="text" name="name" required placeholder="Your name"></label>
  <label>Email<input type="email" name="email" required placeholder="you@company.com"></label>
  <label>Company<input type="text" name="company" placeholder="Company name"></label>
  <label>Product code<input type="text" name="product" placeholder="e.g. KX-BWL-RICE"></label>
  <label>Message<textarea name="message" rows="6" required placeholder="Quantity, destination market, questions..."></textarea></label>
  <button class="btn" type="submit">Send enquiry →</button>
  <p class="form-note">We reply by email. No phone call is needed.</p>
</form>
<aside class="cdetails"><div class="eyebrow">DETAILS</div>
<h3>Email</h3><p><a href="mailto:{COMPANY['email']}">{COMPANY['email']}</a></p>
<h3>Phone / WhatsApp</h3><p><a href="tel:{COMPANY['phone']}">{COMPANY['phone']}</a></p>
<h3>Facebook / Instagram</h3><p><a href="mailto:{COMPANY['social']}">{COMPANY['social']}</a></p>
<h3>Company</h3><p>{esc(COMPANY['name'])}<br>Operating since {COMPANY['since']}</p>
<h3>Address</h3><p>{esc(COMPANY['address'])}</p>
</aside>
</section>'''
    return page("Contact", "Contact Shenyang Kaixin Technology about rice husk product specifications and quotations.", SITE + "/contact.html", "", body)


def build_privacy():
    body = f'''<section class="page-top"><div class="eyebrow">LEGAL</div><h1>Privacy Policy</h1></section>
<section class="section prose">
<h2>Information we collect</h2>
<p>When you use the enquiry form, we receive the name, email address, company name, product code and message you choose to enter. We do not collect payment information on this site.</p>
<h2>How we use it</h2>
<p>We use enquiry details only to respond to your request and to send the relevant product specifications. We do not sell enquiry details to third parties.</p>
<h2>Form delivery</h2>
<p>The enquiry form is delivered through Web3Forms, a third-party form service. Your submission is passed to us by that service so that we can reply by email.</p>
<h2>Contact</h2>
<p>Questions about this policy can be sent to <a href="mailto:{COMPANY['email']}">{COMPANY['email']}</a>.</p>
</section>'''
    return page("Privacy Policy", "How enquiry information is handled on ricehuskproducts.com.", SITE + "/privacy.html", "", body)


def build_terms():
    body = f'''<section class="page-top"><div class="eyebrow">LEGAL</div><h1>Terms of Use</h1></section>
<section class="section prose">
<h2>Use of this site</h2>
<p>This site is a product catalogue. Information is provided to describe product types, dimensions and materials. Product details may change; the specification sheet sent in reply to an enquiry is the reference for any order discussion.</p>
<h2>No offer</h2>
<p>Nothing on this site is a binding offer to sell. Prices, availability and minimum quantities are confirmed in writing after an enquiry.</p>
<h2>Intellectual property</h2>
<p>Text and product images on this site belong to Shenyang Kaixin Technology Co., Ltd. or are used with permission. Please do not reproduce them without consent.</p>
<h2>Contact</h2>
<p>Questions about these terms can be sent to <a href="mailto:{COMPANY['email']}">{COMPANY['email']}</a>.</p>
</section>'''
    return page("Terms of Use", "Terms for using the ricehuskproducts.com product catalogue.", SITE + "/terms.html", "", body)


def build_sitemap():
    urls = [SITE + "/index.html", SITE + "/about.html", SITE + "/contact.html", SITE + "/privacy.html", SITE + "/terms.html"]
    urls += [f'{SITE}/categories/{c["slug"]}.html' for c in CATEGORIES]
    urls += [product_url(p) for p in PRODUCTS]
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    lines += [f"  <url><loc>{esc(u)}</loc></url>" for u in urls]
    lines += ["</urlset>", ""]
    w("sitemap.xml", "\n".join(lines))
    return len(urls)


def build_robots():
    w("robots.txt", f'''User-agent: *
Allow: /

Sitemap: {SITE}/sitemap.xml
''')


def main():
    pages = []
    pages.append(w("index.html", build_home()))
    for c in CATEGORIES:
        pages.append(w(f'categories/{c["slug"]}.html', build_category(c)))
    for p in PRODUCTS:
        pages.append(w(f'products/{p["slug"]}.html', build_product(p)))
    pages.append(w("about.html", build_about()))
    pages.append(w("contact.html", build_contact()))
    pages.append(w("privacy.html", build_privacy()))
    pages.append(w("terms.html", build_terms()))
    n = build_sitemap()
    build_robots()
    print(f"pages: {len(pages)}  sitemap urls: {n}")


if __name__ == "__main__":
    main()
