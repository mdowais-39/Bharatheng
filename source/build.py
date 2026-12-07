import json, os, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import pages_a, pages_b

HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, "..", "site")
CANVAS = os.path.join(HERE, "..", "canvas", "project")
BUILD_DATE = "2026-12-07"
GA_ID = "G-S2C8H5JX8M"  # Google Analytics 4 measurement ID

RENDER = {"home": pages_a.home, "dgsets": pages_a.dgsets, "open": pages_a.open_page, "silent": pages_a.silent_page,
          "rental": pages_b.rental, "sales": pages_b.sales, "amc": pages_b.amc, "industries": pages_b.industries,
          "projects": pages_b.projects, "about": pages_b.about, "contact": pages_b.contact}

CSS = open(os.path.join(HERE, "site.css")).read()

SHARED_JS = r"""
var BE = {
  WA: "%WA%", EMAIL: "%EMAIL%",
  LABELS: %LABELS%, TITLES: %TITLES%,
  CAPS: [5,7.5,10,15,20,25,30,40,50,63,82,82.5,100,125],
  compose: function (kind, form) {
    var fd = new FormData(form), lines = [BE.TITLES[kind] + " (via website)"];
    fd.forEach(function (v, k) { v = String(v).trim(); if (v) lines.push((BE.LABELS[k] || k) + ": " + v); });
    return lines.join("\n");
  },
  links: function (kind, text) {
    return { wa: "https://wa.me/" + BE.WA + "?text=" + encodeURIComponent(text),
             mail: "mailto:" + BE.EMAIL + "?subject=" + encodeURIComponent(BE.TITLES[kind] + " – Bharath Engineering") + "&body=" + encodeURIComponent(text) };
  },
  estimate: function (kw, pf) {
    kw = parseFloat(kw); pf = parseFloat(pf) || 0.8;
    if (!(kw > 0)) return { kva: "–", msg: "Enter your total running load in kW to see an indicative capacity.", wa: "https://wa.me/" + BE.WA + "?text=" + encodeURIComponent("I need help choosing a DG set capacity.") };
    var need = kw / pf * 1.2, pick = null;
    for (var i = 0; i < BE.CAPS.length; i++) { if (BE.CAPS[i] >= need) { pick = BE.CAPS[i]; break; } }
    var base = (kw / pf).toFixed(1);
    if (pick === null) return { kva: "125+", msg: "About " + base + " kVA running load, " + need.toFixed(0) + " kVA with headroom. That is above our largest listed rating, so please talk to our team.", wa: "https://wa.me/" + BE.WA + "?text=" + encodeURIComponent("My load is about " + kw + " kW. I need help choosing generator capacity above 125 kVA.") };
    return { kva: String(pick), msg: "About " + base + " kVA running load, " + need.toFixed(1) + " kVA with 20% headroom. The nearest listed rating is " + pick + " kVA.",
             wa: "https://wa.me/" + BE.WA + "?text=" + encodeURIComponent("My running load is about " + kw + " kW (PF " + pf + "). The website estimator suggested " + pick + " kVA. Please confirm the right DG set and share a quotation.") };
  }
};
"""
SHARED_JS = (SHARED_JS.replace("%WA%", WA_NUM).replace("%EMAIL%", EMAIL)
             .replace("%LABELS%", json.dumps(LABELS, ensure_ascii=False)).replace("%TITLES%", json.dumps(TITLES, ensure_ascii=False)))

STATIC_JS = SHARED_JS + r"""
/* Optional: set to a form-to-email endpoint (e.g. Web3Forms/Formspree URL) to also receive
   submissions directly. Left empty, forms hand off to WhatsApp or email with details prefilled. */
BE.ENDPOINT = "";
function beTrack(name, params) { if (typeof window.gtag === "function") window.gtag("event", name, params || {}); }
document.addEventListener("DOMContentLoaded", function () {
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
  document.querySelectorAll("form[data-form]").forEach(function (f) {
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!f.reportValidity()) return;
      var kind = f.getAttribute("data-form"), text = BE.compose(kind, f), l = BE.links(kind, text);
      var s = f.querySelector(".success");
      s.querySelector("[data-wa]").href = l.wa;
      s.querySelector("[data-mail]").href = l.mail;
      s.hidden = false; s.focus();
      beTrack("generate_lead", { form: kind });
      if (BE.ENDPOINT) {
        var data = {}; new FormData(f).forEach(function (v, k) { data[k] = v; });
        data.subject = BE.TITLES[kind];
        fetch(BE.ENDPOINT, { method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(data) })
          .then(function (r) { if (r.ok) { s.querySelector("[data-s-title]").textContent = "Thank you – we have received your enquiry";
            s.querySelector("[data-s-text]").textContent = "Our team will contact you shortly. For urgent requirements, you can also message or call us now."; } })
          .catch(function () {});
      }
    });
  });
  var kw = document.getElementById("est-kw"), pf = document.getElementById("est-pf");
  if (kw && pf) {
    var upd = function () { var r = BE.estimate(kw.value, pf.value);
      document.getElementById("est-kva").textContent = r.kva; document.getElementById("est-msg").textContent = r.msg; document.getElementById("est-wa").href = r.wa; };
    kw.addEventListener("input", upd); pf.addEventListener("change", upd);
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("[data-ev]"); if (a) beTrack(a.getAttribute("data-ev") + "_click", { link_url: a.href });
  });
  var m = document.querySelector(".mnav");
  if (m) m.querySelectorAll("a").forEach(function (a) { a.addEventListener("click", function () { m.removeAttribute("open"); }); });
});
"""

DC_LOGIC = r"""
class Component extends DCLogic {
  be() {
    if (this._be) return this._be;
    %SHARED%
    this._be = BE; return BE;
  }
  renderVals() {
    const BE = this.be();
    const s = this.state || {};
    const kinds = ["rental", "sales", "amc", "contact", "quick"];
    const submit = {}, sent = {}, wa = {}, mail = {};
    kinds.forEach((k) => {
      sent[k] = !!(s.sent && s.sent[k]);
      wa[k] = (s.wa && s.wa[k]) || ("https://wa.me/" + BE.WA);
      mail[k] = (s.mail && s.mail[k]) || ("mailto:" + BE.EMAIL);
      submit[k] = (e) => {
        const f = e.currentTarget.closest("form");
        if (!f || !f.reportValidity()) return;
        const l = BE.links(k, BE.compose(k, f));
        this.setState({ sent: Object.assign({}, s.sent, { [k]: true }), wa: Object.assign({}, s.wa, { [k]: l.wa }), mail: Object.assign({}, s.mail, { [k]: l.mail }) });
      };
    });
    const kw = s.kw == null ? "" : s.kw, pf = s.pf || "0.8";
    const r = BE.estimate(kw, pf);
    const est = { kw: kw, pf: pf, kva: r.kva, msg: r.msg, wa: r.wa,
      onKw: (e) => this.setState({ kw: e.target.value }), onPf: (e) => this.setState({ pf: e.target.value }) };
    return { submit, sent, wa, mail, est };
  }
}
""".replace("%SHARED%", SHARED_JS.replace("var BE =", "const BE ="))

def static_page(key, body):
    url, _, _, title, desc, _, _ = PAGES[key]
    canon = SITE_URL + url
    return f'''<!doctype html>
<html lang="en-IN">
<head>
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());

  gtag('config', '{GA_ID}');
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index, follow">
<meta name="theme-color" content="#0F2438">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:locale" content="en_IN">
<meta property="og:image" content="{SITE_URL}/assets/img/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.png" type="image/png" sizes="64x64">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="/assets/site.css">
<script defer src="/assets/site.js"></script>
<script type="application/ld+json">
{jsonld(key)}
</script>
</head>
<body>
<div class="site">
{body}
</div>
</body>
</html>
'''

def dc_page(key, body, h):
    title = PAGES[key][5] + " – " + NAME
    props = json.dumps({"$preview": {"width": 1440, "height": h}})
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="{FONTS.replace("&", "&amp;")}">
<style>
{CSS}
</style>
</helmet>
<div class="site">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
{DC_LOGIC}
</script>
</body>
</html>
'''

def body_for(key, mode):
    MODE["m"] = mode
    inner = header(key) + f'<main id="main">{RENDER[key](mode)}</main>' + footer()
    return resolve_links(inner, mode, key)

def build(heights=None):
    heights = heights or {}
    if os.path.exists(DIST):
        for n in os.listdir(DIST):
            p = os.path.join(DIST, n)
            if n == "assets": continue
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    os.makedirs(os.path.join(DIST, "assets"), exist_ok=True)
    open(os.path.join(DIST, "assets", "site.css"), "w").write(CSS)
    open(os.path.join(DIST, "assets", "site.js"), "w").write(STATIC_JS)
    imgd = os.path.join(DIST, "assets", "img")
    if os.path.exists(imgd): shutil.rmtree(imgd)
    shutil.copytree(os.path.join(HERE, "img"), imgd, ignore=shutil.ignore_patterns("*.json"))
    for f, dst in [("favicon-64.png", "favicon.png"), ("apple-touch-icon.png", "apple-touch-icon.png"), ("logo-512.png", "assets/img/logo-512.png"), ("og-image.jpg", "assets/img/og-image.jpg")]:
        shutil.copy(os.path.join(HERE, "brand", f), os.path.join(DIST, dst))
    for key in PAGES:
        d = os.path.join(DIST, PAGES[key][0].strip("/"))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write(static_page(key, body_for(key, "static")))
    # 404
    nf = header("none_") if False else ""
    body404 = resolve_links(header("home").replace(' aria-current="page"', "") + f'''<main id="main"><section class="phero grid-bg" style="padding:96px 0"><div class="wrap"><p class="eyebrow">Error 404</p><h1>This page is not available.</h1>
<p class="lead">The link may be out of date. Try one of these instead, or call <a href="tel:{PHONE_E164}" style="color:#fff">{PHONE_DISPLAY}</a>.</p>
<div class="btn-row"><a class="btn btn-or" href="{L("home")}">Go to the homepage</a><a class="btn btn-line" href="{L("dgsets")}">DG set catalogue</a><a class="btn btn-line" href="{L("contact")}">Contact us</a></div></div></section></main>''' + footer(), "static", "x")
    p404 = static_page("home", body404).replace(f"<title>{PAGES['home'][3]}</title>", "<title>Page not found | Bharath Engineering</title>").replace('<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex">')
    p404 = re.sub(r'<link rel="canonical"[^>]*>\n', "", p404)
    open(os.path.join(DIST, "404.html"), "w").write(p404)
    # sitemap + robots
    prio = {"home": "1.0", "dgsets": "0.9", "rental": "0.9", "sales": "0.9", "amc": "0.9"}
    urls = "".join(f"  <url><loc>{SITE_URL}{PAGES[k][0]}</loc><lastmod>{BUILD_DATE}</lastmod><priority>{prio.get(k, '0.7')}</priority></url>\n" for k in PAGES)
    open(os.path.join(DIST, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    open(os.path.join(DIST, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    # canvas artboards
    os.makedirs(CANVAS, exist_ok=True)
    for key in PAGES:
        open(os.path.join(CANVAS, PAGES[key][1]), "w").write(dc_page(key, body_for(key, "dc"), heights.get(key, 6000)))

import re
if __name__ == "__main__":
    hp = os.path.join(HERE, "heights.json")
    build(json.load(open(hp)) if os.path.exists(hp) else None)
    print("built")
