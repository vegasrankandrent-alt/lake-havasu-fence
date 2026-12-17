#!/usr/bin/env python3
"""Static site generator for Lake Havasu Fence & Wall.

  python3 build.py            -> staging build (noindex, robots blocked) into ./docs
  python3 build.py --prod     -> production build (indexable) into ./docs

Edit URLs below, and copy/services/cities in content.py.
"""
import json, os, shutil, sys, html
from datetime import date
from content import *

STAGING_URL = "https://lake-havasu-fence.pages.dev"   # Cloudflare Pages project URL
PROD_URL = "https://www.example.com"                  # PLACEHOLDER: the real domain, with www

PROD = "--prod" in sys.argv
STAGING = not PROD
SITE_URL = PROD_URL if PROD else STAGING_URL
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs")
TODAY = date.today().isoformat()
LEGAL_UPDATED = "December 17, 2026"

PAGES = []  # (path, priority) for sitemap


def esc(s):
    return html.escape(s, quote=True)


def fill(s):
    return s.replace("{PHONE}", PHONE)


for _s in SERVICES:
    _s["meta"] = fill(_s["meta"])


def tel_link(cls="", label=None):
    return f'<a class="{cls}" href="tel:{PHONE_TEL}">{label or "Call " + PHONE}</a>'


ROC_LINE = f" &middot; {esc(ROC_LICENSE)}" if ROC_LICENSE else ""


# ---------------------------------------------------------------- illustrations
# Simple flat SVG scenes (desert sky, mountains, ground) with a fence or wall in front.

def _iron(x0, x1, y_top, y_bot, step=16, color="#1d2430"):
    out = [f'<rect x="{x0}" y="{y_top+10}" width="{x1-x0}" height="5" fill="{color}"/>',
           f'<rect x="{x0}" y="{y_bot-22}" width="{x1-x0}" height="5" fill="{color}"/>']
    x = x0 + 6
    while x < x1:
        out.append(f'<rect x="{x}" y="{y_top}" width="4" height="{y_bot-y_top}" fill="{color}"/>'
                   f'<path d="M{x-3} {y_top} L{x+2} {y_top-9} L{x+7} {y_top} Z" fill="{color}"/>')
        x += step
    return "".join(out)


def _block(x0, x1, y_top, y_bot, color="#d9b98f", line="#c09d72", cap="#b88d5f"):
    out = [f'<rect x="{x0}" y="{y_top}" width="{x1-x0}" height="{y_bot-y_top}" fill="{color}"/>']
    row, y = 0, y_top + 14
    while y < y_bot:
        out.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{line}" stroke-width="2"/>')
        off = 0 if row % 2 else 30
        for x in range(x0 + off, x1, 60):
            out.append(f'<line x1="{x}" y1="{y-14}" x2="{x}" y2="{y}" stroke="{line}" stroke-width="2"/>')
        y += 14; row += 1
    out.append(f'<rect x="{x0-4}" y="{y_top-8}" width="{x1-x0+8}" height="10" rx="2" fill="{cap}"/>')
    return "".join(out)


def art_svg(kind):
    sky = '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6a65a"/><stop offset=".55" stop-color="#fbd7a3"/><stop offset="1" stop-color="#fdebd0"/></linearGradient></defs>'
    base = (f'{sky}<rect width="600" height="400" fill="url(#sky)"/>'
            '<circle cx="470" cy="110" r="42" fill="#fff3d6" opacity=".9"/>'
            '<path d="M0 250 L70 190 L130 225 L210 150 L300 220 L360 180 L440 230 L520 170 L600 215 L600 400 L0 400Z" fill="#b5674a" opacity=".55"/>'
            '<path d="M0 270 L90 230 L170 260 L260 215 L350 255 L450 225 L600 260 L600 400 L0 400Z" fill="#8e4f3b" opacity=".55"/>'
            '<rect y="300" width="600" height="100" fill="#e2c49b"/>')
    k = kind
    if k == "hero":
        fg = (_block(0, 600, 215, 320) + _iron(250, 350, 160, 320, step=14)
              + '<rect x="238" y="200" width="14" height="120" fill="#b88d5f"/><rect x="348" y="200" width="14" height="120" fill="#b88d5f"/>'
              + '<rect x="250" y="215" width="100" height="105" fill="url(#sky)"/>' + _iron(252, 348, 175, 320, step=14))
    elif k == "wall":
        fg = _block(40, 560, 190, 320) + '<rect x="36" y="175" width="40" height="145" fill="#c9a679"/><rect x="524" y="175" width="40" height="145" fill="#c9a679"/>'
    elif k == "iron":
        fg = _block(20, 580, 270, 320) + _iron(20, 580, 170, 272, step=18)
    elif k == "gate":
        fg = (_block(0, 180, 210, 320) + _block(420, 600, 210, 320)
              + '<rect x="168" y="190" width="22" height="130" fill="#b88d5f"/><rect x="410" y="190" width="22" height="130" fill="#b88d5f"/>'
              + _iron(192, 298, 200, 318, step=13) + _iron(302, 408, 200, 318, step=13)
              + '<path d="M192 225 Q245 190 298 225 M302 225 Q355 190 408 225" stroke="#1d2430" stroke-width="5" fill="none"/>')
    elif k == "pool":
        fg = ('<rect x="80" y="315" width="440" height="60" rx="8" fill="#3fa7d6"/><rect x="95" y="325" width="410" height="12" rx="6" fill="#7fd0ef"/>'
              + _iron(0, 600, 230, 318, step=14, color="#2a3240"))
    elif k == "vinyl":
        fg = "".join(f'<rect x="{x}" y="185" width="56" height="135" fill="#fbfbf7" stroke="#d8d6cc" stroke-width="2"/>' for x in range(10, 590, 58))
        fg += "".join(f'<rect x="{x-4}" y="175" width="10" height="145" fill="#f1f0ea"/><rect x="{x-6}" y="170" width="14" height="8" fill="#e6e4dc"/>' for x in range(10, 600, 116))
    elif k == "repair":
        boards = "".join(f'<rect x="{x}" y="190" width="26" height="130" fill="{"#b07a4a" if (x//28)%3 else "#c48b57"}"/>' for x in range(20, 330, 28))
        fg = (boards + '<g transform="rotate(14 450 320)">' + "".join(f'<rect x="{x}" y="200" width="26" height="125" fill="#a06d40"/>' for x in range(360, 560, 28)) + "</g>"
              + '<rect x="330" y="180" width="18" height="140" fill="#7a5230"/><rect x="300" y="300" width="80" height="20" fill="#9a9a96"/>')
    else:  # fence
        boards = "".join(f'<rect x="{x}" y="200" width="26" height="120" rx="2" fill="{"#c48b57" if (x//28)%2 else "#b9804e"}"/>' for x in range(0, 600, 28))
        fg = boards + '<rect y="225" width="600" height="8" fill="#8f5e34"/><rect y="285" width="600" height="8" fill="#8f5e34"/>'
    return f'<svg viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="xMidYMid slice">{base}{fg}</svg>'


def write_art():
    d = os.path.join(OUT, "assets", "img")
    os.makedirs(d, exist_ok=True)
    for k in ART:
        with open(os.path.join(d, f"{k}.svg"), "w") as f:
            f.write(art_svg(k))


def img(r, key, cls="", eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img class="{cls}" src="{r}assets/img/{key}.svg" width="600" height="400" alt="{esc(ART[key])}" {load}>'


# ---------------------------------------------------------------- layout

def nav(r):
    svc = "".join(f'<li><a href="{r}services/{s["slug"]}/">{s["name"]}</a></li>' for s in SERVICES)
    loc = "".join(f'<li><a href="{r}service-areas/{c["slug"]}/">{c["name"]}</a></li>' for c in CITIES)
    return f"""
<header class="site-header">
  <div class="wrap header-inner">
    <a class="logo" href="{r}" aria-label="{esc(BRAND)} home"><span class="logo-mark">{LOGO_MARK}</span><span class="logo-text">{LOGO_A} <b>{esc(LOGO_B)}</b></span></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="main-nav">Menu</button>
    <nav id="main-nav" class="main-nav" aria-label="Main">
      <ul>
        <li><a href="{r}">Home</a></li>
        <li class="has-sub"><a href="{r}services/">Services</a><ul class="sub">{svc}</ul></li>
        <li class="has-sub"><a href="{r}service-areas/">Areas We Serve</a><ul class="sub">{loc}</ul></li>
        <li><a href="{r}about/">About</a></li>
        <li><a href="{r}contact/">Contact</a></li>
      </ul>
    </nav>
    {tel_link("btn btn-call header-call", PHONE)}
  </div>
</header>"""


def footer(r):
    svc = "".join(f'<li><a href="{r}services/{s["slug"]}/">{s["name"]}</a></li>' for s in SERVICES)
    loc = "".join(f'<li><a href="{r}service-areas/{c["slug"]}/">Fencing in {c["name"]}</a></li>' for c in CITIES)
    return f"""
<section class="cta-band">
  <div class="wrap cta-inner">
    <div><h2>Planning a fence or wall? Get a free estimate.</h2><p>Fences, block walls and gates in {CITY}, {STATE} and nearby communities.</p></div>
    {tel_link("btn btn-call btn-lg")}
  </div>
</section>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <p class="footer-brand">{esc(BRAND)}</p>
      <p>Fence installation, block walls and gates serving {CITY}, {STATE} and {REGION}.</p>
      <p><strong>Phone:</strong> {tel_link("", PHONE)}<br><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a><br><strong>Hours:</strong> {HOURS}<br><strong>Service area:</strong> {CITY}, {STATE} {HOME_ZIPS}</p>
    </div>
    <div><p class="footer-h">Services</p><ul>{svc}</ul></div>
    <div><p class="footer-h">Areas We Serve</p><ul><li><a href="{r}">Fencing in {CITY}</a></li>{loc}</ul></div>
    <div><p class="footer-h">Company</p><ul><li><a href="{r}about/">About Us</a></li><li><a href="{r}contact/">Contact Us</a></li><li><a href="{r}services/">All Services</a></li><li><a href="{r}service-areas/">All Areas We Serve</a></li></ul></div>
  </div>
  <div class="wrap footer-bottom"><p>&copy; {date.today().year} {esc(BRAND)} &middot; Fence and block wall service in {CITY}, {STATE}{ROC_LINE}. All rights reserved.</p><p class="footer-legal"><a href="{r}privacy-policy/">Privacy Policy</a> &middot; <a href="{r}terms-and-conditions/">Terms &amp; Conditions</a> &middot; <a href="{r}cookie-policy/">Cookie Policy</a> &middot; <a href="{r}disclaimer/">Disclaimer</a></p></div>
</footer>
<a class="mobile-call" href="tel:{PHONE_TEL}" aria-label="Call {PHONE}">&#9742; Call Now: {PHONE}</a>
<script src="{r}assets/js/main.js" defer></script>"""


def business_schema():
    # Service-area business: no street address is published.
    s = {
        "@context": "https://schema.org",
        "@type": "HomeAndConstructionBusiness",
        "@id": f"{SITE_URL}/#business",
        "name": BRAND,
        "url": f"{SITE_URL}/",
        "telephone": PHONE,
        "image": f"{SITE_URL}/assets/img/hero.svg",
        "priceRange": "$$",
        "address": {"@type": "PostalAddress", "addressLocality": CITY, "addressRegion": STATE, "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]},
        "openingHours": HOURS_SCHEMA,
        "areaServed": [{"@type": "City", "name": f"{CITY}, {STATE}"}] + [{"@type": "City", "name": f'{c["name"]}, {STATE}'} for c in CITIES],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Fence and wall services",
                            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"]}} for s in SERVICES]},
    }
    return s


def breadcrumb_schema(crumbs):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": f"{SITE_URL}/{p}"} for i, (n, p) in enumerate(crumbs)]}


def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def breadcrumbs_html(r, crumbs):
    items = []
    for i, (n, p) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            items.append(f'<li aria-current="page">{esc(n)}</li>')
        else:
            items.append(f'<li><a href="{r}{p}">{esc(n)}</a></li>')
    return f'<nav class="breadcrumbs wrap" aria-label="Breadcrumb"><ol>{"".join(items)}</ol></nav>'


def faq_html(faqs, heading):
    items = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faqs)
    return f'<section class="section"><div class="wrap narrow"><h2>{heading}</h2><div class="faq">{items}</div></div></section>'


def page(path, title, meta, body, schemas, og_img="hero", priority="0.8"):
    """path: '' for home, 'services/' etc. Always ends with / or is ''."""
    depth = path.count("/")
    r = "../" * depth
    canonical = f"{SITE_URL}/{path}"
    robots = "noindex, nofollow" if (STAGING or path == "thank-you/") else "index, follow, max-image-preview:large"
    banner = '<div class="staging-bar">STAGING SITE: not indexed by search engines</div>' if STAGING else ""
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    doc = f"""<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(meta)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">
<meta name="geo.region" content="US-{STATE}">
<meta name="geo.placename" content="{CITY}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(BRAND)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(meta)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE_URL}/assets/img/{og_img}.svg">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2b1d16">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&family=Archivo+Narrow:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/css/style.css">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
{ld}
</head>
<body>
{banner}
<a class="skip" href="#main">Skip to content</a>
{nav(r)}
<main id="main">
{body(r)}
</main>
{footer(r)}
</body>
</html>"""
    d = os.path.join(OUT, path)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(doc)
    PAGES.append((path, priority))


def service_cards(r, exclude=None):
    out = []
    for s in SERVICES:
        if s["slug"] == exclude:
            continue
        out.append(f'<a class="card" href="{r}services/{s["slug"]}/"><h3>{s["name"]}</h3><p>{esc(s["short"])}</p><span class="more">Learn more &rarr;</span></a>')
    return f'<div class="cards">{"".join(out)}</div>'


def city_links(r, exclude=None, home=True):
    items = [f'<li><a href="{r}">{CITY}</a></li>'] if home else []
    items += [f'<li><a href="{r}service-areas/{c["slug"]}/">{c["name"]}</a></li>' for c in CITIES if c["slug"] != exclude]
    return f'<ul class="pill-list">{"".join(items)}</ul>'


def quote_form(r, service=None, city=None, compact=False, title="Get a Free Estimate"):
    def opts(items, sel, first):
        out = f"<option value=\"\">{first}</option>"
        for i in items:
            out += f'<option{" selected" if i == sel else ""}>{i}</option>'
        return out
    svc = opts([s["name"] for s in SERVICES] + ["Other / not sure"], service, "Choose a service")
    cty = opts([CITY] + [c["name"] for c in CITIES] + ["Other"], city, "Choose your city")
    msg = f'<label>Tell us about the project<textarea name="job_details" rows="{2 if compact else 3}" required placeholder="e.g. 120 ft block wall along the back of the lot, RV gate on the side"></textarea></label><label>Best time to reach you <span class="opt">(optional)</span><input name="best_time" placeholder="e.g. weekday mornings"></label>'
    return f"""<form class="quote-form{' compact' if compact else ''}" action="https://api.web3forms.com/submit" method="POST">
  <p class="form-title">{title}</p>
  <p class="form-sub">Fast response. No obligation.</p>
  <div class="row2"><label>Name<input name="name" autocomplete="name" required></label>
  <label>Phone<input name="phone" type="tel" autocomplete="tel" inputmode="tel" required></label></div>
  <div class="row2"><label>Service<select name="service" required>{svc}</select></label>
  <label>City<select name="city" required>{cty}</select></label></div>
  {msg}
  <input type="hidden" name="access_key" value="{FORM_KEY}">
  <input type="hidden" name="subject" value="New estimate request - {esc(BRAND)}">
  <input type="hidden" name="from_name" value="{esc(BRAND)} Website">
  <input type="hidden" name="redirect" value="{SITE_URL}/thank-you/">
  <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true" style="display:none">
  <button class="btn btn-call btn-lg btn-block" type="submit">Get My Free Estimate</button>
  <p class="form-note">Prefer to talk? Call <a href="tel:{PHONE_TEL}">{PHONE}</a></p>
</form>"""


TRUST = f"""<ul class="trust">
<li><b>Free estimates</b><span>Measured on site</span></li>
<li><b>Built for the desert</b><span>Heat, sun and monsoon wind</span></li>
<li><b>Written quotes</b><span>Approve before we start</span></li>
<li><b>{HOURS.split(' ')[0]}</b><span>{HOURS.split(' ', 1)[1]}</span></li>
</ul>"""

HOW = """<section class="section alt"><div class="wrap">
<h2 class="center">How it works</h2>
<ol class="steps">
<li><b>Call or request an estimate</b><span>Tell us what you have in mind: the type of fence or wall, roughly how long, and any gates you need.</span></li>
<li><b>We measure on site</b><span>We look at the lot, the slope, the property line and any HOA rules, and talk through material options.</span></li>
<li><b>Get a written estimate</b><span>You get a clear price and timeline before any work begins. No surprises.</span></li>
<li><b>We build it right</b><span>Posts and footings set properly, the job site cleaned up, and a walk-through when we're done.</span></li>
</ol></div></section>"""


def svc_link(r, slug, text):
    return f'<a href="{r}services/{slug}/">{text}</a>'


# ---------------------------------------------------------------- pages

def build_home():
    faqs = [
        ("What kinds of fences do you install?", f"Block walls, wrought iron and steel view fencing, vinyl, wood, pool fencing, and driveway, side and RV gates, plus repairs for all of them, anywhere in {CITY}, {STATE}."),
        ("What areas do you serve?", f"We serve {CITY} ({HOME_ZIPS}) plus " + ", ".join(c["name"] for c in CITIES[:-1]) + f" and {CITIES[-1]['name']}."),
        ("Are estimates free?", "Yes. We measure on site and give you a written estimate before any work starts."),
        ("Which is better here, a block wall or a fence?", "Block walls last the longest and block wind and dust, which is why they're so common in Arizona. Wrought iron keeps your view, and vinyl is a lower-cost, low-maintenance option. We'll price whichever options make sense for your yard."),
        ("Do you work on rentals and vacation homes?", "Yes. We work with owners and property managers on rentals and second homes, including pool fencing and gate repairs between guests."),
    ]

    def body(r):
        return f"""
<section class="hero">
  {img(r, "hero", "hero-img", eager=True)}
  <div class="hero-overlay"></div>
  <div class="wrap hero-content hero-grid">
    <div>
      <p class="eyebrow">Fences, block walls &amp; gates &bull; {CITY}, {STATE}</p>
      <h1>Fence Installation in {CITY}, {STATE}</h1>
      <p class="lead">Block walls, wrought iron, vinyl and pool fencing, plus RV and driveway gates. Built for Lake Havasu heat, sun and monsoon wind.</p>
      <div class="hero-ctas">{tel_link("btn btn-call btn-lg")}<a class="btn btn-ghost btn-lg" href="#quote">Get a Free Estimate</a></div>
    </div>
    <div id="quote" class="hero-form">{quote_form(r, compact=True, title="Get a Free Estimate")}</div>
  </div>
</section>
<div class="wrap">{TRUST}</div>

<section class="section"><div class="wrap split">
  <div>
    <h2>Fences and walls built for Lake Havasu</h2>
    <p>A fence in Lake Havasu City has to handle summers over 110°F, strong UV, monsoon wind and the occasional dust storm. Materials that last for decades elsewhere can fade, warp or crack here in a few years. We build fences and walls with that in mind, from the footing up.</p>
    <p>We handle {svc_link(r, "fence-installation", "new fence installation")}, {svc_link(r, "block-walls", "block walls")}, {svc_link(r, "wrought-iron-fencing", "wrought iron view fencing")}, {svc_link(r, "gates", "RV and driveway gates")}, {svc_link(r, "pool-fencing", "pool fencing")}, {svc_link(r, "vinyl-fencing", "vinyl fencing")} and {svc_link(r, "fence-repair", "fence and wall repair")}. Every project starts with a free on-site estimate.</p>
    <p>{tel_link("btn btn-call")}</p>
  </div>
  <div>{img(r, "wall", "rounded")}</div>
</div></section>

<section class="section alt"><div class="wrap">
  <h2 class="center">Fence and wall services in {CITY}</h2>
  <p class="center sub-lead">For homes, rentals, vacation properties and new builds.</p>
  {service_cards(r)}
  <p class="center"><a class="btn btn-outline" href="{r}services/">View all services</a></p>
</div></section>

<section class="section"><div class="wrap split reverse">
  <div>{img(r, "gate", "rounded")}</div>
  <div>
    <h2>Why {CITY} homeowners call {esc(BRAND)}</h2>
    <ul class="checks">
      <li><b>The right material for the desert.</b> Straight advice on what holds up to Lake Havasu sun and heat.</li>
      <li><b>Strong posts and footings.</b> The part you don't see is what keeps a fence standing in monsoon wind.</li>
      <li><b>Room for the boat and RV.</b> Wide gates sized to your trailer and your driveway.</li>
      <li><b>Written estimates.</b> You approve the price before work begins.</li>
      <li><b>Clean job sites.</b> Old fencing and debris hauled away when we're done.</li>
    </ul>
  </div>
</div></section>

{HOW}

<section class="section"><div class="wrap">
  <h2 class="center">Serving {CITY} and nearby communities</h2>
  <p class="center sub-lead">Based in {CITY} ({HOME_ZIPS}), we also build fences and walls in nearby towns.</p>
  {city_links(r, home=False)}
  <p class="center"><a class="btn btn-outline" href="{r}service-areas/">See all areas we serve</a></p>
</div></section>

{faq_html(faqs, "Fence and wall FAQs")}
"""
    page("", f"Fence Installation Lake Havasu City AZ | Block Walls & Gates",
         f"Fence installation, block walls, wrought iron and RV gates in Lake Havasu City, AZ. Free on-site estimates. Call {BRAND} at {PHONE}.",
         body, [business_schema(), faq_schema(faqs),
                {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": f"{SITE_URL}/"}], priority="1.0")


def build_services_hub():
    crumbs = [("Home", ""), ("Services", "services/")]

    def body(r):
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero"><div class="wrap">
  <h1>Fence &amp; Wall Services in {CITY}, {STATE}</h1>
  <p class="lead">New fences, block walls, iron, gates and repairs for homes, rentals and vacation properties in {CITY} and nearby communities.</p>
  {tel_link("btn btn-call btn-lg")}
</div></section>
<section class="section"><div class="wrap">{service_cards(r)}</div></section>
<section class="section alt"><div class="wrap narrow">
  <h2>Don't see your project listed?</h2>
  <p>We also handle chain link, wood privacy fences, trash can and equipment enclosures, courtyard walls and fence removal. Call {tel_link("", PHONE)} and describe what you need, and we'll tell you if it's a fit.</p>
</div></section>
{HOW}"""
    page("services/", f"Fence Services Lake Havasu City AZ | {BRAND}"[:65],
         f"Fence installation, block walls, wrought iron, gates, pool fencing, vinyl and fence repair in {CITY}, AZ. Call {PHONE}.",
         body, [business_schema(), breadcrumb_schema(crumbs)], priority="0.9")


def build_service(s):
    crumbs = [("Home", ""), ("Services", "services/"), (s["name"], f'services/{s["slug"]}/')]
    schema = {
        "@context": "https://schema.org", "@type": "Service",
        "name": f'{s["name"]} in {CITY}, {STATE}', "serviceType": s["name"],
        "provider": {"@id": f"{SITE_URL}/#business"},
        "areaServed": [{"@type": "City", "name": f"{CITY}, {STATE}"}] + [{"@type": "City", "name": f'{c["name"]}, {STATE}'} for c in CITIES],
        "description": s["meta"], "url": f'{SITE_URL}/services/{s["slug"]}/',
    }

    def body(r):
        intro = "".join(f"<p>{esc(p)}</p>" for p in s["intro"])
        signs = "".join(f"<li>{esc(x)}</li>" for x in s["signs"])
        inc = "".join(f"<li>{esc(x)}</li>" for x in s["includes"])
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero with-img"><div class="wrap split">
  <div>
    <p class="eyebrow">{CITY}, {STATE}</p>
    <h1>{s["name"]} in {CITY}, {STATE}</h1>
    <p class="lead">{esc(s["short"])}</p>
    <div class="hero-ctas">{tel_link("btn btn-call btn-lg")}<a class="btn btn-outline btn-lg" href="#quote">Request an Estimate</a></div>
  </div>
  <div>{img(r, s["art"], "rounded", eager=True)}</div>
</div></section>
<section class="section"><div class="wrap narrow">
  <h2>{s["kw"][0].upper() + s["kw"][1:]}</h2>
  {intro}
</div></section>
<section class="section alt"><div class="wrap two-col">
  <div class="box"><h2>When to call us</h2><ul class="checks">{signs}</ul></div>
  <div class="box"><h2>What's included</h2><ul class="checks">{inc}</ul></div>
</div></section>
<section class="section"><div class="wrap narrow">
  <h2>{s["name"]} near you</h2>
  <p>We provide {s["name"].lower()} throughout {CITY} ({HOME_ZIPS}) and these nearby communities:</p>
  {"<ul class='pill-list'>" + "".join(f'<li><a href="{r}service-areas/{c["slug"]}/">{s["name"]} in {c["name"]}</a></li>' for c in CITIES) + "</ul>"}
</div></section>
<section class="section alt" id="quote"><div class="wrap narrow-form">{quote_form(r, service=s["name"], title=f'Get a {s["name"]} Estimate')}</div></section>
{faq_html(s["faqs"], f'{s["name"]} FAQs')}
<section class="section alt"><div class="wrap">
  <h2 class="center">Other fence and wall services</h2>
  {service_cards(r, exclude=s["slug"])}
</div></section>"""
    page(f'services/{s["slug"]}/', s["title"], s["meta"], body,
         [schema, faq_schema(s["faqs"]), breadcrumb_schema(crumbs)], og_img=s["art"], priority="0.8")


def build_areas_hub():
    crumbs = [("Home", ""), ("Areas We Serve", "service-areas/")]

    def body(r):
        cards = f'<a class="card" href="{r}"><h3>{CITY}, {STATE}</h3><p>Our home base. ZIP codes {HOME_ZIPS}.</p><span class="more">View &rarr;</span></a>'
        cards += "".join(f'<a class="card" href="{r}service-areas/{c["slug"]}/"><h3>{c["name"]}, {STATE}</h3><p>{c["name"]} is {c["dir"]}. ZIP code {c["zips"]}.</p><span class="more">View &rarr;</span></a>' for c in CITIES)
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero"><div class="wrap">
  <h1>Areas We Serve Near {CITY}, {STATE}</h1>
  <p class="lead">From our base in {CITY} we build fences, walls and gates throughout {REGION}. If you're near one of these areas, call and ask; we can likely still help.</p>
  {tel_link("btn btn-call btn-lg")}
</div></section>
<section class="section"><div class="wrap"><div class="cards">{cards}</div></div></section>"""
    names = ", ".join(c["name"] for c in CITIES[:-1]) + f" and {CITIES[-1]['name']}"
    page("service-areas/", f"Areas We Serve | Fencing {CITY} & Nearby",
         f"{BRAND} builds fences, block walls and gates in {CITY}, {names}, AZ."[:160],
         body, [business_schema(), breadcrumb_schema(crumbs)], priority="0.9")


def build_city(c):
    n = c["name"]
    crumbs = [("Home", ""), ("Areas We Serve", "service-areas/"), (f"{n}, {STATE}", f'service-areas/{c["slug"]}/')]
    faqs = [
        (f"Do you really come to {n}?", f"Yes. {n} is {c['dir']}, and it's part of our regular service area. We serve ZIP code {c['zips']}."),
        (f"What fence and wall work do you do in {n}?", "New fence installation, block walls, wrought iron and view fencing, RV and driveway gates, pool fencing, vinyl fencing and repairs."),
        (f"Are estimates free in {n}?", "Yes. We come out, measure and give you a written estimate before any work begins."),
    ]
    schema = {
        "@context": "https://schema.org", "@type": "Service", "serviceType": "Fence installation",
        "name": f"Fence Installation in {n}, {STATE}", "provider": {"@id": f"{SITE_URL}/#business"},
        "areaServed": {"@type": "City", "name": f"{n}, {STATE}"}, "url": f'{SITE_URL}/service-areas/{c["slug"]}/',
    }

    def body(r):
        svc = "".join(f'<li><a href="{r}services/{s["slug"]}/"><b>{s["name"]}</b></a> &mdash; {esc(s["short"])}</li>' for s in SERVICES)
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero with-img"><div class="wrap split">
  <div>
    <p class="eyebrow">Serving {n}, {STATE} {c["zips"]}</p>
    <h1>Fence Installation in {n}, {STATE}</h1>
    <p class="lead">Fences, block walls, iron and gates for homes and riverfront properties in {n}, with a free written estimate.</p>
    <div class="hero-ctas">{tel_link("btn btn-call btn-lg")}<a class="btn btn-outline btn-lg" href="#quote">Request an Estimate</a></div>
  </div>
  <div>{img(r, c["art"], "rounded", eager=True)}</div>
</div></section>
<div class="wrap">{TRUST}</div>
<section class="section"><div class="wrap narrow">
  <h2>Fence and wall service in {n}</h2>
  <p>{esc(BRAND)} is based in {CITY}, and {n} ({c["dir"]}) is part of our regular service area. We reach homes throughout the area using {c["roads"]}, including {c["spots"]}.</p>
  <p>{esc(c["local"])}</p>
  <p>Every project starts with a free on-site estimate. We set posts and footings properly, keep the job site clean and walk you through the finished work.</p>
</div></section>
<section class="section alt"><div class="wrap narrow">
  <h2>Fence and wall services we offer in {n}</h2>
  <ul class="svc-list">{svc}</ul>
</div></section>
<section class="section" id="quote"><div class="wrap narrow-form">{quote_form(r, city=n, title=f"Get a Free Estimate in {n}")}</div></section>
{faq_html(faqs, f"{n} fence FAQs")}
<section class="section alt"><div class="wrap">
  <h2 class="center">Other nearby areas we serve</h2>
  {city_links(r, exclude=c["slug"])}
</div></section>"""
    page(f'service-areas/{c["slug"]}/', f"Fence Installation {n} AZ | Block Walls & Gates",
         f"Need a fence or block wall in {n}, AZ? Wrought iron, vinyl, pool fencing and RV gates. Serving {c['zips']}. Call {PHONE}.",
         body, [schema, faq_schema(faqs), breadcrumb_schema(crumbs)], og_img=c["art"], priority="0.8")


def build_about():
    crumbs = [("Home", ""), ("About Us", "about/")]

    def body(r):
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero"><div class="wrap">
  <h1>About {esc(BRAND)}</h1>
  <p class="lead">Fences, block walls and gates for homes, rentals and vacation properties in {CITY} and nearby communities.</p>
</div></section>
<section class="section"><div class="wrap split">
  <div>
    <h2>Built for the way Lake Havasu lives</h2>
    <p>Lake Havasu homes need fences and walls that stand up to intense sun, triple-digit heat and monsoon wind. Many also need room for a boat or RV, a safe barrier around the pool, and a way to keep the view. That's the work we focus on.</p>
    <p>We keep things simple. We come out, measure, explain your options in plain English and give you a written estimate. Then we do the work right, from the footings up, and clean up when we're done.</p>
  </div>
  <div>{img(r, "iron", "rounded")}</div>
</div></section>
<section class="section alt"><div class="wrap">
  <h2 class="center">What you can expect</h2>
  <div class="cards three">
    <div class="card static"><h3>Straight answers</h3><p>We'll tell you which material fits your yard and budget, and when a repair makes more sense than a replacement.</p></div>
    <div class="card static"><h3>Desert-ready materials</h3><p>Block, iron and UV-rated vinyl chosen to hold up in Lake Havasu's climate, with options at different price points.</p></div>
    <div class="card static"><h3>Respect for your property</h3><p>Careful work around landscaping, pools and irrigation, and all debris hauled away.</p></div>
  </div>
</div></section>
<section class="section"><div class="wrap narrow">
  <h2>Proudly serving {CITY} and neighbors</h2>
  <p>{CITY} is home base, and we also serve nearby communities:</p>
  {city_links(r, home=False)}
  <p>See our full list of <a href="{r}services/">fence and wall services</a> or <a href="{r}contact/">get in touch</a> for a free estimate.</p>
</div></section>"""
    page("about/", f"About Us | {BRAND} | {CITY}, {STATE}"[:65],
         f"Learn about {BRAND}, building fences, block walls and gates for homes in {CITY}, AZ and nearby areas. Call {PHONE}.",
         body, [business_schema(), breadcrumb_schema(crumbs)], og_img="iron", priority="0.6")


def build_contact():
    crumbs = [("Home", ""), ("Contact Us", "contact/")]

    def body(r):
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero"><div class="wrap">
  <h1>Contact {esc(BRAND)}</h1>
  <p class="lead">The fastest way to reach us is by phone. You can also send a request below and we'll get back to you to set up a free estimate.</p>
</div></section>
<section class="section"><div class="wrap two-col">
  <div class="box">
    <h2>Call or text</h2>
    <p class="big-phone">{tel_link("", PHONE)}</p>
    <p><strong>Hours:</strong> {HOURS}</p>
    <p><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <p><strong>Service area:</strong> {CITY}, {STATE} {HOME_ZIPS} and nearby communities, including {", ".join(c["name"] for c in CITIES)}.</p>
    <p>A rough length, the type of fence or wall you want, and a photo of the area help us give you a faster estimate.</p>
    {img(r, "fence", "rounded")}
  </div>
  <div class="box">
    {quote_form(r, title="Request an Estimate")}
  </div>
</div></section>"""
    page("contact/", f"Contact Us | Fence Company {CITY} AZ",
         f"Contact {BRAND} for a free estimate on fences, block walls and gates in {CITY}, AZ. Call {PHONE} or send a request online.",
         body, [business_schema(), breadcrumb_schema(crumbs)], og_img="fence", priority="0.7")


def legal_page(slug, name, title, meta, sections):
    crumbs = [("Home", ""), (name, f"{slug}/")]

    def body(r):
        toc = "".join(f'<li><a href="#{sid}">{h}</a></li>' for sid, h, _ in sections)
        content = "".join(f'<h2 id="{sid}">{h}</h2>\n{h_}\n' for sid, h, h_ in sections)
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero"><div class="wrap">
  <h1>{esc(name)}</h1>
  <p class="lead">{esc(BRAND)} &middot; {CITY}, {STATE} &middot; Last updated: {LEGAL_UPDATED}</p>
</div></section>
<section class="section"><div class="wrap narrow legal">
  <nav class="legal-toc" aria-label="On this page"><p><strong>On this page</strong></p><ol>{toc}</ol></nav>
  {content}
  <p class="legal-related">Related: <a href="{r}privacy-policy/">Privacy Policy</a> &middot; <a href="{r}terms-and-conditions/">Terms &amp; Conditions</a> &middot; <a href="{r}cookie-policy/">Cookie Policy</a> &middot; <a href="{r}disclaimer/">Disclaimer</a></p>
</div></section>"""

    schema = {"@context": "https://schema.org", "@type": "WebPage", "name": name, "url": f"{SITE_URL}/{slug}/",
              "dateModified": "2026-12-17", "publisher": {"@id": f"{SITE_URL}/#business"}}
    page(f"{slug}/", title, meta, body, [business_schema(), breadcrumb_schema(crumbs), schema], priority="0.3")


def contact_block():
    return f"""<p>{esc(BRAND)}<br>{CITY}, {STATE}<br>Phone: {tel_link("", PHONE)}<br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>"""


def build_privacy():
    host = SITE_URL.replace('https://', '')
    s = [
        ("overview", "Overview", f"<p>This Privacy Policy explains how {esc(BRAND)} (\"we,\" \"us\" or \"our\") collects, uses and protects information when you visit {host} (the \"Site\"), call us, or request an estimate for fence or wall work in {CITY}, {STATE} and nearby areas. By using the Site, you agree to this policy.</p>"),
        ("information-we-collect", "Information We Collect", """<p><strong>Information you give us.</strong> When you request an estimate or contact us, we may collect your name, phone number, the service you need, your city, the best time to reach you, a description of the project, and the project location.</p>
<p><strong>Calls.</strong> Calls to the phone number on this Site may be routed through a call-tracking service and may be recorded for quality and training purposes.</p>
<p><strong>Information collected automatically.</strong> Our hosting and security providers may log basic technical data such as your IP address, browser type, device type, pages visited and the date and time of your visit. We do not use advertising trackers or analytics cookies on this Site.</p>"""),
        ("how-we-use", "How We Use Your Information", """<ul>
<li>To respond to your request, call you back and schedule an estimate</li>
<li>To share your request with the licensed contractor who will provide your estimate and perform the work</li>
<li>To send you estimates, invoices and project updates</li>
<li>To keep the Site secure and prevent spam or abuse</li>
<li>To comply with legal obligations</li>
</ul>
<p>We do not sell your personal information.</p>"""),
        ("sharing", "How We Share Information", """<p>We only share information as needed to handle your request:</p>
<ul>
<li>With the <strong>independent licensed contractor</strong> who provides your estimate and performs the work.</li>
<li><strong>Web3Forms</strong> processes and delivers the estimate forms on this Site.</li>
<li><strong>Cloudflare</strong> and <strong>GitHub</strong> host and secure the Site.</li>
<li><strong>Google</strong> provides the fonts used on the Site.</li>
<li>A call-tracking or phone service provider, if your call is routed through one.</li>
</ul>
<p>We may also disclose information if required by law, to protect our rights, or in connection with a sale or transfer of the business.</p>"""),
        ("retention", "How Long We Keep Information", "<p>We keep estimate requests and project records for as long as needed to serve you, honor any warranty on the work, and meet tax and legal requirements. We then delete or anonymize them.</p>"),
        ("security", "How We Protect Information", "<p>The Site is served over a secure HTTPS connection, and we limit access to your information to people who need it to serve you. No method of transmission or storage is 100% secure, so we cannot guarantee absolute security.</p>"),
        ("choices", "Your Choices", f"<p>You can ask us what information we have about you, ask us to correct it, or ask us to delete it, subject to legal requirements. Call {tel_link('', PHONE)} or email <a href=\"mailto:{EMAIL}\">{EMAIL}</a>.</p>"),
        ("children", "Children's Privacy", "<p>The Site and our services are intended for adults. We do not knowingly collect personal information from children under 16. If you believe a child has sent us information, contact us and we will delete it.</p>"),
        ("changes", "Changes to This Policy", "<p>We may update this Privacy Policy from time to time. The \"Last updated\" date at the top shows when it last changed.</p>"),
        ("contact", "Contact Us", f"<p>Questions about this policy or your information? Contact us:</p>{contact_block()}"),
    ]
    legal_page("privacy-policy", "Privacy Policy", f"Privacy Policy | {BRAND}",
               f"How {BRAND} collects, uses and protects your information when you request fence or wall work in {CITY}, {STATE}.", s)


def build_terms():
    host = SITE_URL.replace('https://', '')
    s = [
        ("agreement", "Agreement to These Terms", f"<p>These Terms &amp; Conditions apply to your use of {host} (the \"Site\") and to estimate requests made through it. By using the Site, you agree to these terms.</p>"),
        ("services", "Our Services", f"<p>Fence, wall and gate work offered through this Site is performed by independent contractors licensed by the Arizona Registrar of Contractors. The contractor performing your work will provide a written estimate or contract, and that document governs the work, price, schedule and warranty.</p>"),
        ("quotes", "Estimates", "<p>Prices discussed by phone, text or through the Site are estimates based on the information you provide. The final price is set in the written estimate or contract after an on-site visit.</p>"),
        ("customer", "Your Responsibilities", """<ul>
<li>Give accurate information about the project and your property</li>
<li>Make sure you own the property or are authorized to approve the work</li>
<li>Know where your property lines are, or let us know if they are uncertain</li>
<li>Get any HOA approvals your community requires</li>
</ul>"""),
        ("liability", "Limitation of Liability", f"<p>To the fullest extent allowed by law, {esc(BRAND)} is not liable for indirect, incidental or consequential damages arising from use of the Site. Nothing in these terms limits rights you have under Arizona law that cannot be waived.</p>"),
        ("site-use", "Use of the Site", "<p>Information on the Site is provided for general purposes and may change without notice. You agree not to misuse the Site, submit false information, or try to disrupt its operation. Site content, logos and text belong to us and may not be copied without permission.</p>"),
        ("law", "Governing Law", f"<p>These terms are governed by the laws of the State of Arizona. Any dispute will be handled in the courts of {COUNTY}, Arizona.</p>"),
        ("changes", "Changes to These Terms", "<p>We may update these terms from time to time. The \"Last updated\" date at the top shows when they last changed.</p>"),
        ("contact", "Contact Us", f"<p>Questions about these terms? Contact us:</p>{contact_block()}"),
    ]
    legal_page("terms-and-conditions", "Terms & Conditions", f"Terms & Conditions | {BRAND}",
               f"Terms and conditions for using the {BRAND} website and requesting fence or wall work in {CITY}, {STATE}.", s)


def build_cookies():
    s = [
        ("what", "What Are Cookies?", "<p>Cookies are small text files that websites store on your device. They help sites work properly, remember preferences, and sometimes track visitors.</p>"),
        ("our-cookies", "Cookies We Use", f"<p>{esc(BRAND)} does <strong>not</strong> set its own advertising, analytics or tracking cookies. We do not sell or share cookie data.</p>"),
        ("third-party", "Third-Party Services", """<p>Some features on the Site are provided by other companies, which may set their own cookies or collect technical data when they load:</p>
<ul>
<li><strong>Google Fonts</strong> &ndash; delivers the fonts used on the Site and may log your IP address.</li>
<li><strong>Cloudflare</strong> &ndash; our hosting and security provider may set strictly necessary cookies to protect the Site from bots and attacks.</li>
<li><strong>Web3Forms</strong> &ndash; processes estimate requests when you submit a form.</li>
</ul>
<p>These companies control their own cookies. Please see their privacy policies for details.</p>"""),
        ("manage", "How to Manage Cookies", "<p>You can block or delete cookies in your browser settings. Blocking cookies should not stop you from calling us or submitting an estimate request.</p>"),
        ("changes", "Changes to This Policy", "<p>We may update this Cookie Policy if the tools we use change. The \"Last updated\" date at the top shows when it last changed.</p>"),
        ("contact", "Contact Us", f"<p>Questions about cookies? Contact us:</p>{contact_block()}"),
    ]
    legal_page("cookie-policy", "Cookie Policy", f"Cookie Policy | {BRAND}",
               f"Learn how cookies are used on the {BRAND} website and how to manage them in your browser.", s)


def build_disclaimer():
    s = [
        ("general", "General Information", "<p>The information on this Site, including descriptions of materials, permits and costs, is for general informational purposes only. Every property is different, and only an on-site visit can confirm what your project needs.</p>"),
        ("contractors", "Independent Contractors", "<p>Work requested through this Site is performed by independent contractors licensed by the Arizona Registrar of Contractors. You can look up any Arizona contractor's license at roc.az.gov.</p>"),
        ("permits", "Permits and Codes", "<p>Permit, HOA and pool barrier requirements change and vary by property. References to them on this Site are general. The contractor performing your work will confirm what applies to your project.</p>"),
        ("pricing", "Prices and Availability", "<p>Any prices, time estimates or service areas mentioned on the Site are approximate and may change. Your price is confirmed only in a written estimate or contract.</p>"),
        ("images", "Images", "<p>Images on this Site are illustrations and do not show specific completed projects.</p>"),
        ("contact", "Contact Us", f"<p>Questions? Contact us:</p>{contact_block()}"),
    ]
    legal_page("disclaimer", "Disclaimer", f"Disclaimer | {BRAND}",
               f"Website disclaimer for {BRAND}, fence and block wall service in {CITY}, {STATE}.", s)


def build_thanks():
    def body(r):
        return f"""
<section class="section"><div class="wrap narrow center">
  <h1>Thanks! We got your request.</h1>
  <p class="lead">We'll call you back shortly to set up your free estimate. Need to talk now? Give us a call.</p>
  <p>{tel_link("btn btn-call btn-lg")}</p>
  <p><a href="{r}">Back to the homepage</a></p>
</div></section>"""
    page("thank-you/", f"Thank You | {BRAND}", "Thanks for your estimate request.", body, [], priority="0.1")
    PAGES.pop()  # keep out of sitemap


def build_404():
    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page Not Found | {esc(BRAND)}</title><meta name="robots" content="noindex"><link rel="stylesheet" href="{SITE_URL}/assets/css/style.css"></head>
<body><main class="section"><div class="wrap narrow center"><h1>Page not found</h1><p>Sorry, that page doesn't exist. Need a fence or wall in {CITY}?</p>
<p><a class="btn btn-call btn-lg" href="tel:{PHONE_TEL}">Call {PHONE}</a></p><p><a href="{SITE_URL}/">Go to the homepage</a> &middot; <a href="{SITE_URL}/services/">Services</a> &middot; <a href="{SITE_URL}/contact/">Contact</a></p></div></main></body></html>"""
    with open(os.path.join(OUT, "404.html"), "w") as f:
        f.write(doc)


def build_meta_files():
    urls = "".join(f"<url><loc>{SITE_URL}/{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n" for p, pr in PAGES)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        if STAGING:
            f.write("# STAGING - block all crawlers\nUser-agent: *\nDisallow: /\n")
        else:
            f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    open(os.path.join(OUT, ".nojekyll"), "w").close()


def check_placeholders():
    left = [n for n, v in [("PHONE", "555-01" in PHONE), ("EMAIL", "example.com" in EMAIL),
                           ("FORM_KEY", FORM_KEY.startswith("YOUR-")), ("PROD_URL", "example.com" in PROD_URL),
                           ("ROC_LICENSE", not ROC_LICENSE)] if v]
    if left:
        print("WARNING: placeholders still set: " + ", ".join(left))
        if PROD and set(left) - {"ROC_LICENSE"}:
            sys.exit("Refusing to build --prod with placeholder phone/email/form key/domain. Update content.py and build.py.")


def main():
    check_placeholders()
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets"), os.path.join(OUT, "assets"))
    write_art()
    build_home()
    build_services_hub()
    for s in SERVICES:
        build_service(s)
    build_areas_hub()
    for c in CITIES:
        build_city(c)
    build_about()
    build_contact()
    build_privacy()
    build_terms()
    build_cookies()
    build_disclaimer()
    build_thanks()
    build_404()
    build_meta_files()
    print(f"Built {len(PAGES)} pages -> {OUT} ({'STAGING' if STAGING else 'PRODUCTION'}, {SITE_URL})")


if __name__ == "__main__":
    main()
