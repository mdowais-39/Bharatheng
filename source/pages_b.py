from lib import *
from pages_a import rental_compare, cta_band, faq_block, INDUSTRIES, caps_pills, spec_table

def form_section(mode, kind, sid, eyebrow, title, lead, aside_extra=""):
    return f'''<section class="sec paper" id="{sid}" style="scroll-margin-top:80px" aria-labelledby="{sid}-h"><div class="wrap"><div class="g2 form-split">
<div class="sticky-side"><p class="eyebrow">{eyebrow}</p><h2 id="{sid}-h">{title}</h2><p class="lead" style="margin-top:20px">{lead}</p>
<div class="contact-lines" style="border-color:var(--line)">
<a href="tel:{PHONE_E164}" data-ev="call" style="color:var(--ink);border-color:var(--line)"><span style="color:var(--mute)">Call</span><b>{PHONE_DISPLAY}</b></a>
<a href="{wa("Hello Bharath Engineering, I have a generator enquiry.")}" target="_blank" rel="noopener" data-ev="whatsapp" style="color:var(--ink);border-color:var(--line)"><span style="color:var(--mute)">WhatsApp</span><b>{PHONE_DISPLAY}</b></a>
<a href="mailto:{EMAIL}" data-ev="email" style="color:var(--ink);border-color:var(--line)"><span style="color:var(--mute)">Email</span><b>{EMAIL}</b></a></div>{aside_extra}</div>
<div>{form(kind, mode)}</div></div></div></section>'''

# ---------------------------------------------------------------------------
def rental(mode):
    side = f'''<dl class="facts"><div><dt>Short-term</dt><dd>Generator + diesel + operator</dd></div><div><dt>Long-term</dt><dd>Generator; other terms agreed</dd></div><div><dt>Capacities</dt><dd>5 – 125 kVA</dd></div><div><dt>Configurations</dt><dd>Open · Silent</dd></div><div><dt>Coverage</dt><dd>Across Karnataka</dd></div></dl>'''
    hero = page_hero("rental", "Generator rentals", "DG set rental across Karnataka",
        "Hire a diesel generator for a few days with fuel and an operator, or rent one for months on terms that suit how you run your site. Open or silent, 5 to 125 kVA, delivered and connected.", side,
        ctas=f'<div class="btn-row"><a class="btn btn-or" href="#rental-form">Request a rental quote {icon("arrow")}</a><a class="btn btn-line" href="{wa("I am interested in renting a DG set. Please share availability and quotation details.")}" target="_blank" rel="noopener" data-ev="whatsapp">{icon("wa")}WhatsApp us</a></div>')
    steps = [("Share your requirement", "Capacity or connected load, location, dates and whether you need fuel and an operator."),
             ("We recommend a set", "Our team confirms the capacity, open or silent configuration and availability."),
             ("Agree the terms", "Rental period, scope and commercial terms are set out in the quotation."),
             ("Delivery and setup", "Transport, positioning, electrical connection and commissioning at your site."),
             ("Support and return", "Rental support during the hire, then demobilisation at the end of the period.")]
    steps_html = "".join(f'<div class="step"><h3>{t}</h3><p>{d}</p></div>' for t, d in steps)
    return hero + f'''
<section class="sec" aria-labelledby="models-h"><div class="wrap">
{head_section("Two rental models", "Short-term or long-term: the difference is who runs it.", "Both models start with the right generator. What changes is fuel, operation and support.", hid="models-h")}
<div class="split" style="margin-bottom:40px">
<article class="tcard" id="short-term" style="scroll-margin-top:100px;border-top:3px solid var(--or)">{photo("event", "wide")}<p class="eyebrow" style="margin:0">A few days</p><h3>Short-term rental</h3><p>For events, plant shutdowns, short works and urgent backup. Bharath Engineering supplies everything needed to keep power running for the hire period.</p>
<ul class="ticklist"><li>Generator</li><li>Diesel / fuel</li><li>Operator</li><li>Associated rental support</li></ul>
<a class="btn btn-ink" href="#rental-form">Get a short-term quote</a></article>
<article class="tcard" id="long-term" style="scroll-margin-top:100px;border-top:3px solid var(--ink)">{photo("rental-site", "wide")}<p class="eyebrow" style="margin:0">Months or longer</p><h3>Long-term rental</h3><p>For construction projects, interim factory power and buildings awaiting a permanent set. We supply the generator; you choose how it is fuelled and operated.</p>
<ul class="ticklist"><li>Generator supplied by Bharath Engineering</li><li>Diesel arranged as per your preference</li><li>Operator arranged as per your preference</li><li>Other operating arrangements agreed in the contract</li></ul>
<a class="btn btn-ink" href="#rental-form">Get a long-term quote</a></article>
</div>
{rental_compare()}
</div></section>

<section class="sec paper" aria-labelledby="ropt-h"><div class="wrap">
{head_section("Capacity options", "Every rating, open or silent.", "Tap a capacity to start a WhatsApp enquiry for that size. Not sure which you need? Use the estimator or tick “help me choose” on the form.", hid="ropt-h")}
{caps_pills("rental")}
<div class="split" style="margin-top:36px">
<div class="box"><span class="n">OPEN</span><h3>Open DG sets on hire</h3><p>Construction sites, industrial yards and welding work where the generator can be positioned away from people.</p><a class="tlink" href="{L("open")}">Open DG sets</a></div>
<div class="box"><span class="n">SILENT</span><h3>Silent DG sets on hire</h3><p>Events, hospitals, hotels and offices where low noise and a tidy, enclosed unit matter.</p><a class="tlink" href="{L("silent")}">Silent DG sets</a></div>
</div>
<p class="note">Need help sizing? <a href="{L("dgsets", "estimator")}">Try the capacity estimator</a>.</p>
</div></section>

<section class="sec" aria-labelledby="fo-h"><div class="wrap"><div class="g2">
<div><p class="eyebrow">Fuel and operator</p><h2 id="fo-h">Fuel and operator arrangements</h2>
<div class="prose" style="margin-top:24px"><p>On <b>short-term rentals</b>, diesel and a trained operator are supplied by Bharath Engineering as part of the hire, so you can focus on your event or work.</p>
<p>On <b>long-term rentals</b>, you decide. Some customers want a fully supported set; others prefer to buy their own diesel and use their own staff. The arrangement is agreed up front and written into the rental terms.</p></div></div>
<div><p class="eyebrow">Transport and installation</p><h2>Delivered, positioned, connected</h2>
<div class="prose" style="margin-top:24px"><p>We arrange transportation and deployment to your site, position the generator, make the electrical connections and commission the set before handover.</p>
<p>Tell us about site access, the distance to your distribution board and any timing restrictions so we can plan the delivery.</p></div>
<div style="margin-top:28px">{photo("crane", "wide")}</div></div>
</div></div></section>

<section class="sec dark grid-bg" style="position:relative" aria-labelledby="proc-h"><div class="wrap">
{head_section("Rental process", "From enquiry to power in five steps.", hid="proc-h")}
<div class="steps">{steps_html}</div>
</div></section>

{form_section(mode, "rental", "rental-form", "Rental enquiry", "Request a rental quotation.", "The more detail you share, the more precise our quote. Only your name and phone number are required.")}

<section class="sec" aria-labelledby="rfaq-h"><div class="wrap"><div class="faq-wrap">
<div><p class="eyebrow">Rental FAQs</p><h2 id="rfaq-h">Before you hire.</h2></div>
{faq_block([
 ("Is diesel included in the rental?", "On short-term rentals, yes: diesel is supplied by Bharath Engineering. On long-term rentals, diesel is arranged according to your preference and the rental agreement."),
 ("Do you provide an operator?", "An operator is supplied with short-term rentals. For long-term rentals, the operator arrangement is agreed with you."),
 ("Can I rent a silent generator for an event?", "Yes. Silent DG sets are available on short-term hire, delivered and set up before your event."),
 ("What do you need to prepare a quote?", "Capacity or connected load, open or silent preference, site location, start date and expected duration. If you are not sure about capacity, tick “help me choose”."),
 ("Do you deliver outside Doddaballapur?", "Yes. We serve customers across Karnataka. Transport and installation are planned for your site."),
])}
</div></div></section>
'''

# ---------------------------------------------------------------------------
def sales(mode):
    side = f'''<dl class="facts"><div><dt>Condition</dt><dd>New · Used</dd></div><div><dt>Capacities</dt><dd>5 – 125 kVA</dd></div><div><dt>Configurations</dt><dd>Open · Silent</dd></div><div><dt>Applications</dt><dd>Power · Welding</dd></div><div><dt>Brands</dt><dd>Multi-brand</dd></div></dl>'''
    hero = page_hero("sales", "Generator sales", "Diesel generator sales in Karnataka",
        "New and used DG sets from 5 to 125 kVA across leading brands, in open or silent configuration. We help you choose the right capacity and handle delivery, installation and commissioning.", side,
        ctas=f'<div class="btn-row"><a class="btn btn-or" href="#sales-form">Request a sales quote {icon("arrow")}</a><a class="btn btn-line" href="{wa("I am interested in buying a DG set. Please share options and quotation details.")}" target="_blank" rel="noopener" data-ev="whatsapp">{icon("wa")}WhatsApp us</a></div>')
    steps = [("Requirement", "Load, application, site and whether you prefer new or used."),
             ("Recommendation", "Capacity, configuration and brand options with model datasheets."),
             ("Quotation", "Price, availability, warranty terms and scope of supply in writing."),
             ("Delivery & installation", "Transport, positioning, electrical connection and commissioning."),
             ("After-sales care", "AMC, scheduled servicing, repairs and spare parts when you need them.")]
    steps_html = "".join(f'<div class="step"><h3>{t}</h3><p>{d}</p></div>' for t, d in steps)
    return hero + f'''
<section class="sec" aria-labelledby="nu-h"><div class="wrap">
{head_section("New or used", "Two ways to own a generator.", hid="nu-h")}
<div class="split">
<article class="tcard" style="border-top:3px solid var(--or)">{photo("factory", "wide")}<p class="eyebrow" style="margin:0">New</p><h3>New generators</h3><p>Factory-new DG sets for permanent installations. We confirm model, warranty and delivery timeline with the quotation and share the manufacturer’s datasheet.</p>
<ul class="ticklist"><li>Model and specifications from the manufacturer</li><li>Warranty as per manufacturer terms for the model</li><li>Open or silent configuration</li></ul></article>
<article class="tcard" style="border-top:3px solid var(--ink)">{photo("open-50", "wide")}<p class="eyebrow" style="margin:0">Used</p><h3>Used generators</h3><p>Pre-owned DG sets for budget-conscious buyers, standby duty or secondary sites. We disclose what we know about each unit before you buy.</p>
<ul class="ticklist"><li>Age and running hours, where known</li><li>Condition, inspection and service history</li><li>Accessories and any warranty offered for that unit</li></ul></article>
</div></div></section>

<section class="sec paper" aria-labelledby="scaps-h"><div class="wrap">
{head_section("Available capacities", "From 5 kVA to 125 kVA.", "Stock changes. Tap a capacity to ask what is currently available new or used.", hid="scaps-h")}
{caps_pills("")}
<p class="note">Want a first estimate of the size you need? <a href="{L("dgsets", "estimator")}">Use the capacity estimator</a>.</p>
</div></section>

<section class="sec" aria-labelledby="bc-h"><div class="wrap"><div class="g2">
<div>{head_section("Brands and configurations", "Choose the make, then the housing.", tag="h2", hid="bc-h").replace('class="sec-head"', 'class="sec-head" style="grid-template-columns:1fr;margin-bottom:24px"')}
<div class="brands" style="grid-template-columns:repeat(2,minmax(0,1fr))">{"".join(f'<div class="brand" style="padding:20px 12px;font-size:16px">{b}</div>' for b in BRANDS)}<div class="brand more" style="padding:20px 12px">+ other major brands</div></div>
<p class="note">Brand names describe equipment we handle and do not indicate an authorised dealership.</p></div>
<div><p class="eyebrow">Technical specifications</p><h3 style="margin-bottom:16px">What comes with every quotation</h3>{spec_table("Specification fields shared with each sales quotation")}
<p class="note">Configurations: <a href="{L("open")}">open DG sets</a>, <a href="{L("silent")}">silent DG sets</a> and <a href="{L("dgsets", "welding")}">welding generators</a>.</p></div>
</div></div></section>

<section class="sec dark grid-bg" style="position:relative" aria-labelledby="pp-h"><div class="wrap">
{head_section("Purchase process", "How buying works.", hid="pp-h")}
<div class="steps">{steps_html}</div>
</div></section>

{form_section(mode, "sales", "sales-form", "Sales enquiry", "Request a sales quotation.", "Tell us what you need and we will come back with options, datasheets and pricing. Only your name and phone number are required.")}
'''

# ---------------------------------------------------------------------------
def amc(mode):
    side = f'''<dl class="facts"><div><dt>Contracts</dt><dd>Annual · Customised</dd></div><div><dt>Service</dt><dd>Preventive · Scheduled</dd></div><div><dt>Support</dt><dd>Repairs · Breakdown</dd></div><div><dt>Brands</dt><dd>Multi-brand</dd></div><div><dt>Parts</dt><dd>Spare parts supply</dd></div></dl>'''
    hero = page_hero("amc", "AMC &amp; services", "DG set AMC, maintenance and repair",
        "Keep your generator ready for the day you need it. Annual and customised maintenance contracts, scheduled servicing, inspections, repairs, breakdown support and spare parts for all major brands.", side,
        ctas=f'<div class="btn-row"><a class="btn btn-or" href="#amc-form">Request service {icon("arrow")}</a><a class="btn btn-line" href="{wa("My generator needs service / repair. Please contact me.")}" target="_blank" rel="noopener" data-ev="whatsapp">{icon("wa")}Breakdown? WhatsApp us</a></div>')
    services = [
     ("amc-annual", "Annual maintenance contracts", "A year-long contract covering scheduled maintenance visits for your generator, with the scope and visit frequency agreed in writing."),
     ("amc-custom", "Customised contracts", "Contracts built around your running hours, number of sets, site and budget, for single units or multiple sites."),
     ("preventive", "Preventive maintenance", "Planned checks and servicing to catch wear before it becomes a breakdown."),
     ("scheduled", "Scheduled servicing", "Servicing at intervals based on the model, running hours and site conditions."),
     ("inspection", "Generator inspections", "Condition checks on engines, alternators, panels and accessories, with findings explained."),
     ("repairs", "Repairs", "Diagnosis and repair of mechanical and electrical faults on generators of all major brands."),
     ("breakdown", "Breakdown support", "Help when a generator fails. Call or WhatsApp with the make, capacity and the problem."),
     ("parts", "Spare parts", "Supply of spare parts for the generators we service, sourced to suit the make and model."),
     ("multi", "Multi-brand service", "Kirloskar, Cummins, Mahindra, Ashok Leyland, Caterpillar, Asher, Perkins and other major brands."),
     ("install", "Installation & commissioning", "Positioning, setup and commissioning of new and existing generators."),
     ("electrical", "Electrical connections", "Connection of the generator to your distribution system as part of installation."),
     ("transport", "Transport & technical help", "Transportation, deployment and technical assistance for generator projects."),
    ]
    svc_html = "".join(f'<div class="box" id="{sid}" style="scroll-margin-top:100px"><span class="n">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></div>' for i, (sid, t, d) in enumerate(services))
    return hero + f'''
<section class="sec" aria-labelledby="svc-h"><div class="wrap">
{head_section("Service scope", "Everything a generator needs after it is installed.", "What is included in each visit or contract is set out in your quotation, including any separately chargeable parts, consumables or visits.", hid="svc-h")}
<div class="g4" style="grid-template-columns:repeat(auto-fit,minmax(min(260px,100%),1fr))">{svc_html}</div>
</div></section>

<section class="sec paper" aria-labelledby="ac-h"><div class="wrap"><div class="g2">
<div><p class="eyebrow">Annual vs customised</p><h2 id="ac-h">Choose the contract that fits how you run.</h2>
<p class="lead" style="margin-top:20px">Standby generators that rarely run and prime-power sets that run every day need different care. We agree the contract around your actual use.</p><div style="margin-top:28px">{photo("tech-panel", "wide")}</div></div>
<div class="tbl"><table><caption class="sr-only">Annual versus customised maintenance contracts</caption>
<thead><tr><th scope="col"><span class="mono">Contract</span>Aspect</th><th scope="col"><span class="mono">Standard</span>Annual AMC</th><th scope="col"><span class="mono">Flexible</span>Customised</th></tr></thead>
<tbody><tr><th scope="row">Term</th><td>12 months</td><td>As agreed</td></tr>
<tr><th scope="row">Visits</th><td>Scheduled through the year</td><td>Based on running hours and site</td></tr>
<tr><th scope="row">Units</th><td>One or more sets</td><td>Fleets, multiple sites, mixed brands</td></tr>
<tr><th scope="row">Scope</th><td colspan="2">Inclusions, exclusions and visit frequency are written into each contract.</td></tr></tbody></table></div>
</div></div></section>

<section class="sec" id="repairs" style="scroll-margin-top:80px" aria-labelledby="rep-h"><div class="wrap"><div class="g2">
<div><p class="eyebrow">Repairs &amp; breakdown</p><h2 id="rep-h">Generator down?</h2>
<p class="lead" style="margin-top:20px">Call or WhatsApp with the brand, capacity, site location and what happened. Photos of the control panel or any error display help our technicians prepare.</p>
<div class="btn-row" style="margin-top:28px"><a class="btn btn-or" href="tel:{PHONE_E164}" data-ev="call">{icon("phone")}Call {PHONE_DISPLAY}</a><a class="btn btn-wa" href="{wa("Breakdown: my generator needs urgent attention. Brand: , Capacity: kVA, Location: ")}" target="_blank" rel="noopener" data-ev="whatsapp">{icon("wa")}WhatsApp</a></div></div>
{photo("tech-service")}
</div></div></section>

{form_section(mode, "amc", "amc-form", "AMC / service enquiry", "Request AMC or service.", "Model, running hours and last service date are optional but help us plan the visit. Choose “Emergency” if your generator is down.")}
'''

# ---------------------------------------------------------------------------
def industries(mode):
    details = {
     "manufacturing": ("Production continuity, compressors, utilities and process loads.", "Rental to bridge a gap, purchase for permanent backup, AMC to keep standby sets ready."),
     "construction": ("Temporary site power for equipment, lighting, labour camps and site offices.", "Short- or long-term rental, open sets for site work, transport and redeployment."),
     "infrastructure": ("Remote work fronts and project camps ahead of grid connection.", "Long-term rental on agreed fuel and operator terms, with servicing during the project."),
     "healthcare": ("Backup for critical and non-critical loads in occupied buildings.", "Silent DG sets, scheduled maintenance and inspections planned with your facility team."),
     "it": ("Standby power aligned to UPS systems and the facility’s load profile.", "Technical discussion of your load, silent sets and scheduled servicing."),
     "hospitality": ("Guest areas, kitchens, lifts and pumps, close to guests.", "Silent sets for purchase or rental, plus AMC timed around operations."),
     "commercial": ("Common areas, lifts, pumps and tenant loads.", "Capacity selection, silent sets, installation and maintenance contracts."),
     "events": ("Lighting, sound, catering and stages for a fixed number of days.", "Short-term hire with diesel and operator, delivered and set up before the event."),
     "education": ("Labs, hostels, admin blocks and exam periods.", "Purchase or rental, with AMC for existing campus generators."),
     "government": ("Project power and backup for public works and facilities.", "Supply, rental and servicing as per the tender or work-order requirements."),
     "agriculture": ("Pumps, cold storage, processing and farm machinery.", "Open sets for well-ventilated sites, rental for seasonal needs, servicing."),
     "business": ("Shops, showrooms, workshops and offices.", "Small-capacity sets from 5 kVA, to rent or buy, with servicing."),
    }
    rows = "".join(f'''<div class="ind-row" id="{k}"><div><span class="n">{i+1:02d}</span><h3>{t}</h3></div>
<div><span class="lbl">Typical need</span><p>{details[k][0]}</p><p style="margin-top:10px">{d}</p></div>
<div><span class="lbl">How we help</span><p>{details[k][1]}</p><a class="tlink" href="{wa(f"Hello Bharath Engineering, I need a generator solution for {t.lower()}.")}" target="_blank" rel="noopener" data-ev="whatsapp">Discuss your requirement</a></div></div>''' for i, (k, t, d) in enumerate(INDUSTRIES))
    jump = '<div class="jump">' + "".join(f'<a href="#{k}">{t}</a>' for k, t, _ in INDUSTRIES[:9]) + '</div>'
    hero = page_hero("industries", "Industries", "Generator solutions by industry",
        "Every sector uses a generator differently: a hospital needs quiet, dependable standby; a construction site needs mobile power for months; an event needs a fully supported set for three days.", photo("industrial", eager=True), jump=jump)
    return hero + f'''
<section class="sec" aria-labelledby="ind-h"><div class="wrap">
<h2 id="ind-h" class="sr-only">Industries we serve</h2>
<div>{rows}</div>
<div class="callout" style="margin-top:36px">{icon("info")}<p><b>Industry pages will grow with real projects.</b> Dedicated pages for individual sectors will be added as approved case studies and photographs become available.</p></div>
</div></section>
{cta_band(mode, "Tell us about your site.")}
'''

# ---------------------------------------------------------------------------
def projects(mode):
    kinds = [("Installations", "New and used generators installed, connected and commissioned."),
             ("Rental deployments", "Short- and long-term hire for sites, plants and events."),
             ("Maintenance projects", "AMC and scheduled servicing for single sets and fleets."),
             ("Servicing & repairs", "Breakdown support, repairs and multi-brand servicing.")]
    kinds_html = "".join(f'<div class="box"><span class="n">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(kinds))
    def case(n, art):
        return f'''<article class="case">{ph(f"Case study {n} photo (owner to supply)", art, True, "wide")}
<div class="case-body"><span class="ph-badge">Awaiting approval</span><h3>Case study {n}: [project title]</h3>
<dl><dt>Industry</dt><dd>[Industry]</dd><dt>Location</dt><dd>[Broad location, with permission]</dd><dt>Requirement</dt><dd>[What the customer needed]</dd><dt>Generator</dt><dd>[Capacity · open / silent]</dd><dt>Services</dt><dd>[Rental / sale / installation / AMC]</dd></dl></div></article>'''
    hero = page_hero("projects", "Projects", "Generator projects across Karnataka",
        "Installations, rental deployments, maintenance and servicing work by Bharath Engineering. Projects are published with each customer’s permission.", photo("fleet", eager=True))
    return hero + f'''
<section class="sec" aria-labelledby="pk-h"><div class="wrap">
{head_section("Type of work", "What our projects involve.", hid="pk-h")}
<div class="g4">{kinds_html}</div>
</div></section>

<section class="sec paper" aria-labelledby="cs-h"><div class="wrap">
{head_section("Case studies", "Real projects, with permission.", "Each case study records the industry, broad location, requirement, generator capacity and type, services provided and photographs. These templates are ready for approved projects.", hid="cs-h")}
<div class="g3">{case(1, "silent")}{case(2, "open")}{case(3, "silent")}</div>
</div></section>

<section class="sec" aria-labelledby="pg-h"><div class="wrap">
{head_section("Typical work", "The kind of work we do.", "Representative images. Bharath Engineering project photos will be added here with customer approval.", hid="pg-h")}
<div class="gallery">
{photo("rental-site")}
{photo("event")}
{photo("tech-service")}
{photo("truck-crane")}
{photo("tech-panel")}
</div></div></section>
{cta_band(mode, "Planning a project?")}
'''

# ---------------------------------------------------------------------------
def about(mode):
    hero = page_hero("about", "About us", "Twenty years of keeping Karnataka powered",
        "Bharath Engineering is a diesel generator rental, sales and service business based in Doddaballapur. For 20 years we have helped factories, contractors, institutions and businesses get reliable power, and keep it.",
        photo("office", eager=True))
    caps = [("Rentals", "Short- and long-term DG set hire, 5 to 125 kVA, open or silent."),
            ("Sales", "New and used generators across major brands."),
            ("Maintenance", "Annual and customised AMC, scheduled and preventive servicing."),
            ("Repairs & parts", "Breakdown support, multi-brand repairs and spare parts."),
            ("Installation", "Transport, deployment, electrical connections and commissioning."),
            ("Technical help", "Capacity guidance and technical assistance for your site.")]
    caps_html = "".join(f'<div class="box"><span class="n">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(caps))
    return hero + f'''
<section class="sec-tight" aria-label="Key facts"><div class="wrap"><div class="stats">
<div class="stat"><b>20</b><span>Years of experience</span></div>
<div class="stat"><b>1,000<em>+</em></b><span>Customers and projects</span></div>
<div class="stat"><b>14</b><span>Generator capacities</span></div>
<div class="stat"><b>7<em>+</em></b><span>Major brands handled</span></div>
</div></div></section>

<section class="sec" aria-labelledby="story-h"><div class="wrap"><div class="g2">
<div><p class="eyebrow">Our story</p><h2 id="story-h">Built on two decades of generator work.</h2></div>
<div class="prose"><p>Bharath Engineering rents, sells and maintains diesel generators, so customers can work with one team for the whole life of a set. Over 20 years we have served more than 1,000 customers and projects.</p>
<p>From our base on Main Road, Doddaballapur, we supply and support generators for industrial, commercial and project requirements across Karnataka, from 5 kVA sets for small businesses to 125 kVA units for factories and large sites.</p>
<p class="callout" style="display:block"><b>Timeline placeholder:</b> founding year, key milestones and growth of the fleet and service team, to be supplied by the owner.</p></div>
</div></div></section>

<section class="sec paper" aria-labelledby="cap-h"><div class="wrap">
{head_section("Capabilities", "What we do, in one place.", hid="cap-h")}
<div class="g3">{caps_html}</div>
</div></section>

<section class="sec" aria-labelledby="team-h"><div class="wrap">
{head_section("Team &amp; facilities", "The people and place behind the power.", "Our technicians and operators handle delivery, installation, servicing and repairs. Photos are published with each team member’s consent.", hid="team-h")}
<div class="g4">
{ph("Owner / founder portrait", light=True, extra="tall")}
{ph("Service technicians at work", light=True, extra="tall")}
{photo("workshop", "tall")}
{photo("office", "tall")}
</div></div></section>

<section class="sec dark grid-bg" style="position:relative" aria-labelledby="phil-h"><div class="wrap"><div class="g2">
<div><p class="eyebrow">How we work</p><h2 id="phil-h">Right-sized, clearly agreed, properly maintained.</h2></div>
<ul class="ticklist">
<li>We size generators to the actual load, not to the biggest set available.</li>
<li>We put rental, sales and service terms in writing, so everyone knows who supplies what.</li>
<li>We publish specifications from manufacturers’ datasheets, not guesswork.</li>
<li>We service all major generator brands, not just one.</li>
</ul></div></div></section>

<section class="sec" aria-labelledby="ai-h"><div class="wrap">
{head_section("Experience across industries", "Sectors we support.", hid="ai-h")}
<div class="pill-list">{"".join(f'<a href="{L("industries", k)}">{t}</a>' for k, t, _ in INDUSTRIES)}</div>
</div></section>
{cta_band(mode, "Work with Bharath Engineering.")}
'''

# ---------------------------------------------------------------------------
def contact(mode):
    hero = page_hero("contact", "Contact", "Contact Bharath Engineering",
        "Call, WhatsApp, email or visit us in Doddaballapur. For a quotation, use the form below and we will respond with availability and pricing.",
        f'''<div class="btn-row"><a class="btn btn-or" href="tel:{PHONE_E164}" data-ev="call">{icon("phone")}Call {PHONE_DISPLAY}</a><a class="btn btn-wa" href="{wa("Hello Bharath Engineering, I have a generator enquiry.")}" target="_blank" rel="noopener" data-ev="whatsapp">{icon("wa")}WhatsApp</a></div>''')
    return hero + f'''
<section class="sec" aria-labelledby="nap-h"><div class="wrap"><div class="g2">
<div><h2 id="nap-h" style="font-size:clamp(26px,3vw,38px);margin-bottom:28px">Reach us</h2>
<div class="nap">
<a href="tel:{PHONE_E164}" data-ev="call"><span>Phone</span><b>{PHONE_DISPLAY}</b></a>
<a href="{wa("Hello Bharath Engineering, I have a generator enquiry.")}" target="_blank" rel="noopener" data-ev="whatsapp"><span>WhatsApp</span><b>{PHONE_DISPLAY}</b></a>
<a href="mailto:{EMAIL}" data-ev="email"><span>Email</span><b>{EMAIL}</b></a>
<a href="{MAPS_LINK}" target="_blank" rel="noopener"><span>Address</span><b>{NAME}<br>{STREET},<br>{CITY}, {REGION}, India</b></a>
<div><span>Hours</span><b>{HOURS}</b></div>
<div><span>Coverage</span><b>Customers across Karnataka, served from our Doddaballapur base</b></div>
</div></div>
{map_block(mode)}
</div></div></section>

<section class="sec paper" id="quote" style="scroll-margin-top:80px" aria-labelledby="quote-h"><div class="wrap"><div class="g2 form-split">
<div class="sticky-side"><p class="eyebrow">Request a quotation</p><h2 id="quote-h">Tell us what you need.</h2><p class="lead" style="margin-top:20px">Choose “Request a quotation” or the service you need. For detailed requirements, use the dedicated forms:</p>
<ul class="ticklist" style="margin-top:20px"><li><a href="{L("rental", "rental-form")}">Rental enquiry form</a></li><li><a href="{L("sales", "sales-form")}">Sales enquiry form</a></li><li><a href="{L("amc", "amc-form")}">AMC / service enquiry form</a></li></ul></div>
<div>{form("contact", mode)}</div></div></div></section>
'''
