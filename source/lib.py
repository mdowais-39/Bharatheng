"""Shared config, components and renderers for the Bharath Engineering site.
Every page body is written once and rendered two ways:
  mode="static" -> production HTML (real URLs, SEO head, vanilla JS)
  mode="dc"     -> Design-canvas artboard (.dc.html, DCLogic handlers)
"""
import json, re
from urllib.parse import quote

# ---- business config (edit here) -------------------------------------------
SITE_URL = "https://www.example.com"   # TODO: replace with the final domain before launch
NAME = "Bharath Engineering"
NAME_UP = "BHARATH ENGINEERING"
PHONE_E164 = "+918722377377"
PHONE_DISPLAY = "+91 87223 77377"
WA_NUM = "918722377377"
EMAIL = "bharathengdbp@gmail.com"
STREET = "#37A, Near D-Mart Main Road"
CITY = "Doddaballapur"
REGION = "Karnataka"
ADDRESS_LINE = f"{STREET}, {CITY}, {REGION}, India"
HOURS = "7:00 AM – 9:00 PM"
MAPS_Q = quote(f"{NAME}, {STREET}, {CITY}, {REGION}")
MAPS_LINK = f"https://www.google.com/maps/search/?api=1&query={MAPS_Q}"
MAPS_EMBED = f"https://www.google.com/maps?q={MAPS_Q}&output=embed"

CAPS = ["5", "7.5", "10", "15", "20", "25", "30", "40", "50", "63", "82", "82.5", "100", "125"]
BRANDS = ["Kirloskar", "Cummins", "Mahindra", "Ashok Leyland", "Caterpillar", "Asher", "Perkins"]

def band(c):
    v = float(c)
    if v <= 15: return "small"
    if v <= 50: return "mid"
    if v <= 82.5: return "upper"
    return "high"
BAND_LABEL = {"small": "5 – 15 kVA", "mid": "20 – 50 kVA", "upper": "63 – 82.5 kVA", "high": "100 – 125 kVA"}
BAND_USE = {
    "small": "Shops, offices, homes, small workshops and light site loads",
    "mid": "Commercial buildings, small factories, construction sites, events",
    "upper": "Factories, hotels, hospitals, larger sites and venues",
    "high": "Industrial units, large commercial and infrastructure loads",
}

# ---- pages ------------------------------------------------------------------
# key: (static url, dc file, nav label, <title>, meta description, crumb label, parent key)
PAGES = {
 "home": ("/", "Main.dc.html", "Home",
   "Bharath Engineering | DG Set Rentals, Sales & AMC in Karnataka",
   "DG set rentals, generator sales and AMC from Bharath Engineering, Doddaballapur. 5–125 kVA open and silent diesel generators for projects across Karnataka.",
   "Home", None),
 "dgsets": ("/dg-sets/", "DG-Sets.dc.html", "DG Sets",
   "Diesel Generators 5–125 kVA | Open & Silent DG Sets | Bharath Engineering",
   "Browse 14 DG set capacities from 5 to 125 kVA – open, silent, welding and power generators for rent, purchase and service across Karnataka.",
   "DG Sets", "home"),
 "open": ("/dg-sets/open-type/", "Open-DG-Sets.dc.html", None,
   "Open Type DG Sets for Rent & Sale | Bharath Engineering",
   "Open-type diesel generators and welding generators from 5 to 125 kVA. Learn where open DG sets suit, what the site needs and how to enquire.",
   "Open DG Sets", "dgsets"),
 "silent": ("/dg-sets/silent-generators/", "Silent-DG-Sets.dc.html", None,
   "Silent Generators & Enclosed DG Sets | Bharath Engineering",
   "Silent (acoustic-enclosure) DG sets from 5 to 125 kVA for hospitals, hotels, offices and events. Model-specific specifications shared with every quotation.",
   "Silent DG Sets", "dgsets"),
 "rental": ("/dg-set-rental/", "DG-Set-Rental.dc.html", "Rentals",
   "DG Set Rental in Karnataka | Short & Long-Term Generator Hire | Bharath Engineering",
   "Short-term generator hire with diesel and operator, or long-term DG set rental on agreed terms. 5–125 kVA, open or silent, delivered across Karnataka.",
   "Generator Rentals", "home"),
 "sales": ("/dg-set-sales/", "DG-Set-Sales.dc.html", "Sales",
   "Diesel Generator Sales in Karnataka | New & Used DG Sets | Bharath Engineering",
   "Enquire about new and used DG sets from 5 to 125 kVA across leading brands, in open or silent configuration, with delivery and installation support.",
   "Generator Sales", "home"),
 "amc": ("/dg-set-amc/", "AMC-Services.dc.html", "AMC & Services",
   "DG Set AMC, Generator Maintenance & Repair | Bharath Engineering",
   "Annual and customised DG set maintenance contracts, scheduled servicing, repairs, breakdown support and spare parts for multi-brand generators in Karnataka.",
   "AMC & Services", "home"),
 "industries": ("/industries/", "Industries.dc.html", "Industries",
   "Generator Solutions by Industry | Bharath Engineering",
   "Power backup and temporary power for manufacturing, construction, healthcare, IT, hospitality, events, infrastructure, education and agriculture.",
   "Industries", "home"),
 "projects": ("/projects/", "Projects.dc.html", "Projects",
   "Generator Installation & Service Projects | Bharath Engineering",
   "Generator deployments, installations and maintenance work by Bharath Engineering across Karnataka.",
   "Projects", "home"),
 "about": ("/about/", "About.dc.html", "About Us",
   "About Bharath Engineering | 20 Years of Generator Solutions",
   "Bharath Engineering is a Doddaballapur-based generator rental, sales and service business with 20 years of experience and 1,000+ customers and projects.",
   "About Us", "home"),
 "contact": ("/contact/", "Contact.dc.html", "Contact",
   "Contact Bharath Engineering | Doddaballapur, Karnataka",
   "Call or WhatsApp +91 87223 77377, email bharathengdbp@gmail.com, or visit #37A, Near D-Mart Main Road, Doddaballapur. Request a generator quotation.",
   "Contact", "home"),
}
NAV = ["home", "dgsets", "rental", "sales", "amc", "industries", "projects", "about", "contact"]

# ---- helpers ----------------------------------------------------------------
def wa(text):
    return f"https://wa.me/{WA_NUM}?text={quote(text)}"

def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))

def resolve_links(html, mode, cur):
    def rep(m):
        key, anchor = m.group(1), (m.group(2) or "")
        if key == cur and anchor:
            return anchor
        if mode == "static":
            return PAGES[key][0] + anchor
        return PAGES[key][1]
    return re.sub(r"@@L:([a-z]+)(#[a-z0-9-]+)?@@", rep, html)

def L(key, anchor=""):
    return f"@@L:{key}{('#' + anchor) if anchor else ''}@@"

# ---- icons (inline stroke SVG) -------------------------------------------
def icon(name):
    paths = {
     "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
     "wa": '<path d="M3 21l1.7-4.6A8.5 8.5 0 1 1 8 19.6z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.6-2-1-1 .8a4 4 0 0 1-1.7-1.7l.8-1-1-2z"/>',
     "mail": '<rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="m3.5 6 8.5 7 8.5-7"/>',
     "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
     "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
     "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
     "quote": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
     "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/>',
     "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    }
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths[name]}</svg>'

LOGO_SVG = ('<svg viewBox="0 0 48 48" aria-hidden="true"><rect width="48" height="48" rx="4" fill="#0F2438"/>'
            '<path d="M8 25h7l3-8 5 16 5-13 3 5h9" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
            '<rect x="8" y="37" width="32" height="4" fill="#F26B1D"/></svg>')

SILENT_SVG = ('<svg viewBox="0 0 480 300" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true">'
  '<path d="M120 70v-12h18v12M342 70v-12h18v12"/><path d="M392 70V34h26v36" /><path d="M392 44h26"/>'
  '<rect x="40" y="70" width="400" height="170" rx="6"/><path d="M40 100h400"/>'
  '<rect x="68" y="124" width="112" height="86" rx="2"/>'
  + "".join(f'<path d="M80 {136+i*12}h88"/>' for i in range(6)) +
  '<rect x="300" y="124" width="112" height="86" rx="2"/>'
  + "".join(f'<path d="M312 {136+i*12}h88"/>' for i in range(6)) +
  '<rect x="204" y="124" width="72" height="44" rx="3"/><path d="M214 136h30M214 146h52M214 156h40"/>'
  '<circle cx="224" cy="190" r="7"/><circle cx="256" cy="190" r="7"/>'
  '<rect x="28" y="240" width="424" height="16" rx="2"/><path d="M10 272h460" stroke-dasharray="4 7"/></svg>')

OPEN_SVG = ('<svg viewBox="0 0 480 300" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true">'
  '<rect x="28" y="228" width="424" height="28" rx="2"/><path d="M28 242h424" stroke-dasharray="2 6"/>'
  '<rect x="48" y="104" width="62" height="124" rx="2"/>'
  + "".join(f'<path d="M56 {116+i*12}h46"/>' for i in range(9)) +
  '<rect x="110" y="140" width="152" height="88" rx="4"/><rect x="126" y="108" width="120" height="32" rx="3"/>'
  '<path d="M140 108v32M162 108v32M184 108v32M206 108v32M228 108v32"/>'
  '<path d="M232 108V62h34V36"/><path d="M258 36h16"/>'
  '<rect x="262" y="150" width="122" height="78" rx="34"/><path d="M296 152v74M324 150v78M352 152v74"/>'
  '<rect x="300" y="122" width="46" height="28" rx="2"/>'
  '<rect x="396" y="112" width="46" height="70" rx="3"/><circle cx="419" cy="134" r="9"/><path d="M406 158h26M406 168h18M419 182v46"/>'
  '<path d="M10 272h460" stroke-dasharray="4 7"/></svg>')

def ph(caption, art="photo", light=False, extra=""):
    """Clearly marked photo placeholder."""
    inner = SILENT_SVG if art == "silent" else OPEN_SVG if art == "open" else ""
    cls = "ph" + (" light" if light else "") + (" " + extra if extra else "")
    return f'<figure class="{cls}">{inner}<figcaption><b>Photo placeholder</b> · {caption}</figcaption></figure>'


# ---- images (licensed by Bharath Engineering; files in src/img, copied to /assets/img) ----
import os as _os
MODE = {"m": "static"}
_IMGDIR = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "img")
_DIMS = json.load(open(_os.path.join(_IMGDIR, "dims.json")))
_BLOBS = json.load(open(_os.path.join(_IMGDIR, "blobs.json")))
# key: (file stem, alt text, kind)  kind = "photo" (fills frame) | "product" (cut-out, shown whole)
IMAGES = {
 "hero-site": ("be-home-hero-125kva", "125 kVA silent DG set outside the Bharath Engineering workshop", "brand"),
 "rental-site": ("be-construction-rental", "Rental silent DG set supplying power on a building site", "brand"),
 "event": ("be-event-silent-dg", "Silent DG set on rental at an evening wedding venue", "brand"),
 "fleet": ("be-generator-fleet", "Row of silent DG sets in the yard", "brand"),
 "tech-panel": ("be-dg-servicing", "Technician servicing the engine of a silent DG set", "brand"),
 "tech-service": ("be-breakdown-diagnostics", "Technicians diagnosing a 125 kVA DG set with a laptop", "brand"),
 "commissioning": ("be-electrical-commissioning", "Technicians connecting a 125 kVA silent DG set to a distribution panel", "brand"),
 "crane": ("be-transport-crane", "Silent DG set being lifted onto a truck by crane", "brand"),
 "truck-crane": ("be-workshop-spares", "Service workshop with DG sets, tools and spare parts", "brand"),
 "open-fpt": ("be-open-dg-set", "Open-type DG set with engine, alternator and radiator on a base frame", "brand"),
 "open-50": ("open-dg-set-50-kva", "50 kVA open-type diesel generator set", "product"),
 "welding": ("be-welding-generator", "Trailer-mounted 400 A diesel welding generator", "brand"),
 "kva-5": ("silent-dg-set-5-kva", "5 kVA silent diesel generator", "product"),
 "kva-small": ("silent-dg-set-small", "Small silent diesel generator set", "product"),
 "kva-mid": ("silent-dg-set-mid", "Mid-range silent diesel generator set", "product"),
 "kva-82-5": ("silent-dg-set-82-5-kva", "82.5 kVA silent diesel generator set", "product"),
 "kva-125": ("silent-dg-set-125-kva", "125 kVA silent diesel generator set", "product"),
 "kva-25": ("silent-dg-set-25-kva", "25 kVA silent diesel generator set", "product"),
 "kva-82": ("silent-dg-set-82-kva", "82 kVA silent diesel generator set", "product"),
 "kva-100": ("silent-dg-set-100-kva", "100 kVA silent diesel generator set", "product"),
 "silent-koel": ("be-silent-dg-koel", "62.5 kVA silent DG set outside the workshop", "brand"),
 "panel-brand": ("be-control-panel", "Genset controller and emergency stop on a silent DG set", "brand"),
 "industrial": ("be-industrial-installation", "Silent DG set installed beside an industrial plant", "brand"),
 "factory": ("be-factory-installation", "Silent DG set installed on a plinth at a factory", "brand"),
 "office": ("be-office-exterior", "Bharath Engineering office and workshop, #37A Main Road, Doddaballapur", "brand"),
 "workshop": ("be-workshop-spares", "Service workshop with DG sets, tools and spare parts", "brand"),
 "range-small": ("be-range-5-15", "5, 10 and 15 kVA silent DG sets", "range"),
 "range-mid": ("be-range-20-50", "20, 30 and 50 kVA silent DG sets", "range"),
 "range-upper": ("be-range-63-82", "63 and 82.5 kVA silent DG sets", "range"),
 "range-high": ("be-range-100-125", "100 and 125 kVA silent DG sets", "range"),
}
def logo_img(big=False):
    stem = "logo-badge-400" if big else "logo-badge-160"
    w, h = _DIMS[stem]
    src = _BLOBS[stem] if MODE["m"] == "dc" else f"/assets/img/{stem}.webp"
    return f'<img class="logo-badge" src="{src}" width="{w}" height="{h}" alt="">'

def img_src(key):
    stem = IMAGES[key][0]
    return _BLOBS[stem] if MODE["m"] == "dc" else f"/assets/img/{stem}.webp"

def photo(key, extra="", note=None, eager=False):
    stem, alt, kind = IMAGES[key]
    w, h = _DIMS[stem]
    note = note or {"product": "Example unit", "brand": "Illustrative image", "range": "Illustrative image"}.get(kind, "Representative image")
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    cls = "photo" + (" product" if kind == "product" else "") + (" " + extra if extra else "")
    return (f'<figure class="{cls}"><img src="{img_src(key)}" width="{w}" height="{h}" alt="{alt}" {load}>'
            f'<figcaption><b>{note}</b></figcaption></figure>')

def kimg(key, label="Example unit"):
    stem, alt, kind = IMAGES[key]
    w, h = _DIMS[stem]
    if kind != "product": label = "Range illustration"
    return f'<div class="kimg{" scene" if kind != "product" else ""}"><img src="{img_src(key)}" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async"><span>{label}</span></div>'

def head_section(eyebrow, title, lead="", tag="h2", hid=""):
    idattr = f' id="{hid}"' if hid else ""
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    return f'<div class="sec-head"><div><p class="eyebrow">{eyebrow}</p><{tag}{idattr}>{title}</{tag}></div>{lead_html}</div>'

def crumbs(cur):
    chain = []
    k = cur
    while k:
        chain.append(k)
        k = PAGES[k][6]
    chain.reverse()
    items = []
    for i, k in enumerate(chain):
        if i == len(chain) - 1:
            items.append(f'<li aria-current="page">{PAGES[k][5]}</li>')
        else:
            items.append(f'<li><a href="{L(k)}">{PAGES[k][5]}</a></li>')
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{"".join(items)}</ol></nav>'

def page_hero(cur, eyebrow, h1, lead, side="", ctas="", jump=""):
    return (f'<section class="phero grid-bg"><div class="wrap">{crumbs(cur)}'
            f'<div class="phero-grid"><div><p class="eyebrow">{eyebrow}</p><h1>{h1}</h1><p class="lead">{lead}</p>'
            f'{ctas}{jump}</div><div>{side}</div></div></div></section>')

# ---- header / footer ---------------------------------------------------------
def nav_current(cur):
    # sub-pages highlight their parent in the nav
    return {"open": "dgsets", "silent": "dgsets"}.get(cur, cur)

def header(cur):
    c = nav_current(cur)
    links = "".join(
        f'<a href="{L(k)}"{" aria-current=\"page\"" if k == c else ""}>{PAGES[k][2]}</a>' for k in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap">
<div class="tb-group"><span class="tb-hide">{STREET}, {CITY}</span><span>Open {HOURS}</span></div>
<div class="tb-group"><a href="tel:{PHONE_E164}" data-ev="call">Call {PHONE_DISPLAY}</a><a class="tb-hide" href="{wa("Hello Bharath Engineering, I have a generator enquiry.")}" target="_blank" rel="noopener" data-ev="whatsapp">WhatsApp</a><a class="tb-hide" href="mailto:{EMAIL}" data-ev="email">{EMAIL}</a></div>
</div></div>
<header class="hdr"><div class="wrap">
<a class="logo" href="{L("home")}" aria-label="{NAME} – home">{logo_img()}<span><span class="logo-name">BHARATH</span><span class="logo-sub">ENGINEERING</span></span></a>
<nav class="nav" aria-label="Main">{links}</nav>
<a class="btn btn-or hdr-cta" href="{L("contact", "quote")}">Request a Quote</a>
<details class="mnav"><summary aria-label="Open menu">{icon("menu")}Menu</summary>
<nav class="mnav-panel" aria-label="Mobile">{links}<a class="btn btn-or" href="{L("contact", "quote")}">Request a Quote</a></nav></details>
</div></header>'''

def footer():
    return f'''<footer class="ftr"><div class="wrap">
<div class="ftr-grid">
<div><a class="logo logo-ftr" href="{L("home")}" aria-label="{NAME} – home">{logo_img(True)}</a>
<p style="margin-top:20px;max-width:38ch">DG set rentals, generator sales, AMC and servicing for industrial, commercial and project power requirements across Karnataka.</p>
<address>{STREET},<br>{CITY}, {REGION}, India<br><a href="tel:{PHONE_E164}" data-ev="call">{PHONE_DISPLAY}</a> · <a href="mailto:{EMAIL}" data-ev="email">{EMAIL}</a><br>Open {HOURS}</address></div>
<div><h2>Services</h2><ul>
<li><a href="{L("rental")}">Generator rental</a></li><li><a href="{L("rental", "short-term")}">Short-term hire</a></li><li><a href="{L("rental", "long-term")}">Long-term rental</a></li><li><a href="{L("sales")}">Generator sales</a></li><li><a href="{L("amc")}">AMC &amp; maintenance</a></li><li><a href="{L("amc", "repairs")}">Repairs &amp; breakdown</a></li></ul></div>
<div><h2>Generators</h2><ul>
<li><a href="{L("dgsets")}">All DG sets</a></li><li><a href="{L("open")}">Open DG sets</a></li><li><a href="{L("silent")}">Silent generators</a></li><li><a href="{L("dgsets", "welding")}">Welding generators</a></li><li><a href="{L("dgsets", "estimator")}">Capacity estimator</a></li></ul></div>
<div><h2>Company</h2><ul>
<li><a href="{L("about")}">About us</a></li><li><a href="{L("industries")}">Industries</a></li><li><a href="{L("projects")}">Projects</a></li><li><a href="{L("contact")}">Contact</a></li><li><a href="{MAPS_LINK}" target="_blank" rel="noopener">Directions</a></li></ul></div>
</div>
<div class="ftr-bottom"><span>© <span data-year>2026</span> {NAME}. All rights reserved.</span><span>Serving customers across Karnataka from {CITY}.</span></div>
</div></footer>
<nav class="mbar" aria-label="Quick contact"><a href="tel:{PHONE_E164}" data-ev="call">{icon("phone")}Call</a><a class="mb-wa" href="{wa("Hello Bharath Engineering, I have a generator enquiry.")}" target="_blank" rel="noopener" data-ev="whatsapp">{icon("wa")}WhatsApp</a><a class="mb-q" href="{L("contact", "quote")}">{icon("quote")}Quote</a></nav>'''

# ---- forms ------------------------------------------------------------------
APPS = ["Manufacturing / factory", "Construction site", "Hospital / healthcare", "IT park / data centre", "Hotel / hospitality",
        "Commercial building", "Event / venue", "Educational institution", "Government / infrastructure project", "Agriculture", "Residential", "Other"]
CAP_OPTS = [f"{c} kVA" for c in CAPS]

F = {  # name: (label, kind, options/attrs)
 "name": ("Your name", "text", {"req": True, "ac": "name"}),
 "phone": ("Phone / WhatsApp", "tel", {"req": True, "ac": "tel", "hint": "10-digit mobile number"}),
 "email": ("Email", "email", {"ac": "email"}),
 "company": ("Company / organisation", "text", {"ac": "organization"}),
 "rental_type": ("Rental duration type", "radio", {"opts": ["Short-term (a few days)", "Long-term (months or longer)", "Not sure yet"], "full": True}),
 "capacity": ("Required capacity", "select", {"opts": CAP_OPTS + ["Not sure – need help"]}),
 "config": ("Open or silent", "radio", {"opts": ["Open type", "Silent / enclosed", "No preference"]}),
 "start_date": ("Rental start date", "date", {}),
 "duration": ("Expected duration", "text", {"ph": "e.g. 4 days, 6 months"}),
 "location": ("Site location", "text", {"ph": "Town / area, district", "ac": "address-level2"}),
 "application": ("Application / industry", "select", {"opts": APPS}),
 "fuel_operator": ("Fuel & operator", "select", {"opts": ["Include diesel and operator", "Generator only – we will arrange fuel and operator", "Discuss options with me"]}),
 "capacity_help": ("Not sure which generator capacity I need? Help me choose.", "check", {}),
 "notes": ("Additional requirements", "textarea", {"ph": "Connected load, site access, timings, cable length, anything else", "full": True}),
 "condition": ("New or used", "radio", {"opts": ["New generator", "Used generator", "Show me both"]}),
 "brand": ("Brand preference", "select", {"opts": BRANDS + ["No preference", "Other"]}),
 "gen_brand": ("Generator brand", "select", {"opts": BRANDS + ["Other / not sure"]}),
 "model": ("Model", "text", {"ph": "If known"}),
 "units": ("Number of generators", "number", {"min": "1", "ph": "1"}),
 "service": ("Service required", "select", {"opts": ["Annual maintenance contract (AMC)", "Customised maintenance contract", "Preventive maintenance / scheduled service", "Generator inspection", "Repair", "Breakdown support", "Spare parts", "Installation & commissioning", "Other"]}),
 "issue": ("Issue description", "textarea", {"ph": "What is happening? Running hours or last service date if known", "full": True}),
 "urgency": ("Urgency", "radio", {"opts": ["Emergency – generator is down", "Within a few days", "Planned / scheduled"], "full": True}),
 "enquiry": ("Enquiry type", "select", {"opts": ["Request a quotation", "Generator rental", "Generator sales", "AMC & service", "Spare parts", "Other"]}),
 "need": ("I need to", "select", {"opts": ["Rent a generator", "Buy a generator", "Arrange AMC / service / repair", "Not sure – please advise"]}),
 "message": ("Message", "textarea", {"ph": "Tell us about your requirement", "full": True}),
}
FORMS = {
 "rental": ("DG set rental enquiry", ["name", "phone", "email", "company", "rental_type", "capacity", "config", "start_date", "duration", "location", "application", "fuel_operator", "capacity_help", "notes"]),
 "sales": ("Generator sales enquiry", ["name", "phone", "email", "company", "condition", "capacity", "brand", "config", "location", "application", "notes"]),
 "amc": ("AMC / service enquiry", ["name", "phone", "email", "company", "gen_brand", "capacity", "model", "units", "location", "service", "urgency", "issue"]),
 "contact": ("Website enquiry", ["name", "phone", "email", "enquiry", "location", "message"]),
 "quick": ("Quick enquiry", ["name", "phone", "need", "capacity", "location", "message"]),
}
LABELS = {k: v[0] for k, v in F.items()}
TITLES = {k: v[0] for k, v in FORMS.items()}

def field(kind_form, name):
    label, typ, o = F[name]
    fid = f"{kind_form}-{name.replace('_', '-')}"
    req = o.get("req")
    star = ' <span class="req" aria-hidden="true">*</span>' if req else ' <span class="opt">(optional)</span>'
    full = " full" if o.get("full") or typ == "textarea" or typ == "check" else ""
    ra = ' required aria-required="true"' if req else ""
    ac = f' autocomplete="{o["ac"]}"' if o.get("ac") else ""
    ph_ = f' placeholder="{o["ph"]}"' if o.get("ph") else ""
    hint = f'<span class="hint" id="{fid}-h">{o["hint"]}</span>' if o.get("hint") else ""
    desc = f' aria-describedby="{fid}-h"' if o.get("hint") else ""
    if typ == "radio":
        opts = "".join(f'<label class="radio"><input type="radio" name="{name}" value="{esc(v)}">{v}</label>' for v in o["opts"])
        return f'<fieldset class="field{full}"><legend>{label}{star}</legend><div class="radios">{opts}</div></fieldset>'
    if typ == "check":
        return f'<div class="field full"><label class="check" for="{fid}"><input type="checkbox" id="{fid}" name="{name}" value="Yes – please help me choose">{label}</label></div>'
    if typ == "select":
        opts = '<option value="">Select…</option>' + "".join(f'<option>{v}</option>' for v in o["opts"])
        ctrl = f'<select id="{fid}" name="{name}"{ra}>{opts}</select>'
    elif typ == "textarea":
        ctrl = f'<textarea id="{fid}" name="{name}" rows="4"{ph_}></textarea>'
    elif typ == "tel":
        ctrl = f'<input id="{fid}" name="{name}" type="tel" inputmode="tel" pattern="[0-9+()\\s\\-]{{10,16}}" title="Enter a 10-digit mobile number, optionally with +91"{ra}{ac}{desc}>'
    elif typ == "number":
        ctrl = f'<input id="{fid}" name="{name}" type="number" inputmode="numeric" min="{o.get("min","0")}"{ph_}>'
    else:
        ctrl = f'<input id="{fid}" name="{name}" type="{typ}"{ra}{ac}{ph_}>'
    return f'<div class="field{full}"><label for="{fid}">{label}{star}</label>{ctrl}{hint}</div>'

def form(kind, mode, title=None, intro=None, fid=None):
    t, fields = FORMS[kind]
    body = "".join(field(kind, n) for n in fields)
    title_html = f'<h3 class="form-title">{title}</h3>' if title else ""
    intro_html = f'<p class="form-intro">{intro}</p>' if intro else ""
    idattr = f' id="{fid}"' if fid else ""
    note = 'Only name and phone are required. Your details are used only to respond to this enquiry.'
    if mode == "static":
        btn = f'<button class="btn btn-or" type="submit">Send enquiry {icon("arrow")}</button>'
        succ = (f'<div class="success" hidden tabindex="-1" role="status" aria-live="polite"><h3 data-s-title>Your enquiry is ready to send</h3>'
                f'<p data-s-text>Choose how to send it. WhatsApp opens with your details filled in, and nothing is sent until you press send.</p>'
                f'<div class="btn-row"><a class="btn btn-wa btn-sm" data-wa href="{wa("Hello")}" target="_blank" rel="noopener" data-ev="whatsapp">{icon("wa")}Send on WhatsApp</a>'
                f'<a class="btn btn-line btn-sm" data-mail href="mailto:{EMAIL}" data-ev="email">{icon("mail")}Send by email</a>'
                f'<a class="btn btn-line btn-sm" href="tel:{PHONE_E164}" data-ev="call">{icon("phone")}Or call us</a></div></div>')
        open_tag = f'<form class="form" data-form="{kind}"{idattr} aria-label="{t}">'
    else:
        btn = f'<button class="btn btn-or" type="button" onClick="{{{{submit.{kind}}}}}">Send enquiry {icon("arrow")}</button>'
        succ = (f'<sc-if value="{{{{sent.{kind}}}}}" hint-placeholder-val="{{{{ false }}}}"><div class="success" role="status"><h3>Your enquiry is ready to send</h3>'
                f'<p>Choose how to send it. WhatsApp opens with your details filled in, and nothing is sent until you press send.</p>'
                f'<div class="btn-row"><a class="btn btn-wa btn-sm" href="{{{{wa.{kind}}}}}" target="_blank" rel="noopener">{icon("wa")}Send on WhatsApp</a>'
                f'<a class="btn btn-line btn-sm" href="{{{{mail.{kind}}}}}">{icon("mail")}Send by email</a>'
                f'<a class="btn btn-line btn-sm" href="tel:{PHONE_E164}">{icon("phone")}Or call us</a></div></div></sc-if>')
        open_tag = f'<form class="form"{idattr} aria-label="{t}">'
    return (f'{open_tag}{title_html}{intro_html}<div class="fgrid">{body}</div>'
            f'<div class="form-foot"><p class="form-note">{note}</p>{btn}</div>{succ}</form>')

def estimator(mode):
    if mode == "static":
        kw = '<input id="est-kw" type="number" min="0" step="0.1" inputmode="decimal" placeholder="e.g. 32">'
        pf = ('<select id="est-pf"><option value="0.8">0.8 – standard DG rating basis</option>'
              '<option value="0.9">0.9 – mostly resistive loads</option><option value="0.7">0.7 – motor-heavy loads</option></select>')
        num = '<span id="est-kva">–</span>'
        msg = '<p id="est-msg">Enter your total running load in kW to see an indicative capacity.</p>'
        btn = f'<a class="btn btn-or" id="est-wa" href="{wa("I need help choosing a DG set capacity.")}" target="_blank" rel="noopener" data-ev="whatsapp">{icon("wa")}Ask our team to confirm</a>'
    else:
        kw = '<input id="est-kw" type="number" min="0" step="0.1" inputmode="decimal" placeholder="e.g. 32" value="{{est.kw}}" onChange="{{est.onKw}}">'
        pf = ('<select id="est-pf" value="{{est.pf}}" onChange="{{est.onPf}}"><option value="0.8">0.8 – standard DG rating basis</option>'
              '<option value="0.9">0.9 – mostly resistive loads</option><option value="0.7">0.7 – motor-heavy loads</option></select>')
        num = '<span>{{est.kva}}</span>'
        msg = '<p>{{est.msg}}</p>'
        btn = f'<a class="btn btn-or" href="{{{{est.wa}}}}" target="_blank" rel="noopener">{icon("wa")}Ask our team to confirm</a>'
    return f'''<div class="est" id="estimator">
<div class="est-in"><p class="eyebrow">Capacity estimator</p><h3 style="font-size:clamp(26px,2.6vw,34px)">How much generator do you need?</h3>
<p class="muted small">A quick first estimate. Rated kVA = running load (kW) ÷ power factor, plus 20% headroom, rounded up to the nearest capacity we list.</p>
<div class="fgrid"><div class="field"><label for="est-kw">Total running load (kW)</label>{kw}</div>
<div class="field"><label for="est-pf">Load power factor</label>{pf}</div></div>
<p class="hint">Motor starting current, UPS/VFD loads, future expansion and site conditions can change the right size. Our team will confirm before you rent or buy.</p></div>
<div class="est-out" aria-live="polite"><p class="mono">Indicative capacity</p><p class="est-num">{num}<small>kVA</small></p>{msg}{btn}</div>
</div>'''

def map_block(mode):
    if mode == "static":
        return f'<div class="map"><iframe src="{MAPS_EMBED}" title="Map showing {NAME}, {CITY}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>'
    return (f'<div class="map"><div class="map-ph"><span class="ph-badge">Google Map embeds here on the live site</span>'
            f'<p style="font-weight:600;font-size:18px">{ADDRESS_LINE}</p><a class="btn btn-ink btn-sm" href="{MAPS_LINK}" target="_blank" rel="noopener">{icon("pin")}Open in Google Maps</a></div></div>')

# ---- JSON-LD ------------------------------------------------------------------
def jsonld(cur):
    biz = {
        "@type": "LocalBusiness", "@id": SITE_URL + "/#business", "name": NAME, "url": SITE_URL + "/",
        "telephone": PHONE_E164, "email": EMAIL,
        "logo": SITE_URL + "/assets/img/logo-512.png", "image": SITE_URL + "/assets/img/og-image.jpg",
        "address": {"@type": "PostalAddress", "streetAddress": STREET, "addressLocality": CITY, "addressRegion": REGION, "addressCountry": "IN"},
        "areaServed": {"@type": "State", "name": "Karnataka"},
        "description": "Diesel generator (DG set) rentals, sales, annual maintenance contracts, servicing, repairs and spare parts.",
        "knowsAbout": ["DG set rental", "Diesel generator sales", "Silent generators", "Open DG sets", "Welding generators", "DG set AMC", "Generator maintenance and repair"],
        "contactPoint": {"@type": "ContactPoint", "telephone": PHONE_E164, "contactType": "sales", "areaServed": "IN-KA"},
    }
    graph = [biz, {"@type": "WebSite", "@id": SITE_URL + "/#website", "url": SITE_URL + "/", "name": NAME, "publisher": {"@id": SITE_URL + "/#business"}}]
    if cur != "home":
        chain, k = [], cur
        while k:
            chain.append(k); k = PAGES[k][6]
        chain.reverse()
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": PAGES[k][5], "item": SITE_URL + PAGES[k][0]} for i, k in enumerate(chain)]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)

FONTS = "https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,500..900&family=IBM+Plex+Mono:wght@500&family=IBM+Plex+Sans:wght@400;500;600&display=swap"
