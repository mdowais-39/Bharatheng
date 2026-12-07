
var BE = {
  WA: "918722377377", EMAIL: "bharathengdbp@gmail.com",
  LABELS: {"name": "Your name", "phone": "Phone / WhatsApp", "email": "Email", "company": "Company / organisation", "rental_type": "Rental duration type", "capacity": "Required capacity", "config": "Open or silent", "start_date": "Rental start date", "duration": "Expected duration", "location": "Site location", "application": "Application / industry", "fuel_operator": "Fuel & operator", "capacity_help": "Not sure which generator capacity I need? Help me choose.", "notes": "Additional requirements", "condition": "New or used", "brand": "Brand preference", "gen_brand": "Generator brand", "model": "Model", "units": "Number of generators", "service": "Service required", "issue": "Issue description", "urgency": "Urgency", "enquiry": "Enquiry type", "need": "I need to", "message": "Message"}, TITLES: {"rental": "DG set rental enquiry", "sales": "Generator sales enquiry", "amc": "AMC / service enquiry", "contact": "Website enquiry", "quick": "Quick enquiry"},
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
