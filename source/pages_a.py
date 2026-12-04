from lib import *

INDUSTRIES = [
 ("manufacturing", "Manufacturing & factories", "Standby and prime power for production lines, compressors and utilities, plus AMC to keep sets ready."),
 ("construction", "Construction companies", "Temporary site power that moves with the project: tower cranes, mixers, lighting, site offices."),
 ("infrastructure", "Infrastructure contractors", "Generators for remote work fronts, camps and equipment where grid supply is not yet available."),
 ("healthcare", "Hospitals & healthcare", "Backup planning, silent sets and routine maintenance for facilities that cannot afford downtime."),
 ("it", "IT parks & data centres", "Capacity discussions based on your load profile, with scheduled servicing for standby sets."),
 ("hospitality", "Hotels & hospitality", "Silent generators for guest areas, kitchens and lifts, with maintenance that fits your operations."),
 ("commercial", "Commercial buildings", "Building backup for common areas, lifts, pumps and tenants, sized to the connected load."),
 ("events", "Events & venues", "Short-term hire with diesel and an operator, delivered and set up before your event starts."),
 ("education", "Educational institutions", "Campus backup for labs, hostels and exam periods, with AMC for existing generators."),
 ("government", "Government projects", "Project supply, rental and servicing on the terms set out in your tender or work order."),
 ("agriculture", "Agriculture", "Power for pumps, cold storage, processing and farm machinery where supply is unreliable."),
 ("business", "Commercial businesses", "Right-sized sets for shops, showrooms, workshops and offices, to rent or to buy."),
]

FAQS = [
 ("What is the difference between short-term and long-term generator rental?",
  "Short-term rental is for a few days. Bharath Engineering supplies the generator together with diesel, an operator and associated rental support. Long-term rental is for months or longer. We supply the generator, and diesel, operator and other operating arrangements are agreed with you based on what you prefer."),
 ("Which generator capacities do you handle?",
  "We list 14 capacities: 5, 7.5, 10, 15, 20, 25, 30, 40, 50, 63, 82, 82.5, 100 and 125 kVA, in open and silent (enclosed) configurations. Availability of a specific unit is confirmed when you enquire."),
 ("How do I know which capacity I need?",
  "Start with your total running load in kW. Our online estimator gives a first figure, and our team then checks motor starting loads, power factor, operating pattern and site conditions before recommending a set. You can also tick “help me choose” on any enquiry form."),
 ("Should I choose an open or a silent DG set?",
  "Silent sets have an acoustic enclosure and suit hospitals, hotels, offices, residential areas and events. Open sets suit industrial yards, construction sites and generator rooms where noise is less critical and the unit is protected from the weather. We will advise based on your site."),
 ("Do you sell used generators?",
  "Yes. We sell both new and used generators. For a used unit we share the details we have, such as age, running hours, condition and service history, before you decide."),
 ("Do you service generators of other brands?",
  "Yes. We provide multi-brand servicing, including Kirloskar, Cummins, Mahindra, Ashok Leyland, Caterpillar, Asher and Perkins sets, along with spare parts, repairs and maintenance contracts."),
 ("Which areas do you cover?",
  "We are based in Doddaballapur and serve customers across Karnataka. Transport, installation and commissioning are arranged according to your site and the agreed scope."),
 ("What details should I share for a quick quotation?",
  "Your name and phone number are enough to start. Capacity (or connected load), open or silent preference, site location, start date and duration help us respond with a more accurate quotation."),
]

def kva_ruler():
    import math
    ticks = []
    for c in CAPS:
        h = round(8 + math.sqrt(float(c) / 125) * 92)
        ticks.append(f'<a class="tick" href="{L("dgsets", "kva-" + c.replace(".", "-"))}" aria-label="{c} kVA generators"><i style="height:{h}px"></i><b>{c}</b><small>kVA</small></a>')
    return (f'<div class="ruler"><div class="ruler-head"><span>Capacity range · 14 ratings from 5 to 125 kVA</span>'
            f'<a href="{L("dgsets")}">Browse all DG sets →</a></div><div class="ticks">{"".join(ticks)}</div></div>')

def rental_compare():
    return f'''<div class="tbl"><table class="compare">
<caption class="sr-only">Short-term versus long-term generator rental</caption>
<thead><tr><th scope="col"><span class="mono">Compare</span>Rental model</th><th scope="col"><span class="mono">A few days</span>Short-term rental</th><th scope="col"><span class="mono">Months or longer</span>Long-term rental</th></tr></thead>
<tbody>
<tr><th scope="row">Generator</th><td><span class="yes">Supplied by Bharath Engineering</span></td><td><span class="yes">Supplied by Bharath Engineering</span></td></tr>
<tr><th scope="row">Diesel / fuel</th><td><span class="yes">Supplied by Bharath Engineering</span></td><td><span class="agree">As per your preference and agreement</span></td></tr>
<tr><th scope="row">Operator</th><td><span class="yes">Supplied by Bharath Engineering</span></td><td><span class="agree">As per your preference and agreement</span></td></tr>
<tr><th scope="row">Rental support</th><td><span class="yes">Associated rental support included</span></td><td><span class="agree">Operating arrangements agreed with you</span></td></tr>
<tr><th scope="row">Typical use</th><td>Events, shutdowns, short works, urgent backup</td><td>Construction projects, interim factory or building power</td></tr>
</tbody></table></div>'''

KVA_IMG = {"5":"kva-5","7.5":"kva-small","10":"kva-small","15":"kva-small","20":"kva-mid","25":"kva-25","30":"kva-mid","40":"kva-mid","50":"open-50","63":"kva-82","82":"kva-82","82.5":"kva-82-5","100":"kva-100","125":"kva-125"}

def kva_card(c):
    b = band(c)
    cid = "kva-" + c.replace(".", "-")
    rent = wa(f"I am interested in renting a {c} kVA DG set. Please share availability and quotation details.")
    buy = wa(f"I am interested in buying a {c} kVA DG set. Please share options and quotation details.")
    svc = wa(f"I need service / AMC support for a {c} kVA DG set.")
    return f'''<article class="kcard" id="{cid}" data-r="{b}">
{kimg(KVA_IMG[c])}
<div class="kcard-top"><p class="k">{c}<small>kVA</small></p><span class="band">{BAND_LABEL[b]}</span></div>
<dl><dt>Configs</dt><dd>Open · Silent</dd><dt>Use</dt><dd>{BAND_USE[b]}</dd><dt>Brands</dt><dd>Multi-brand, confirmed per unit</dd></dl>
<div class="acts"><a class="btn btn-ink btn-sm" href="{rent}" target="_blank" rel="noopener" data-ev="whatsapp" aria-label="Rent a {c} kVA generator on WhatsApp">Rent</a><a class="btn btn-line btn-sm" href="{buy}" target="_blank" rel="noopener" data-ev="whatsapp" aria-label="Buy a {c} kVA generator on WhatsApp">Buy</a><a class="tlink" href="{svc}" target="_blank" rel="noopener" data-ev="whatsapp">Service or AMC for {c} kVA</a></div>
</article>'''

def catalog():
    chips = ('<span class="flabel" id="flt">Filter by capacity</span>'
             '<label class="chip chip-all"><input type="radio" name="kband" id="f-all" aria-describedby="flt"><span>All 14</span></label>'
             + "".join(f'<label class="chip"><input type="radio" name="kband" id="f-{k}" aria-describedby="flt"><span>{v}</span></label>' for k, v in BAND_LABEL.items()))
    return f'<div class="catalog" id="catalogue"><div class="filters" role="group" aria-labelledby="flt">{chips}</div><div class="kcards">{"".join(kva_card(c) for c in CAPS)}</div></div>'

def faq_block(items):
    return '<div class="faq">' + "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'

def cta_band(mode, title="Tell us what you need to power.", form_kind="quick"):
    return f'''<section class="cta-band sec grid-bg" aria-labelledby="cta-h"><div class="wrap"><div class="cta-grid">
<div><p class="eyebrow">Enquiry</p><h2 id="cta-h">{title}</h2>
<p class="lead" style="margin-top:22px">Share a few details and we will respond with availability, a recommended capacity and a quotation. For urgent requirements, call or WhatsApp directly.</p>
<div class="contact-lines">
<a href="tel:{PHONE_E164}" data-ev="call"><span>Call</span><b>{PHONE_DISPLAY}</b></a>
<a href="{wa("Hello Bharath Engineering, I have a generator enquiry.")}" target="_blank" rel="noopener" data-ev="whatsapp"><span>WhatsApp</span><b>{PHONE_DISPLAY}</b></a>
<a href="mailto:{EMAIL}" data-ev="email"><span>Email</span><b>{EMAIL}</b></a>
<div><span>Hours</span><b>{HOURS}</b></div></div></div>
<div>{form(form_kind, mode, "Quick enquiry", "We reply by phone or WhatsApp.")}</div>
</div></div></section>'''

# ---------------------------------------------------------------------------
def home(mode):
    paths = f'''<div class="paths">
<div class="path"><span class="num">01 / RENT</span><h3>Generator rentals</h3><p>Short-term hire for a few days with diesel and an operator, or long-term rental on terms agreed with you.</p>
<ul class="ticklist"><li>Industrial, construction and event hire</li><li>Open or silent, 5 to 125 kVA</li><li>Transport, installation and connection</li></ul><a class="tlink" href="{L("rental")}">Explore rentals</a></div>
<div class="path"><span class="num">02 / BUY</span><h3>Generator sales</h3><p>New and used DG sets across leading brands, in open, silent, welding and power configurations.</p>
<ul class="ticklist"><li>New and used generators</li><li>Help choosing the right capacity</li><li>Delivery, installation and commissioning</li></ul><a class="tlink" href="{L("sales")}">Explore sales</a></div>
<div class="path"><span class="num">03 / MAINTAIN</span><h3>AMC &amp; services</h3><p>Annual or customised maintenance contracts, scheduled servicing, repairs, breakdown support and spare parts.</p>
<ul class="ticklist"><li>Multi-brand servicing</li><li>Preventive maintenance and inspections</li><li>Repairs, breakdown support and parts</li></ul><a class="tlink" href="{L("amc")}">Explore AMC &amp; services</a></div>
</div>'''
    tiles = "".join(f'<a class="ktile" href="{L("dgsets", "kva-" + c.replace(".", "-"))}"><b>{c}</b><span>kVA</span><em>{BAND_LABEL[band(c)]}</em></a>' for c in CAPS)
    inds = "".join(f'<div class="ind"><span class="n">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></div>' for i, (_, t, d) in enumerate(INDUSTRIES))
    why = [
     ("20 years in generators", "Two decades of renting, selling and servicing diesel generators for Karnataka businesses and projects."),
     ("One partner for the whole life of a set", "Rent it, buy it and maintain it with the same team, instead of juggling a supplier and a separate service vendor."),
     ("14 capacities, open or silent", "From 5 kVA for a small office to 125 kVA for industrial loads, so the set fits the load rather than the other way round."),
     ("Rental terms that fit the job", "Fully supported short-term hire, or long-term rental where you decide how fuel and operation are handled."),
     ("Multi-brand service and parts", "Kirloskar, Cummins, Mahindra, Ashok Leyland, Caterpillar, Asher, Perkins and other major brands."),
     ("Delivered, installed, connected", "Transportation, deployment, installation, electrical connections and commissioning handled by our team."),
    ]
    why_html = "".join(f'<div><span class="n">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(why))
    return f'''
<section class="hero grid-bg" aria-labelledby="hero-h"><div class="wrap">
<div class="hero-grid"><div>
<p class="eyebrow">DG set rentals · Sales · AMC — Karnataka</p>
<h1 id="hero-h">Reliable Power.<span class="l2">Complete Generator Solutions.</span></h1>
<p class="lead">DG set rentals, generator sales and complete maintenance support for industrial, commercial and project requirements across Karnataka.</p>
<div class="btn-row"><a class="btn btn-or" href="{L("rental")}">Explore Generator Rentals {icon("arrow")}</a><a class="btn btn-line" href="{L("sales")}">Explore Generator Sales</a></div>
<div class="hero-contact"><a href="{L("contact")}">Contact Our Team</a><span>or call <a href="tel:{PHONE_E164}" data-ev="call">{PHONE_DISPLAY}</a></span></div>
</div>
{photo("hero-site", eager=True)}
</div>
{kva_ruler()}
</div></section>

<section class="sec-tight" aria-label="Key facts"><div class="wrap"><div class="stats">
<div class="stat"><b>20</b><span>Years of generator experience</span></div>
<div class="stat"><b>1,000<em>+</em></b><span>Customers and projects served</span></div>
<div class="stat"><b>14</b><span>Capacities from 5 to 125 kVA</span></div>
<div class="stat"><b>7<em>+</em></b><span>Major brands sold, rented and serviced</span></div>
</div></div></section>

<section class="sec" aria-labelledby="svc-h" style="padding-top:clamp(32px,4vw,56px)"><div class="wrap">
{head_section("What we do", "Rent it, buy it, keep it running.", "Three clear ways to work with us, from a few days of site power to a maintenance contract for the generator you already own.", hid="svc-h")}
{paths}
</div></section>

<section class="sec paper" aria-labelledby="rm-h"><div class="wrap">
{head_section("Rental models", "Two rental models. No confusion about who supplies what.", "Short-term hire comes fully supported. Long-term rental gives you the generator and leaves fuel and operation to your preference.", hid="rm-h")}
{rental_compare()}
<div class="btn-row" style="margin-top:28px"><a class="btn btn-ink" href="{L("rental", "rental-form")}">Request a rental quote</a><a class="tlink" href="{L("rental")}">How rentals work</a></div>
</div></section>

<section class="sec" aria-labelledby="cap-h"><div class="wrap">
{head_section("Generator catalogue", "Every capacity, 5 to 125 kVA.", "Pick a rating to see configurations and enquire about renting, buying or servicing that size. Not sure? Use the capacity estimator.", hid="cap-h")}
<div class="kgrid">{tiles}</div>
<div class="btn-row" style="margin-top:28px"><a class="btn btn-ink" href="{L("dgsets")}">Browse the DG set catalogue</a><a class="tlink" href="{L("dgsets", "estimator")}">Estimate the capacity you need</a></div>
</div></section>

<section class="sec paper" aria-labelledby="type-h"><div class="wrap">
{head_section("Configurations", "Open or silent: choose for the site.", "Both configurations are available across the range. The right one depends on where the generator will run and who will be near it.", hid="type-h")}
<div class="split">
<article class="tcard">{photo("open-fpt", "wide")}<h3>Open DG sets</h3><p>Engine and alternator on a base frame, without an acoustic canopy. Practical for industrial yards, construction sites and dedicated generator rooms. Includes power and welding generators.</p>
<div class="tags"><span class="tag">Power generators</span><span class="tag">Welding generators</span><span class="tag">5–125 kVA</span></div><a class="tlink" href="{L("open")}">Open DG sets</a></article>
<article class="tcard">{photo("kva-82", "wide")}<h3>Silent DG sets</h3><p>Generator housed in an acoustic enclosure that reduces noise and protects the set from weather. Suited to hospitals, hotels, offices, residential areas and events.</p>
<div class="tags"><span class="tag">Acoustic enclosure</span><span class="tag">Weather protection</span><span class="tag">5–125 kVA</span></div><a class="tlink" href="{L("silent")}">Silent generators</a></article>
</div></div></section>

<section class="sec" aria-labelledby="br-h"><div class="wrap">
{head_section("Brands handled", "Multi-brand by design.", "We sell, rent and service generators from India’s major manufacturers. Ask about a specific make or model.", hid="br-h")}
<div class="brands">{"".join(f'<div class="brand">{b}</div>' for b in BRANDS)}<div class="brand more">+ other major brands</div></div>
<p class="note">Brand names are shown to describe the equipment we handle. They do not indicate an authorised dealership or manufacturer endorsement.</p>
</div></section>

<section class="sec dark grid-bg" style="position:relative" aria-labelledby="ind-h"><div class="wrap">
{head_section("Industries served", "Power for the work Karnataka does.", "From a three-day event to a multi-year factory backup plan, each sector needs something different from its generator.", hid="ind-h")}
<div class="ind-grid">{inds}</div>
<div class="btn-row" style="margin-top:32px"><a class="tlink" href="{L("industries")}">Solutions by industry</a></div>
</div></section>

<section class="sec" aria-labelledby="why-h"><div class="wrap">
{head_section("Why Bharath Engineering", "Experience you can call on.", hid="why-h")}
<div class="why">{why_html}</div>
</div></section>

<section class="sec paper" aria-labelledby="gal-h"><div class="wrap">
{head_section("In the field", "Generators at work.", "Generator supply, servicing, commissioning, transport and event power.", hid="gal-h")}
<div class="gallery">
{photo("fleet")}
{photo("tech-panel")}
{photo("commissioning")}
{photo("crane")}
{photo("event")}
</div>
<div class="btn-row" style="margin-top:28px"><a class="tlink" href="{L("projects")}">View projects</a></div>
</div></section>

<section class="sec" aria-labelledby="proof-h"><div class="wrap">
{head_section("Customer proof", "Trusted by industry.", "Customer names, logos and testimonials are published only with each customer’s written permission.", hid="proof-h")}
<div class="proof">
<div class="quote-ph"><span class="ph-badge">Testimonial placeholder</span><blockquote>An approved customer testimonial will appear here, with the person’s name, role and organisation.</blockquote><p class="muted small">Collect via Google reviews or a signed approval. Do not edit quotes beyond trimming for length.</p></div>
<div class="logo-slots"><div class="logo-slot">Approved client logo</div><div class="logo-slot">Approved client logo</div><div class="logo-slot">Approved client logo</div><div class="logo-slot">Approved client logo</div><div class="logo-slot">Approved client logo</div><div class="logo-slot">Approved client logo</div></div>
</div></div></section>

<section class="sec paper" aria-labelledby="faq-h"><div class="wrap"><div class="faq-wrap">
<div><p class="eyebrow">FAQs</p><h2 id="faq-h">Straight answers.</h2><p class="lead" style="margin-top:20px">Still unsure? Call <a href="tel:{PHONE_E164}" data-ev="call">{PHONE_DISPLAY}</a> and talk to the team.</p></div>
{faq_block(FAQS)}
</div></div></section>

{cta_band(mode)}
'''

# ---------------------------------------------------------------------------
def dgsets(mode):
    side = f'''<dl class="facts"><div><dt>Capacities</dt><dd>14 ratings</dd></div><div><dt>Range</dt><dd>5 – 125 kVA</dd></div><div><dt>Configurations</dt><dd>Open · Silent</dd></div><div><dt>Applications</dt><dd>Power · Welding</dd></div><div><dt>For</dt><dd>Rent · Buy · Service</dd></div></dl>'''
    jump = f'<div class="jump"><a href="#catalogue">Catalogue</a><a href="#estimator">Capacity estimator</a><a href="#types">Generator types</a><a href="#welding">Welding generators</a></div>'
    hero = page_hero("dgsets", "DG set catalogue", "Diesel generators from 5 to 125 kVA",
        "Browse every capacity we handle, in open and silent configurations, for rental, purchase or service. Correct sizing depends on your load and application, so our team confirms every recommendation.", side, jump=jump)
    types = [
     ("Open DG sets", "Open-frame generators for yards, sites and generator rooms.", L("open"), "open"),
     ("Silent DG sets", "Acoustic enclosures for noise-sensitive locations.", L("silent"), "silent"),
    ]
    return hero + f'''
<section class="sec" aria-labelledby="cat-h"><div class="wrap">
{head_section("Catalogue", "Choose a capacity.", "Each rating is available to enquire for rent, purchase or service. Models, brands and stock are confirmed with your quotation.", hid="cat-h")}
{catalog()}
<div class="callout" style="margin-top:28px">{icon("info")}<p><b>About specifications.</b> Engine, alternator, dimensions, fuel tank, consumption and noise data vary by make and model. We share the manufacturer’s datasheet for the exact unit you are offered rather than publishing generic figures.</p></div>
</div></section>

<section class="sec paper" aria-labelledby="est-h"><div class="wrap">
<h2 id="est-h" class="sr-only">Capacity estimator</h2>
{estimator(mode)}
</div></section>

<section class="sec" id="types" aria-labelledby="types-h"><div class="wrap">
{head_section("Generator types", "Four ways to organise the range.", "Configuration describes the housing. Application describes the job. Most capacities are available as open or silent power generators; welding generators are open-type machines built for fabrication work.", hid="types-h")}
<div class="split">
<article class="tcard">{photo("open-50", "wide")}<p class="eyebrow" style="margin:0">Configuration</p><h3>Open DG sets</h3><p>Engine, alternator and control panel on a base frame, without an acoustic canopy. Easy to access and service; needs weather protection and a site where noise is acceptable.</p><a class="tlink" href="{L("open")}">Open DG sets</a></article>
<article class="tcard">{photo("kva-100", "wide")}<p class="eyebrow" style="margin:0">Configuration</p><h3>Silent / enclosed DG sets</h3><p>The same core equipment inside a sound-attenuating, weather-protective enclosure. The choice for hospitals, hotels, offices, residential areas and events.</p><a class="tlink" href="{L("silent")}">Silent generators</a></article>
<article class="tcard" id="welding" style="scroll-margin-top:100px">{photo("welding", "wide")}<p class="eyebrow" style="margin:0">Application</p><h3>Welding generators</h3><p>Open-type generators used to power welding and fabrication work on sites without suitable grid supply, such as structural steel, pipelines and maintenance jobs. Tell us the welding process and duty so we can match the machine.</p><a class="tlink" href="{wa("I am interested in a welding generator. Please share options for rent or purchase.")}" target="_blank" rel="noopener" data-ev="whatsapp">Enquire about welding generators</a></article>
<article class="tcard">{photo("kva-25", "wide")}<p class="eyebrow" style="margin:0">Application</p><h3>Power generators</h3><p>Standby and prime-power DG sets that supply buildings, plants and sites. Available in open or silent configuration across all 14 capacities, to rent or to buy.</p><a class="tlink" href="{L("rental")}">Rent a power generator</a></article>
</div></div></section>

<section class="sec-tight paper" aria-labelledby="dgb-h"><div class="wrap">
<div class="sec-head" style="margin-bottom:28px"><div><p class="eyebrow">Brands handled</p><h2 id="dgb-h" style="font-size:clamp(26px,3vw,38px)">Kirloskar, Cummins, Mahindra and more.</h2></div><p class="lead">Brand availability differs by capacity and by rental, sale or service. Ask for the make you prefer.</p></div>
<div class="brands">{"".join(f'<div class="brand">{b}</div>' for b in BRANDS)}<div class="brand more">+ other major brands</div></div>
</div></section>

<section class="sec-tight" aria-label="Next steps"><div class="wrap"><div class="g3">
<a class="box" href="{L("rental")}" style="text-decoration:none;color:inherit"><span class="n">RENT</span><h3>Generator rentals</h3><p>Short-term with fuel and operator, or long-term on agreed terms.</p><span class="tlink">Rentals</span></a>
<a class="box" href="{L("sales")}" style="text-decoration:none;color:inherit"><span class="n">BUY</span><h3>Generator sales</h3><p>New and used DG sets with delivery and installation.</p><span class="tlink">Sales</span></a>
<a class="box" href="{L("amc")}" style="text-decoration:none;color:inherit"><span class="n">SERVICE</span><h3>AMC &amp; services</h3><p>Maintenance contracts, repairs, breakdown support and parts.</p><span class="tlink">AMC &amp; services</span></a>
</div></div></section>
{cta_band(mode, "Need help choosing a generator?")}
'''

def caps_pills(prefix):
    p = (prefix + " ") if prefix else ""
    out = []
    for c in CAPS:
        msg = f"I am interested in a {c} kVA {p}DG set. Please share availability and quotation details."
        out.append(f'<a href="{wa(msg)}" target="_blank" rel="noopener" data-ev="whatsapp">{c} kVA</a>')
    return '<div class="pill-list">' + "".join(out) + '</div>'

def spec_table(title_note):
    rows = ["Rated output (kVA / kW)", "Voltage, phase and frequency", "Engine make and model", "Alternator make and model", "Fuel tank capacity", "Fuel consumption at stated load", "Dimensions and weight", "Noise rating and test distance", "Compliance / certification"]
    body = "".join(f'<tr><th scope="row">{r}</th><td class="tbd">From the manufacturer’s datasheet for the quoted model</td></tr>' for r in rows)
    return f'<div class="tbl"><table><caption class="sr-only">{title_note}</caption><thead><tr><th scope="col"><span class="mono">Specification</span>Field</th><th scope="col"><span class="mono">Source</span>What you receive</th></tr></thead><tbody>{body}</tbody></table></div>'

def open_page(mode):
    side = photo("open-fpt", eager=True)
    hero = page_hero("open", "Open type DG sets", "Open DG sets for sites, yards and generator rooms",
        "Open-type diesel generators, including power and welding generators, from 5 to 125 kVA. Practical, accessible and easy to service where noise is not the main concern.", side,
        ctas=f'<div class="btn-row"><a class="btn btn-or" href="{wa("I am interested in an open type DG set. Please share availability and quotation details.")}" target="_blank" rel="noopener" data-ev="whatsapp">{icon("wa")}Enquire on WhatsApp</a><a class="btn btn-line" href="{L("rental", "rental-form")}">Rental enquiry form</a></div>')
    return hero + f'''
<section class="sec" aria-labelledby="od-h"><div class="wrap"><div class="g2">
<div>{head_section("Design", "What “open type” means.", tag="h2", hid="od-h").replace('class="sec-head"', 'class="sec-head" style="grid-template-columns:1fr;margin-bottom:24px"')}
<div class="prose"><p>An open DG set has its engine, alternator, radiator and control panel mounted on a common base frame, with no acoustic canopy around them. Many models carry the fuel tank in the base frame.</p>
<p>Without an enclosure, every part is easy to reach for inspection and servicing, the set is lighter and simpler to move, and cooling air flows freely. In exchange it is louder than a silent set and depends on the site for protection from rain, dust and unauthorised access.</p></div></div>
<div class="tcard" style="background:var(--paper);border-color:var(--paper)"><div class="art" style="background:#fff">{OPEN_SVG}</div><p class="small muted">Illustration of a typical open-frame layout: radiator, engine, alternator and control panel on a base frame. Actual layout varies by model.</p></div>
</div></div></section>

<section class="sec paper" aria-labelledby="oa-h"><div class="wrap">
{head_section("Applications", "Where open sets make sense.", hid="oa-h")}
<div class="g4">
<div class="box"><span class="n">01</span><h3>Construction sites</h3><p>Temporary power for equipment, lighting and site offices where noise is expected.</p></div>
<div class="box"><span class="n">02</span><h3>Industrial yards</h3><p>Factory and warehouse backup installed in a generator room or covered bay.</p></div>
<div class="box"><span class="n">03</span><h3>Welding &amp; fabrication</h3><p>Welding generators for structural, pipeline and maintenance work away from grid supply.</p></div>
<div class="box"><span class="n">04</span><h3>Agriculture &amp; utilities</h3><p>Pumps and processing equipment in open, well-ventilated locations.</p></div>
</div></div></section>

<section class="sec" aria-labelledby="oc-h"><div class="wrap"><div class="g2">
<div>{head_section("Configurations", "Power or welding.", tag="h2", hid="oc-h").replace('class="sec-head"', 'class="sec-head" style="grid-template-columns:1fr;margin-bottom:24px"')}
<ul class="ticklist"><li><b>Open power generators</b> for standby or prime power to buildings, plants and sites</li><li><b>Open welding generators</b> for fabrication and site welding</li><li>Available new or used, for rent or purchase, subject to unit availability</li><li>Panel, fuel tank and accessories as per the quoted model</li></ul></div>
<div><p class="eyebrow">Site requirements</p><h3 style="margin-bottom:16px">What the site needs to provide</h3>
<div class="prose"><p>Before installing an open set, we assess ventilation and exhaust routing, protection from rain and dust, guarding and access control, distance from occupied areas, and a level base. These factors decide whether an open set is the right choice or a silent set is safer and more practical.</p></div>
<div class="callout" style="margin-top:20px">{icon("info")}<p>If neighbours, patients, guests or staff will be close to the generator, consider a <a href="{L("silent")}">silent DG set</a>.</p></div></div>
</div></div></section>

<section class="sec-tight paper" aria-labelledby="ocap-h"><div class="wrap">
<div class="sec-head" style="margin-bottom:24px"><div><p class="eyebrow">Available capacities</p><h2 id="ocap-h" style="font-size:clamp(26px,3vw,38px)">Open sets from 5 to 125 kVA</h2></div><p class="lead">Tap a capacity to send a prefilled WhatsApp enquiry. Exact models are confirmed with your quote.</p></div>
{caps_pills("open type")}
</div></section>
{cta_band(mode, "Enquire about an open DG set.")}
'''

def silent_page(mode):
    side = photo("silent-koel", eager=True)
    hero = page_hero("silent", "Silent generators", "Silent DG sets for noise-sensitive locations",
        "Enclosed diesel generators from 5 to 125 kVA for hospitals, hotels, offices, residential areas and events. Noise ratings and specifications are taken from the manufacturer’s datasheet for the exact model quoted.", side,
        ctas=f'<div class="btn-row"><a class="btn btn-or" href="{wa("I am interested in a silent DG set. Please share availability and quotation details.")}" target="_blank" rel="noopener" data-ev="whatsapp">{icon("wa")}Enquire on WhatsApp</a><a class="btn btn-line" href="{L("rental", "rental-form")}">Rental enquiry form</a></div>')
    return hero + f'''
<section class="sec" aria-labelledby="se-h"><div class="wrap"><div class="g2">
<div class="tcard" style="background:var(--paper);border-color:var(--paper)"><div class="art" style="background:#fff">{SILENT_SVG}</div><p class="small muted">Illustration of a typical acoustic enclosure: louvred air inlets and outlets, access doors, control window and exhaust. Actual design varies by model.</p></div>
<div>{head_section("Acoustic enclosures", "How a silent set is built.", tag="h2", hid="se-h").replace('class="sec-head"', 'class="sec-head" style="grid-template-columns:1fr;margin-bottom:24px"')}
<div class="prose"><p>A silent DG set places the engine and alternator inside a steel enclosure lined with sound-absorbing material. Baffled louvres let cooling air in and out, an exhaust silencer reduces engine noise, and lockable doors give service access.</p>
<p>The enclosure also protects the generator from rain and dust and keeps people away from moving and hot parts, which is why silent sets are often preferred outdoors and in public spaces.</p>
<p>Actual noise depends on the model, load, distance and surroundings. We quote the manufacturer’s tested noise rating and test distance for the specific unit, never a generic figure.</p></div></div>
</div></div></section>

<section class="sec paper" aria-labelledby="sa-h"><div class="wrap">
{head_section("Applications", "Built for places with people nearby.", "Local rules and the site layout still matter. We look at placement, exhaust direction and access before installation.", hid="sa-h")}
<div class="g4">
<div class="box"><span class="n">01</span><h3>Hospitals &amp; clinics</h3><p>Backup for wards, theatres and diagnostics where noise and reliability both matter.</p></div>
<div class="box"><span class="n">02</span><h3>Hotels &amp; restaurants</h3><p>Power for guest areas, kitchens and lifts without disturbing guests.</p></div>
<div class="box"><span class="n">03</span><h3>Offices, IT &amp; residential</h3><p>Building backup close to occupied floors and neighbouring properties.</p></div>
<div class="box"><span class="n">04</span><h3>Events &amp; venues</h3><p>Short-term hire for weddings, exhibitions and functions near guests.</p></div>
</div></div></section>

<section class="sec" aria-labelledby="ss-h"><div class="wrap"><div class="g2">
<div>{head_section("Verified specifications", "Specifications you can rely on.", tag="h2", hid="ss-h").replace('class="sec-head"', 'class="sec-head" style="grid-template-columns:1fr;margin-bottom:24px"')}
<p class="lead">Every quotation for a silent DG set is accompanied by the manufacturer’s technical data for that model. These are the fields we share, so you can compare options properly.</p>
<div class="btn-row" style="margin-top:28px"><a class="btn btn-ink" href="{L("sales", "sales-form")}">Request a quotation with datasheet</a></div><div style="margin-top:28px">{photo("panel-brand", "wide")}</div></div>
{spec_table("Specification fields shared with each silent DG set quotation")}
</div></div></section>

<section class="sec-tight paper" aria-labelledby="scap-h"><div class="wrap">
<div class="sec-head" style="margin-bottom:24px"><div><p class="eyebrow">Available capacities</p><h2 id="scap-h" style="font-size:clamp(26px,3vw,38px)">Silent sets from 5 to 125 kVA</h2></div><p class="lead">Tap a capacity to send a prefilled WhatsApp enquiry.</p></div>
{caps_pills("silent")}
</div></section>
{cta_band(mode, "Enquire about a silent generator.")}
'''
