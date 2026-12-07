# Bharath Engineering — website

`site/` is the finished static website. Upload its contents to any static host (Netlify, Cloudflare Pages, Vercel, cPanel `public_html`). No server or database is needed.

`source/` is the generator that produced it. Edit content in `pages_a.py` / `pages_b.py`, business details in `lib.py`, styles in `site.css`, then run `python3 build.py`.

## Before launch (must do)
1. **Domain**: set to `https://bharatheng.com` (`SITE_URL` in `source/lib.py`). It feeds canonicals, sitemap, robots.txt, Open Graph and JSON-LD; rebuild after any change.
2. **Photos**: the site now uses the licensed photo pack supplied by Bharath Engineering, converted to WebP and self-hosted in `site/assets/img/` (sources in `source/img/`). Keep the licence records for every image. Scene photos are captioned “Representative image” and product cut-outs “Example unit”, because they are not Bharath Engineering’s own equipment or projects. Team, About, client-logo, testimonial and case-study slots remain placeholders until your own photos and permissions are ready. To swap an image, replace the file in `source/img/` with the same name (or edit `IMAGES` in `lib.py`) and rebuild.
3. **Confirm with owner**: working days for 7 AM–9 PM, PIN code, logo file, client names/testimonials (written permission), About timeline, team photos (consent).
4. **Forms**: they work now by handing the enquiry to WhatsApp or email with all details prefilled. To also receive submissions directly in the inbox, set `BE.ENDPOINT` in `site/assets/site.js` to a Web3Forms/Formspree endpoint.
5. **Analytics**: Google Analytics 4 (`G-S2C8H5JX8M`, set as `GA_ID` in `source/build.py`) is installed at the top of every page’s `<head>`. Call, WhatsApp and email clicks and form leads are sent as GA4 events (`call_click`, `whatsapp_click`, `email_click`, `generate_lead`); mark `generate_lead` as a key event in GA4.
6. **Search Console**: verify the domain, submit `/sitemap.xml`, validate JSON-LD in the Rich Results Test. Update the Google Business Profile so name, address, phone and hours match the site exactly.

## What is deliberately not on the site
No prices, model numbers, fuel consumption, dB ratings, stock levels, dealership claims, reviews or ratings — none were verified. Product schema is omitted until genuine model data exists. Add them only from manufacturer datasheets and owner approval.

## Images
Most photos are Bharath Engineering branded images supplied by the owner (files `source/img/be-*.webp`). They are captioned “Illustrative image”, because they are generated or staged visuals, not photos of specific completed jobs. Replace them with real site photos over time.

Edits made before use:
- `be-transport-crane` and `be-construction-rental`: the “250 kVA” and “200 kVA” labels were removed, because those ratings are outside the 5–125 kVA range the site lists.
- `be-factory-installation`: cropped to remove a “24x7 Support” sign. The site does not claim 24×7 support.
- `be-office-exterior`: cropped to remove a phone number (+91 95353 82764) that differs from the business number used on the site.
- `be-range-*`: the top banner with “Fuel efficient / Low noise / Continuous operation” badges was cropped off; those are unverified performance claims.

A few product cut-outs from the earlier licensed pack remain on the type cards (`open-dg-set-50-kva`, `silent-dg-set-25/82/100-kva`).
