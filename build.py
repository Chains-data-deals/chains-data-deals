#!/usr/bin/env python3
"""Builds the static site from src/offers.json. Edit prices there, then run:  python build.py"""
import json, html, shutil, pathlib
ROOT = pathlib.Path(__file__).parent
D = json.loads((ROOT / "src/offers.json").read_text(encoding="utf-8"))
SITE = "https://chainsdatadeals.com"; NAME = "CHAINS KAZA DATA SOLUTIONS"; TILL = D["till"]; TEL = D["phone_intl"]; LASTMOD = "2026-12-01"
e = html.escape

P = {  # inline icons
 "data": '<path d="M5 12.5a10 10 0 0 1 14 0M8.2 15.5a5.6 5.6 0 0 1 7.6 0M12 19h.01M2 9.2a14.5 14.5 0 0 1 20 0"/>',
 "minutes": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2Z"/>',
 "sms": '<path d="M21 12a8 8 0 0 1-11.7 7L4 20l1.1-4.6A8 8 0 1 1 21 12Z"/><path d="M8.5 11h7M8.5 14h4"/>',
 "till": '<path d="M5 3h14v18l-3-2-2 2-2-2-2 2-2-2-3 2Z"/><path d="M9 8h6M9 12h6"/>',
 "shop": '<path d="M5 8h14l-1 12H6Z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
 "app": '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 7 8.5 6 8.5-6"/>',
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2Z"/>',
 "wa": '<path d="M20.5 11.7a8.5 8.5 0 0 1-12.6 7.4L3 20.5l1.4-4.7a8.5 8.5 0 1 1 16.1-4.1Z"/><path d="M9 8.5c.5 3 2.7 5.2 5.7 6l1-1.4-1.9-.9-.8.8c-.9-.4-1.700-1.200-2.100-2.100l.8-.8-.9-1.900Z"/>',
 "copy": '<rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V6a2 2 0 0 1 2-2h8"/>',
 "check": '<path d="m5 12.500 4.500 4.500L19 7.500"/>',
 "moon": '<path d="M20 14.500A8 8 0 0 1 9.500 4a8 8 0 1 0 10.500 10.500Z"/>',
 "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.900 4.900l1.400 1.400M17.700 17.700l1.400 1.400M2 12h2M20 12h2M4.900 19.100l1.400-1.400M17.700 6.300l1.400-1.400"/>',
 "back": '<path d="M19 12H5M11 6l-6 6 6 6"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
}
def ico(n, c=""): return f'<svg class="ico {c}" viewBox="0 0 24 24" aria-hidden="true">{P[n]}</svg>'

FAQ = [
 ("How do I pay with Till?", f"Open M-PESA, choose Lipa na M-PESA, then Buy Goods &amp; Services. Enter Till number {TILL}, type the exact amount of the offer you want, enter your M-PESA PIN and confirm."),
 ("Why must I pay the exact amount?", "Each offer is matched to its price. Paying the exact amount of the offer you picked is how the purchase is recognised and delivered automatically."),
 ("How fast is delivery?", "Purchases are automated and your selected offer is delivered instantly."),
 ("What is the difference between Data deals and Tunukiwa deals?", "Data deals can be bought once per day per line. Tunukiwa deals can be bought many times per day."),
 ("What does 11PM–7AM mean on some offers?", "Those bundles are only usable between 11PM and 7AM, for the validity shown (for example 1 hour)."),
 ("Is CHAINS KAZA DATA SOLUTIONS part of Safaricom?", "No. We are a registered Kenyan business and an independent retailer of Safaricom data, minutes and SMS. Safaricom is a trademark of Safaricom PLC."),
 ("How can I contact support?", f"Call {D['phone']} or email {D['email']}."),
]

def head(title, desc, path, ld=""):
    url = SITE + "/" + path
    return f'''<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#F5F7F6"><title>{e(title)}</title>
<meta name="description" content="{e(desc)}"><meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/assets/chains-kaza-logo.png">
<meta name="twitter:card" content="summary"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="192x192" href="/assets/icon-192.png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><link rel="manifest" href="manifest.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700;12..96,800&family=DM+Sans:wght@400;600;700&display=swap">
<script>try{{var t=localStorage.getItem("ck-theme")||(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light");document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<link rel="stylesheet" href="style.css?v=2"><script src="script.js?v=2" defer></script>
{ld}</head>
'''
def ldj(o): return f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>\n'
BUSINESS = {"@context":"https://schema.org","@type":"OnlineStore","@id":SITE+"/#business","name":NAME,"url":SITE+"/","logo":SITE+"/assets/chains-kaza-logo.png","telephone":TEL,"email":D["email"],"areaServed":{"@type":"Country","name":"Kenya"},"description":"Registered Kenyan business selling Safaricom data bundles, minutes and SMS. Pay with M-PESA Till, shop online or use the mobile app."}

LINKS = [("index.html#offers","Offers"),("till-offers.html","Buy with Till"),("about.html","About"),("index.html#faq","FAQ"),("index.html#contact","Contact")]
def header(active=""):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h.split("#")[0]==active and "#" not in h else ""}>{t}</a>' for h,t in LINKS)
    mob = "".join(f'<a href="{h}">{t}</a>' for h,t in LINKS)
    return f'''<body><a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="container header-inner">
<a class="brand" href="index.html" aria-label="{NAME} home"><img src="assets/logo-96.webp" width="44" height="44" alt=""><span>CHAINS KAZA<small>DATA SOLUTIONS</small></span></a>
<nav class="nav" aria-label="Main">{nav}</nav>
<div class="header-tools">
<button class="btn btn-primary btn-sm header-till" data-copy="{TILL}" data-msg="Till number {TILL} copied">{ico("copy")} Till {TILL}</button>
<button class="icon-btn theme-toggle" type="button" aria-label="Switch to dark theme">{ico("moon","moon")}{ico("sun","sun")}</button>
<button class="icon-btn menu-btn" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="Menu">{ico("menu")}</button></div></div>
<nav class="mobile-nav" id="mobile-nav" aria-label="Mobile"><div class="container">{mob}</div></nav></header>
'''
def footer():
    return f'''<div class="call-fab"><a class="btn btn-gold" href="tel:{TEL}">{ico("phone")} Call support</a></div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<footer class="site-footer"><div class="container"><div class="foot">
<div><a class="brand" href="index.html"><img src="assets/logo-96.webp" width="44" height="44" alt=""><span>CHAINS KAZA<small>DATA SOLUTIONS</small></span></a><p>Safaricom data, minutes and SMS from a registered Kenyan business.</p></div>
<div><h4>Shop</h4><ul><li><a href="data-offers.html">Data offers</a></li><li><a href="minutes-offers.html">Minutes offers</a></li><li><a href="sms-offers.html">SMS offers</a></li><li><a href="till-offers.html">All Till offers</a></li><li><a href="{D['shop']}" rel="noopener">Online shop</a></li></ul></div>
<div><h4>Company</h4><ul><li><a href="about.html">About us</a></li><li><a href="index.html#faq">FAQ</a></li><li><a href="tel:{TEL}">{D['phone']}</a></li><li><a href="mailto:{D['email']}">{D['email']}</a></li><li><a href="{D['whatsapp']}" target="_blank" rel="noopener noreferrer">WhatsApp channel</a></li></ul></div></div>
<div class="legal"><span>© <span id="year">2026</span> {NAME}</span><span>Safaricom is a trademark of Safaricom PLC. {NAME} is an independent retailer.</span></div></div></footer>
</body></html>
'''
def back_btn(label="Back", href="index.html"):
    return f'<a class="btn btn-ghost btn-sm back" href="{href}" data-back>{ico("back")} {label}</a>'
def ci(n):
    if n == "wa":
        return '<span class="ci"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#25D366"/><g transform="translate(4.8 4.8) scale(.6)" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' + P["wa"] + '</g></svg></span>'
    return f'<span class="ci"><img src="assets/{n}-icon.webp" width="28" height="28" alt=""></span>'
def plate(cls=""):
    return f'<div class="plate {cls}"><div><span>M-PESA Buy Goods &amp; Services · Till number</span><b>{TILL}</b></div><button class="btn btn-sm" data-copy="{TILL}" data-msg="Till number {TILL} copied">{ico("copy")} Copy</button></div>'
STEPS = ["Open M-PESA.","Select <b>Lipa na M-PESA</b>.","Select <b>Buy Goods &amp; Services</b>.",f"Enter Till number <b>{TILL}</b>.","Enter the exact amount of your offer.","Enter your M-PESA PIN and confirm."]
def pay_block(what="offer"):
    steps = "".join(f"<li>{s.replace('your offer','your '+what)}</li>" for s in STEPS)
    return f'''<section class="section" id="how-to-pay"><div class="container pay"><div><h2>How to pay with Till</h2><p class="lead" style="margin:.8rem 0 1.5rem">Six steps on your phone. No account or sign-up needed.</p><ol class="steps">{steps}</ol></div>
<div class="assure"><h3>After you pay</h3><ul><li>{ico("check")} Delivered instantly</li><li>{ico("check")} Automated purchases</li><li>{ico("check")} Support by phone and email</li></ul>{plate("plate-lg")}<a class="btn btn-ghost" href="tel:{TEL}">{ico("phone")} Customer care {D['phone']}</a></div></div></section>
'''
def contact():
    return f'''<section class="section" id="contact"><div class="container"><div class="contact"><div><h2>Need help with an offer or payment?</h2><p class="lead">Call or email {NAME} and we will help you sort it out.</p></div>
<div class="contact-links"><a href="tel:{TEL}">{ci("phone")}<span>{D['phone']}<small>Call customer care</small></span></a><a href="mailto:{D['email']}">{ci("gmail")}<span>{D['email']}<small>Send us an email</small></span></a><a href="{D['whatsapp']}" target="_blank" rel="noopener noreferrer">{ci("wa")}<span>WhatsApp channel<small>Offers and updates</small></span></a></div></div></div></section>
'''
def faq_block():
    items = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in FAQ)
    return f'<section class="section" id="faq"><div class="container"><div class="section-head"><h2>Frequently asked questions</h2></div><div class="faq">{items}</div></div></section>\n'
def faq_ld(): return ldj({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":html.unescape(a.replace("&amp;","&"))}} for q,a in FAQ]})

def offer_card(c, o):
    meta = o["v"] + (f" · {o['w']} only" if o.get("w") else "")
    badge = '<span class="badge">Special daily offer</span>' if o.get("star") else ""
    return f'<li class="offer{" star" if o.get("star") else ""}">{badge}<div class="price"><small>KSh</small>{o["p"]}</div><div class="size">{e(o["s"])}</div><div class="meta">Valid {e(meta)}</div><div class="till-line">{ico("till")}<span>Pay to Till <b>{TILL}</b></span></div></li>'
def cat_block(c, tabs=False):
    cards = "".join(offer_card(c,o) for o in sorted(c["items"], key=lambda x: x["p"]))
    return f'<div class="cat" data-cat="{c["id"]}" id="{c["id"]}"><div class="cat-head"><h2>{c["name"]}</h2><p>{c["note"]}</p></div><ul class="offers" style="list-style:none;padding:0;margin:0">{cards}</ul></div>'
def offers_page(file, title, h1, lead, cats, desc, allpage=False):
    groups = {"data":"Data","tunukiwa":"Tunukiwa","minutes":"Minutes","sms":"SMS"}
    tabs = ""
    if allpage:
        tabs = '<div class="tabs" role="group" aria-label="Filter offers"><button class="tab" data-filter="all" aria-pressed="true">All offers</button>' + "".join(f'<button class="tab" data-filter="{c["id"]}" aria-pressed="false">{groups[c["id"]]}</button>' for c in cats) + "</div>"
    ld = ldj({"@context":"https://schema.org","@type":"OfferCatalog","name":title,"itemListElement":[{"@type":"Offer","name":f'{o["s"]} valid {o["v"]}',"price":str(o["p"]),"priceCurrency":"KES","seller":{"@id":SITE+"/#business"}} for c in cats for o in c["items"]]})
    body = head(title+" | "+NAME, desc, file, ld) + header("till-offers.html" if allpage else "index.html")
    body += f'''<main id="main"><section class="page-hero"><div class="container">{back_btn()}<div class="crumbs"><a href="index.html">Home</a> / {e(h1)}</div><h1>{h1}</h1><p class="lead">{lead}</p>{plate()}</div></section>
<section class="section" style="padding-bottom:1rem" id="offers"><div class="container">{tabs}{"".join(cat_block(c) for c in cats)}<p class="lead" style="font-size:.95rem">Pay the exact amount shown on your chosen offer to Till <b>{TILL}</b> under Buy Goods &amp; Services.</p></div></section>
{pay_block()}{contact()}<div class="container back-bottom">{back_btn()}</div></main>''' + footer()
    (ROOT / file).write_text(body, encoding="utf-8")

def frm(c): return min(o["p"] for o in c["items"])
cats = {c["id"]: c for c in D["categories"]}
data_cats = [cats["data"], cats["tunukiwa"]]
def lowest(cl): return min(o["p"] for c in cl for o in c["items"])

# ---- index
feat = [(c, o) for c in D["categories"] for o in c["items"] if o.get("f")]
feat.sort(key=lambda t: ("data" != t[0]["id"], t[1]["p"]))
board = "".join(f'<li><div class="row"><span class="pr">KSh {o["p"]}</span><span class="nm">{e(o["s"])}<small>{e(o["v"])}</small></span><span class="tag">{"Special" if o.get("star") else c["id"].replace("tunukiwa","data").capitalize() if c["id"]!="sms" else "SMS"}</span></div></li>' for c,o in feat)
svc = [("data","Mobile data",data_cats,"data-offers.html","Bundles for browsing, streaming, studying and working, from hourly to 30-day validity."),
       ("minutes","Talk time",[cats["minutes"]],"minutes-offers.html","Safaricom minutes for short calls today or a full month of talking."),
       ("sms","SMS bundles",[cats["sms"]],"sms-offers.html","Keep in touch with SMS bundles from 24 hours up to 30 days.")]
svc_html = "".join(f'<a class="card" href="{u}"><span class="card-ico">{ico(i)}</span><h3>{t}</h3><p>{d}</p><span class="from">From KSh {lowest(cl)}</span></a>' for i,t,cl,u,d in svc)
index = head(f"{NAME} | Safaricom data, minutes and SMS bundles", "Buy Safaricom data bundles, minutes and SMS from CHAINS KAZA DATA SOLUTIONS. Pay with M-PESA Till 5360256, shop online or use our mobile app.", "", ldj(BUSINESS)+ldj({"@context":"https://schema.org","@type":"WebSite","name":NAME,"url":SITE+"/"})+faq_ld()) + header("index.html")
index += f'''<main id="main"><section class="hero"><div class="container hero-grid"><div>
<h1>Safaricom data, minutes and SMS, paid with M-PESA.</h1>
<p class="lead">Choose a bundle, pay the exact amount to Till {TILL} and it is delivered instantly. Prefer to shop online or in an app? We have both.</p>
<div class="hero-actions"><a class="btn btn-primary" href="till-offers.html">Browse all offers</a><a class="btn btn-ghost" href="#how-to-pay">How to pay</a></div>
<ul class="proof"><li>{ico("check")} Instant delivery</li><li>{ico("check")} Automated purchases</li><li>{ico("check")} Registered Kenyan business</li></ul></div>
<div class="board" aria-label="Popular offers">{plate()}<ul>{board}</ul><p class="board-foot">Pay the exact price of your offer to the Till above. <a href="till-offers.html" style="color:#6FE59B">See every offer</a></p></div></div></section>
<section class="section" id="offers"><div class="container"><div class="section-head"><h2>What you can buy</h2><p>Three kinds of Safaricom bundle, each with clear prices and validity.</p></div><div class="grid grid-3">{svc_html}</div></div></section>
<section class="section" style="padding-top:0" id="ways"><div class="container"><div class="section-head"><h2>Three ways to buy</h2><p>Use whichever is easiest for you. The offers are the same.</p></div><div class="grid grid-3">
<div class="card"><div class="app-row"><img src="assets/till-icon.webp" width="64" height="64" loading="lazy" alt="M-PESA Till number icon"><div><h3>M-PESA Till</h3></div></div><p>Pay with Buy Goods &amp; Services to Till {TILL}. No sign-up needed.</p><a class="btn btn-primary" href="till-offers.html">See Till offers</a></div>
<div class="card"><div class="card-img"><img src="assets/online-shop.webp" width="640" height="313" loading="lazy" alt="MyBingwa online shop showing data, SMS and minutes bundles"></div><h3>Online shop</h3><p>Browse and buy through our online shop at MyBingwa.</p><a class="btn btn-primary" href="{D['shop']}" rel="noopener">Shop online</a></div>
<div class="card"><div class="app-row"><img src="assets/app-icon.webp" width="64" height="64" loading="lazy" alt="5four7 Chains Deals app icon"><div><h3>Mobile app</h3></div></div><p>Download the 5four7 Chains Deals app and shop from your phone.</p><a class="btn btn-primary" href="{D['app']}" target="_blank" rel="noopener noreferrer">Download the app</a></div></div></div></section>
{pay_block()}
<section class="section" style="padding-top:0"><div class="container"><div class="section-head"><h2>Why customers use us</h2></div><div class="grid grid-3">
<div class="card"><h3>Clear choices</h3><p>Every offer shows its price, bundle size and validity before you pay.</p></div>
<div class="card"><h3>Easy to buy</h3><p>Pay by M-PESA Till, in the online shop or in the mobile app.</p></div>
<div class="card"><h3>Real support</h3><p>Reach us by phone or email when you need a hand.</p></div></div></div></section>
{faq_block()}{contact()}</main>''' + footer()
(ROOT/"index.html").write_text(index, encoding="utf-8")

# ---- offer pages
offers_page("data-offers.html","Data offers","Data offers","Data bundles from KSh 19, from one hour to 30 days. Pick one, then pay the exact amount to our Till.",data_cats,"Safaricom data bundle offers from CHAINS KAZA DATA SOLUTIONS, with prices and validity. Pay by M-PESA Till 5360256.")
offers_page("minutes-offers.html","Minutes offers","Minutes offers","Safaricom talk time from KSh 22. Pick an offer, then pay the exact amount to our Till.",[cats["minutes"]],"Safaricom minutes offers from CHAINS KAZA DATA SOLUTIONS, with prices and validity. Pay by M-PESA Till 5360256.")
offers_page("sms-offers.html","SMS offers","SMS offers","SMS bundles from KSh 5. Pick an offer, then pay the exact amount to our Till.",[cats["sms"]],"Safaricom SMS bundle offers from CHAINS KAZA DATA SOLUTIONS, with prices and validity. Pay by M-PESA Till 5360256.")
offers_page("till-offers.html","Buy with Till","Buy with Till "+TILL,"Every data, minutes and SMS offer in one place. Filter by type, then pay the exact amount in M-PESA.",D["categories"],"All Safaricom data, minutes and SMS offers from CHAINS KAZA DATA SOLUTIONS and how to pay with M-PESA Till 5360256.",allpage=True)

# ---- about
about = head("About us | "+NAME, "CHAINS KAZA DATA SOLUTIONS is a registered Kenyan business selling Safaricom data, minutes and SMS, with M-PESA Till, online shop and app options.", "about.html", ldj(BUSINESS)) + header("about.html")
about += f'''<main id="main"><section class="page-hero"><div class="container">{back_btn()}<div class="crumbs"><a href="index.html">Home</a> / About us</div><h1>About {NAME}</h1><p class="lead">A registered Kenyan business helping customers pick data, talk time and SMS that fit their needs.</p></div></section>
<section class="section"><div class="container about-grid"><div class="prose"><h2 style="color:var(--ink);margin-bottom:1rem">Simple choices, easy ways to pay</h2><p>We help customers in Kenya choose Safaricom data bundles, minutes and SMS offers. You can compare prices and validity first, then buy in the way that suits you: M-PESA Till, our online shop or our mobile app.</p><p>When you need help with an offer, a payment or an order, you can reach us by phone or email.</p><div style="margin-top:1.5rem;display:flex;gap:.75rem;flex-wrap:wrap"><a class="btn btn-primary" href="till-offers.html">Browse offers</a><a class="btn btn-ghost" href="index.html#contact">Contact support</a></div></div>
<dl class="facts"><div><dt>Business</dt><dd>{NAME}</dd></div><div><dt>Till number</dt><dd>{TILL}</dd></div><div><dt>Customer care</dt><dd><a href="tel:{TEL}">{D['phone']}</a></dd></div><div><dt>Email</dt><dd><a href="mailto:{D['email']}">{D['email']}</a></dd></div></dl></div></section>
{pay_block()}{contact()}<div class="container back-bottom">{back_btn()}</div></main>''' + footer()
(ROOT/"about.html").write_text(about, encoding="utf-8")

# ---- 404, sitemap, robots, manifest
nf = head("Page not found | "+NAME,"This page could not be found.","404.html").replace('<meta name="robots" content="index, follow, max-image-preview:large">','<meta name="robots" content="noindex">') + header() + f'<main id="main"><section class="section"><div class="container">{back_btn()}<h1>Page not found</h1><p class="lead" style="margin:1rem 0 1.5rem">The page you opened does not exist or has moved.</p><a class="btn btn-primary" href="index.html">Go to the homepage</a></div></section></main>' + footer()
(ROOT/"404.html").write_text(nf, encoding="utf-8")
pages = ["", "till-offers.html", "data-offers.html", "minutes-offers.html", "sms-offers.html", "about.html"]
(ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}/{p}</loc><lastmod>{LASTMOD}</lastmod></url>\n" for p in pages) + "</urlset>\n")
(ROOT/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
(ROOT/"manifest.webmanifest").write_text(json.dumps({"name":NAME,"short_name":"Chains Kaza","start_url":"/","display":"standalone","background_color":"#0A2A1E","theme_color":"#0A2A1E","icons":[{"src":"assets/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"assets/chains-kaza-logo.png","sizes":"512x512","type":"image/png"}]}, indent=2))
shutil.copy(ROOT/"src/style.css", ROOT/"style.css"); shutil.copy(ROOT/"src/script.js", ROOT/"script.js")
print("Built", len(pages)+1, "pages")
