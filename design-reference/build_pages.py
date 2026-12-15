#!/usr/bin/env python3
"""Write the V1 design-reference pages. Static HTML, no server."""

from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent

NAV = [
    ("commercial", "Commercial", "commercial-projects/"),
    ("signature", "Signature", "exclusive/"),
    ("trade", "Trade", "trade-partner/"),
    ("projects", "Projects", "gallery/"),
    ("about", "About", "about-evolved-floors/"),
    ("contact", "Contact", "contact/"),
]


def rel(depth, path):
    if path.startswith(("http://", "https://", "mailto:", "tel:", "#")):
        return path
    return ("../" * depth) + path


def asset(depth, path):
    return rel(depth, "assets/" + path)


def chrome(depth, current):
    links = []
    for key, label, href in NAV:
        current_attr = ' aria-current="page"' if key == current else ""
        links.append(f'<a href="{rel(depth, href)}"{current_attr}>{label}</a>')
    desktop = "\n".join(links)
    panel = "\n".join(links)
    tender = rel(depth, "commercial-projects/#tender")
    home = rel(depth, "index.html") if depth else "./"
    return f"""
<p class="marker">Design reference V1.0.0. Not the live site. For the WordPress staging build.</p>
<header class="header">
  <div class="bar">
    <a class="logo" href="{home}">
      <span class="logo-mark" aria-hidden="true"><i></i><i></i><i></i></span>
      <span class="logo-word">Evolved Floors</span>
    </a>
    <nav class="nav-desktop" aria-label="Primary">
      {desktop}
      <a class="btn" href="{tender}" data-track="tender_cta_click" data-location="header">Submit a tender</a>
    </nav>
    <button class="menu-btn" id="menu-btn" type="button" aria-expanded="false" aria-controls="nav-panel" aria-label="Open menu">
      <span></span>
    </button>
  </div>
</header>
<div class="nav-panel" id="nav-panel">
  <div class="wrap">
    <nav aria-label="Mobile">
      {panel}
      <a class="btn" href="{tender}" data-track="tender_cta_click" data-location="menu">Submit a tender</a>
    </nav>
  </div>
</div>
"""


def footer(depth):
    def a(href, label, track=""):
        extra = f' data-track="{track}"' if track else ""
        return f'<li><a href="{rel(depth, href)}"{extra}>{label}</a></li>'

    return f"""
<footer class="site">
  <div class="wrap foot">
    <div>
      <h2>Bundall studio</h2>
      <p>3/99 Ashmore Road, Bundall QLD 4217</p>
      <p>The only showroom. Hours on the current site are Mon to Fri 9am to 5pm, Sat 9am to 1pm.</p>
      <p class="verify">Hours to verify before publish.</p>
      <p><a href="tel:1300451132" data-track="phone_click">1300 45 11 32</a></p>
      <p><a href="mailto:showroom@elfloors.com.au" data-track="email_click">showroom@elfloors.com.au</a></p>
    </div>
    <div>
      <h2>Where we work</h2>
      <ul>
        <li>Gold Coast: supply and install</li>
        <li>Brisbane: supply and install</li>
        <li>Northern NSW, including Byron Bay: supply only</li>
      </ul>
    </div>
    <div>
      <h2>Work</h2>
      <ul>
        {a("commercial-projects/", "Commercial pricing")}
        {a("commercial-flooring/", "Office and retail fitouts")}
        {a("projects/gold-coast-office/", "Gold Coast office, 220 m²")}
        {a("gallery/", "Projects")}
      </ul>
    </div>
    <div>
      <h2>House</h2>
      <ul>
        {a("exclusive/", "Signature")}
        {a("trade-partner/", "Trade supply")}
        {a("about-evolved-floors/", "About")}
        {a("contact/", "Contact")}
        {a("privacy-policy/", "Privacy")}
        {a("terms/", "Terms")}
      </ul>
    </div>
  </div>
</footer>
"""


def sticky(depth, show):
    if not show:
        return ""
    tender = rel(depth, "commercial-projects/#tender")
    return f"""
<div class="sticky">
  <a class="btn" href="{tender}" data-track="tender_cta_click" data-location="sticky">Submit a tender</a>
  <a class="btn btn-ghost" href="tel:1300451132" data-track="phone_click">Call</a>
</div>
"""


def schema(crumbs):
    graph = [
        {
            "@type": "Organization",
            "@id": "https://evolvedfloors.com.au/#organization",
            "name": "Evolved Floors",
            "url": "https://evolvedfloors.com.au/",
            "email": "showroom@elfloors.com.au",
            "telephone": "1300 45 11 32",
        },
        {
            "@type": "LocalBusiness",
            "@id": "https://evolvedfloors.com.au/#bundall",
            "name": "Evolved Floors",
            "parentOrganization": {"@id": "https://evolvedfloors.com.au/#organization"},
            "telephone": "1300 45 11 32",
            "email": "showroom@elfloors.com.au",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "3/99 Ashmore Road",
                "addressLocality": "Bundall",
                "addressRegion": "QLD",
                "postalCode": "4217",
                "addressCountry": "AU",
            },
            "areaServed": [
                {"@type": "AdministrativeArea", "name": "Gold Coast"},
                {"@type": "AdministrativeArea", "name": "Brisbane"},
            ],
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": index,
                    "name": name,
                    "item": url,
                }
                for index, (name, url) in enumerate(crumbs, start=1)
            ],
        },
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)


def page(depth, current, title, description, canonical, crumbs, body, has_form=False):
    css = asset(depth, "css/tokens.css")
    site = asset(depth, "css/site.css")
    js = asset(depth, "js/site.js")
    body_class = ' class="has-form"' if has_form else ""
    return f"""<!DOCTYPE html>
<html lang="en-AU">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex, nofollow">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{canonical}">
  <link rel="stylesheet" href="{css}">
  <link rel="stylesheet" href="{site}">
  <script type="application/ld+json">{schema(crumbs)}</script>
</head>
<body data-page="{current}"{body_class}>
  <a class="skip" href="#content">Skip to content</a>
  {chrome(depth, current)}
  <main id="content">
    {body}
  </main>
  {footer(depth)}
  {sticky(depth, not has_form)}
  <script src="{js}"></script>
</body>
</html>
"""


def photo(depth, filename, alt, width, height, caption, klass=""):
    src = asset(depth, "photos/" + filename)
    return f"""<figure class="media {klass}">
  <img src="{src}" alt="{alt}" width="{width}" height="{height}">
  <figcaption>{caption}</figcaption>
</figure>"""


def placeholder(title, caption):
    return f"""<figure class="media">
  <div class="ph" role="img" aria-label="Photograph not on file: {title}">
    <span>Photograph not on file</span>
    <strong>{title}</strong>
  </div>
  <figcaption>{caption}</figcaption>
</figure>"""


OFFICE_CAP = "Office with timber-look plank and furniture still in the room. The same file is published under three names on the commercial flooring page. It is not labelled there as the 220 m² Gold Coast office."
GLASS_CAP = "Vinyl plank beside a glass partition. Published as a Gold Coast commercial installation. Confirm before using it as the 220 m² office."
CORRIDOR_CAP = "Corridor of the same plank, published as Gold Coast commercial flooring. Project name to verify."
ANGLE_CAP = "Plank meeting a glass wall. Published with the other commercial vinyl photographs. Project name to verify."
STAIR_CAP = "Stair meeting the plank floor. Published as a commercial stair detail. A sign in the glass is not legible here and is not named."
GREY_CAP = "Grey plank in a fitout still underway, with site bins in the room. A different floor from the warmer plank photographs. Site to verify."
CARPET_CAP = "Bedroom carpet published as Indooroopilly. The file carries a circular watermark. Builder and development names to verify."
STUDIO_CAP = "Bundall studio at 3/99 Ashmore Road. This is the showroom, not a completed project."


def home(depth):
    d = depth
    return f"""
<section class="section">
  <div class="wrap hero">
    <div class="hero-copy">
      <p class="eyebrow">Gold Coast &amp; Brisbane</p>
      <h1>Commercial flooring, from tender to handover.</h1>
      <p class="lede">We supply and install flooring for office fitouts, retail spaces and multi-residential builds. Send us your plans, finishes and key dates so we can review the scope and price the work.</p>
      <div class="actions">
        <a class="btn" href="{rel(d, "commercial-projects/#tender")}" data-track="tender_cta_click" data-location="hero">Submit a tender</a>
        <a class="btn btn-ghost" href="#projects">Explore projects</a>
      </div>
      <p class="quiet"><a href="{rel(d, "exclusive/")}">Planning a home? Visit our Bundall studio</a></p>
    </div>
    {photo(d, "office-plank-occupied.jpg", "Occupied office with a timber-look plank floor and desks still in place", 960, 1280, OFFICE_CAP, "hero-media")}
  </div>
</section>
<section class="section">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Project evidence</p>
      <h2>Two storeys. One office still open.</h2>
      <p class="lede">The team staged carpet removal, slab preparation and vinyl plank installation across 220 m² while the office remained operational.</p>
      <p class="lede">The published sequence is uplift, then grinding, levelling and vinyl plank.</p>
      <div class="actions"><a class="btn" href="{rel(d, "projects/gold-coast-office/")}">Read the Gold Coast office case study</a></div>
    </div>
    {photo(d, "vinyl-corridor.jpg", "Commercial corridor with light timber-look vinyl plank and glass partitions", 960, 1280, CORRIDOR_CAP)}
  </div>
</section>
<section class="section" id="routes">
  <div class="wrap">
    <p class="eyebrow">Three ways in</p>
    <div class="routes">
      <article class="route route-commercial">
        <p class="eyebrow">Commercial</p>
        <h2>Working to a handover date?</h2>
        <p>Send the site suburb or postcode, the date pricing is due, the installation window, and the finishes schedule. Add plans or a tender link if you have them. A price can start without drawings.</p>
        <p>We review preparation, access and how the floor can be staged before we price the work.</p>
        <div class="actions">
          <a class="btn" href="{rel(d, "commercial-flooring/")}">Office and retail fitouts</a>
          <a class="btn btn-ghost" href="{rel(d, "new-builds/")}">Multi-residential</a>
          <a class="btn btn-ghost" href="{rel(d, "commercial-projects/#tender")}" data-track="tender_cta_click" data-location="routes">Upload a tender</a>
        </div>
      </article>
      <div class="route-side">
        <article class="route">
          <p class="eyebrow">Signature</p>
          <h2>Bring your finishes together.</h2>
          <p>Bring cabinetry, stone and paint samples to Bundall. Compare boards, grain and colour in one place.</p>
          <div class="actions"><a class="btn" href="{rel(d, "exclusive/")}">Request a consultation</a></div>
        </article>
        <article class="route">
          <p class="eyebrow">Trade</p>
          <h2>Already have an installer?</h2>
          <p>Send the product, the quantity and the delivery suburb. Northern NSW is supply only.</p>
          <div class="actions"><a class="btn btn-ghost" href="{rel(d, "trade-partner/")}">Request supply pricing</a></div>
        </article>
      </div>
    </div>
  </div>
</section>
<section class="section" id="projects">
  <div class="wrap">
    <p class="eyebrow">Projects</p>
    <h2>Recent commercial work</h2>
    <div class="cards" style="margin-top:1.5rem">
      <article class="card">
        {photo(d, "vinyl-glass.jpg", "Light timber-look vinyl plank meeting a glazed office wall", 960, 1280, GLASS_CAP)}
        <h3>Gold Coast office, 220 m²</h3>
        <p>Occupied two-storey office. Carpet uplift, grinding, levelling, vinyl plank.</p>
        <p><a href="{rel(d, "projects/gold-coast-office/")}">Read the occupied office case study</a></p>
      </article>
      <article class="card">
        {placeholder("Molendinar fitout", "The current site says project photography is coming soon. This is not a completed-work image.")}
        <h3>Molendinar fitout, 450 m²</h3>
        <p>Laminate in the general areas. Sheet vinyl in wet areas and on stairs. This is a fitout, not the company warehouse. Client name to verify.</p>
        <p><a href="{rel(d, "commercial-projects/#molendinar")}">See the Molendinar scope</a></p>
      </article>
      <article class="card">
        {photo(d, "indooroopilly-carpet.jpg", "Bedroom with wall-to-wall carpet, published as an Indooroopilly home", 2000, 1334, CARPET_CAP)}
        <h3>Indooroopilly, three homes</h3>
        <p>Carpet supply and installation across three homes in Brisbane. Builder credit and lot names to verify.</p>
        <p><a href="{rel(d, "commercial-projects/#indooroopilly")}">See the Indooroopilly scope</a></p>
      </article>
    </div>
  </div>
</section>
<section class="section band">
  <div class="wrap facts">
    <div>
      <h2>Gold Coast and Brisbane for supply and installation.</h2>
      <p class="lede">Northern NSW, including Byron Bay, is supply only. There is no showroom, installation, site measure or studio booking there.</p>
      <p class="lede">One showroom: 3/99 Ashmore Road, Bundall QLD 4217. Call <a href="tel:1300451132" data-track="phone_click">1300 45 11 32</a> or email <a href="mailto:showroom@elfloors.com.au" data-track="email_click">showroom@elfloors.com.au</a>.</p>
      <p class="verify">Showroom hours are still to verify. The warehouse at Molendinar is not a walk-in counter.</p>
    </div>
    <div>
      <div class="actions">
        <a class="btn" href="{rel(d, "commercial-projects/#tender")}" data-track="tender_cta_click" data-location="close">Submit a tender</a>
      </div>
    </div>
  </div>
</section>
"""


FORM = """
<form id="tender-form" class="form-card" action="#tender" method="post" novalidate>
  <p class="sim">Simulated enquiry. Nothing on this form is stored or sent. The live enquiry system is not connected in this reference.</p>
  <p id="form-error" class="error" role="alert" hidden></p>
  <p id="form-status" class="status" role="status" tabindex="-1" hidden></p>
  <div class="fields">
    <div class="field full">
      <label for="plans">Upload plans</label>
      <input id="plans" name="plans" type="file" multiple accept=".pdf,.jpg,.jpeg,.png,.webp,.dwg,.zip" aria-describedby="plans-hint plans-error">
      <p class="hint" id="plans-hint">PDF, JPG, PNG, WEBP, DWG or ZIP. Up to 3 files, 20 MB each. Proposed limits for this reference, still to confirm with the business. A link works instead of a file.</p>
      <p class="error" id="plans-error" hidden></p>
    </div>
    <div class="field full">
      <label for="portal">Or share a tender link <span class="opt">(optional)</span></label>
      <input id="portal" name="portal" type="url" inputmode="url" autocomplete="url" placeholder="https://" aria-describedby="portal-error">
      <p class="error" id="portal-error" hidden></p>
    </div>
    <div class="field">
      <label for="name">Name</label>
      <input id="name" name="name" type="text" autocomplete="name" aria-required="true" aria-describedby="name-error">
      <p class="error" id="name-error" hidden></p>
    </div>
    <div class="field">
      <label for="company">Company <span class="opt">(if you have one)</span></label>
      <input id="company" name="company" type="text" autocomplete="organization">
    </div>
    <div class="field">
      <label for="email">Email</label>
      <input id="email" name="email" type="email" autocomplete="email" inputmode="email" aria-required="true" aria-describedby="email-error">
      <p class="error" id="email-error" hidden></p>
    </div>
    <div class="field">
      <label for="site">Site suburb or postcode</label>
      <input id="site" name="site" type="text" autocomplete="postal-code" inputmode="text" aria-required="true" aria-describedby="site-error supply-note" placeholder="Bundall or 4217">
      <p class="error" id="site-error" hidden></p>
    </div>
    <p class="supply" id="supply-note"></p>
    <div class="field full">
      <label for="project">Project type</label>
      <select id="project" name="project" aria-required="true" aria-describedby="project-error">
        <option value="">Select a project type</option>
        <option value="fitout">Office or retail fitout</option>
        <option value="multi">Multi-residential</option>
        <option value="other">Other commercial</option>
      </select>
      <p class="error" id="project-error" hidden></p>
    </div>
  </div>
  <div class="actions">
    <button class="btn btn-ghost" id="more-btn" type="button" aria-expanded="false" aria-controls="more-fields">Add project details</button>
  </div>
  <div id="more-fields" class="fields" hidden style="margin-top:0.9rem">
    <div class="field">
      <label for="phone">Phone <span class="opt">(optional)</span></label>
      <input id="phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="0412 345 678" aria-describedby="phone-error">
      <p class="error" id="phone-error" hidden></p>
    </div>
    <div class="field">
      <label for="area">Approximate area in m² <span class="opt">(optional)</span></label>
      <input id="area" name="area" type="text" inputmode="decimal">
    </div>
    <div class="field">
      <label for="deadline">Pricing due <span class="opt">(optional)</span></label>
      <input id="deadline" name="deadline" type="text" placeholder="20 January 2027">
    </div>
    <div class="field">
      <label for="window">Installation window <span class="opt">(optional)</span></label>
      <input id="window" name="window" type="text" placeholder="March 2027">
    </div>
    <div class="field full">
      <label for="finishes">Finishes <span class="opt">(optional)</span></label>
      <input id="finishes" name="finishes" type="text">
    </div>
    <div class="field full">
      <label for="notes">Notes <span class="opt">(optional)</span></label>
      <textarea id="notes" name="notes"></textarea>
    </div>
  </div>
  <details class="reviewer">
    <summary>Reference checks for a failed upload or a dropped connection</summary>
    <div class="check"><input id="sim-upload" type="checkbox"><label for="sim-upload">Simulate an upload failure and keep the other fields</label></div>
    <div class="check"><input id="sim-network" type="checkbox"><label for="sim-network">Simulate a failed connection</label></div>
    <div class="check"><input id="sim-slow" type="checkbox"><label for="sim-slow">Simulate a slow connection</label></div>
  </details>
  <div class="actions">
    <button class="btn" id="send-btn" type="submit">Send tender</button>
  </div>
  <p class="hint">If a file fails, email <a href="mailto:showroom@elfloors.com.au" data-track="email_click">showroom@elfloors.com.au</a> or call <a href="tel:1300451132" data-track="phone_click">1300 45 11 32</a>. A failed upload is not treated as received.</p>
  <h2 style="margin-top:1.4rem;font:500 0.78rem/1.2 var(--sans);letter-spacing:0.12em;text-transform:uppercase">Event panel</h2>
  <p class="hint">Diagnostic events stay in this panel. Names, email, phone, filenames, links and notes are not included.</p>
  <pre class="event-log" id="event-log" aria-live="polite">No events yet.</pre>
</form>
"""


def commercial(depth):
    d = depth
    return f"""
<section class="section" id="tender">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Commercial</p>
      <h1>Send your plans for commercial flooring pricing.</h1>
      <p class="lede">Tell us where the site is, when pricing is due and when the floor needs to go down. Include your finishes schedule or tender link and we will review the scope and confirm availability.</p>
      <p class="lede"><a href="mailto:showroom@elfloors.com.au" data-track="email_click">Email the plans to showroom@elfloors.com.au</a></p>
      <p class="quiet">Unusual scope? <a href="tel:1300451132" data-track="phone_click">Call 1300 45 11 32</a>. A tender does not book a studio visit.</p>
    </div>
    {FORM}
  </div>
</section>
<section class="section" id="evidence">
  <div class="wrap">
    <p class="eyebrow">Project evidence</p>
    <h2>Work an estimator can compare.</h2>
    <div class="cards" style="margin-top:1.5rem">
      <article class="card" id="gold-coast-office">
        {photo(d, "office-plank-occupied.jpg", "Occupied office with timber-look plank and desks still in the room", 960, 1280, OFFICE_CAP)}
        <h3>Gold Coast office, 220 m²</h3>
        <p>Occupied building. Uplift, grinding, levelling, vinyl plank.</p>
        <p><a href="{rel(d, "projects/gold-coast-office/")}">Read the full case study</a></p>
      </article>
      <article class="card" id="molendinar">
        {placeholder("Molendinar, 450 m²", "No project photograph is published for this fitout. The current page says photography is coming soon.")}
        <h3>Molendinar commercial fitout, 450 m²</h3>
        <p>Laminate through the general areas. Sheet vinyl in wet areas and on stairs. Distinct from the company warehouse. The client name on the current site is still to verify for permission.</p>
      </article>
      <article class="card" id="indooroopilly">
        {photo(d, "indooroopilly-carpet.jpg", "Carpeted bedroom published as Indooroopilly", 2000, 1334, CARPET_CAP)}
        <h3>Indooroopilly, Brisbane</h3>
        <p>Carpet supplied and installed across three homes. No Brisbane showroom. Builder credit, development names and lot sequence to verify. Send the lot schedule with the brief.</p>
      </article>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap prose-grid">
    <div>
      <p class="eyebrow">Floor types</p>
      <h2>What we price on commercial work.</h2>
    </div>
    <div>
      <ul class="list">
        <li>Vinyl plank for offices, retail and general commercial areas.</li>
        <li>Sheet vinyl for wet areas and stairs, where the Molendinar fitout used it.</li>
        <li>Carpet, including the Indooroopilly houses.</li>
        <li>Laminate, used in the Molendinar general areas.</li>
        <li>Engineered timber where the specification calls for it in reception or similar rooms.</li>
      </ul>
      <p class="lede">Product names and performance claims stay off this page until a current specification is approved.</p>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap prose-grid">
    <div>
      <p class="eyebrow">Preparation and exclusions</p>
      <h2>Preparation is part of the scope.</h2>
    </div>
    <div>
      <p>Uplift, grinding and levelling are priced when the slab needs them. They are not assumed on every tender.</p>
      <p class="lede">Furniture moves, after-hours access, protection of joinery and making good other trades are confirmed in the scope. We do not publish a crew size or a turnaround.</p>
      <p class="lede">Northern NSW is supply only. The Molendinar warehouse is not a collection counter.</p>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Occupied sites</p>
      <h2>Keep part of the building open.</h2>
      <p class="lede">On the Gold Coast office, the floor went down while people were still in the building. Zones, access windows and protection are agreed before work starts.</p>
    </div>
    <div>
      <p class="eyebrow">Phased delivery</p>
      <h2>Call materials forward with the programme.</h2>
      <p class="lede">Multi-residential work can be delivered by stage or by lot. Send the lot schedule, the variations and the handover dates. Availability is confirmed per project, not promised on this page.</p>
      <div class="actions">
        <a class="btn" href="#tender" data-track="tender_cta_click" data-location="close">Send tender</a>
        <a class="btn btn-ghost" href="{rel(d, "commercial-flooring/")}">Discuss a fitout</a>
      </div>
    </div>
  </div>
</section>
"""


def fitout(depth):
    d = depth
    return f"""
<section class="section">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Office and retail fitouts</p>
      <h1>Preparation has to be in the price.</h1>
      <p class="lede">A fitout price covers the floor and the substrate it lands on. Uplift, grinding and levelling change the programme, the access and the cost. They need to be scoped, not discovered on the first morning.</p>
      <div class="actions"><a class="btn" href="{rel(d, "commercial-projects/#tender")}" data-track="tender_cta_click" data-location="hero">Discuss a fitout</a></div>
    </div>
    {photo(d, "fitout-grey-in-progress.jpg", "Grey commercial plank in a fitout with bins, a ladder and offcuts still in the room", 1024, 768, GREY_CAP, "wide")}
  </div>
</section>
<section class="section">
  <div class="wrap prose-grid">
    <div>
      <h2>What we need from the fitout.</h2>
    </div>
    <div>
      <ul class="list">
        <li>Uplift: what is coming up, and who removes it.</li>
        <li>Substrate: slab condition, levels, moisture and what the drawing assumes.</li>
        <li>Access windows: hours the tenancy can be worked, including an occupied floor.</li>
        <li>Transitions: thresholds, lifts, stairs and changes of material.</li>
        <li>Wear: the traffic the room will actually take.</li>
        <li>Joinery: who is on site at the same time, and where the floor stops.</li>
      </ul>
      <p class="lede"><a href="{rel(d, "projects/gold-coast-office/")}">See how that sequence ran on the Gold Coast office</a></p>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap split">
    {photo(d, "stair-transition.jpg", "Open stair landing on commercial plank flooring", 960, 1280, STAIR_CAP)}
    {photo(d, "vinyl-angle.jpg", "Timber-look plank turning a corner beside a glass partition", 960, 1280, ANGLE_CAP)}
  </div>
</section>
"""


def case(depth):
    d = depth
    return f"""
<section class="section">
  <div class="wrap case-top">
    <div>
      <p class="eyebrow">Gold Coast office</p>
      <h1>220 m², with the office still open.</h1>
      <p class="lede">Two storeys. Carpet out, vinyl plank through. The building stayed in use.</p>
      <p class="verify">To verify before this story is published: client name, dates, and the current site's claims of "on schedule", "zero defects" and "retained for maintenance". Those claims are not repeated here as fact. Which of the commercial photographs belong to this office is also still to verify.</p>
    </div>
    {photo(d, "office-plank-occupied.jpg", "Wide office floor with desks and chairs still in the room", 960, 1280, OFFICE_CAP, "hero-media")}
  </div>
</section>
<section class="section">
  <div class="wrap prose-grid">
    <div>
      <h2>Brief</h2>
      <p>A two-storey office on the Gold Coast, 220 m². The area is the figure published on the current commercial page.</p>
      <h2 style="margin-top:2rem">Challenge</h2>
      <p>The building was occupied. The floor had to be phased so the office could keep working. Client name to verify. Timing to verify.</p>
    </div>
    <div>
      <h2>Solution</h2>
      <p>Work in zones. Take up the carpet, prepare the slab, then lay vinyl plank while the rest of the office stayed operational.</p>
      <div class="steps">
        <div class="step"><b>01</b><span>Uplift and disposal of the existing carpet.</span></div>
        <div class="step"><b>02</b><span>Concrete grinding.</span></div>
        <div class="step"><b>03</b><span>Flood levelling.</span></div>
        <div class="step"><b>04</b><span>Vinyl plank through the office.</span></div>
      </div>
      <h2 style="margin-top:2rem">Materials</h2>
      <p>Carpet uplift and disposal, concrete grinding, flood levelling, vinyl plank. That list is what the current commercial page publishes for this Gold Coast office.</p>
      <h2 style="margin-top:2rem">Outcome</h2>
      <p>The sequence above is the published scope. Progress photographs of the uplift, grinding and levelling were not on the public site. Dates and a defect record are not stated here until they are checked.</p>
      <div class="actions">
        <a class="btn" href="{rel(d, "commercial-projects/#tender")}" data-track="tender_cta_click" data-location="case">Price a similar project</a>
        <a class="btn btn-ghost" href="{rel(d, "commercial-flooring/")}">Office and retail fitouts</a>
      </div>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <h2>Sequence</h2>
    <div class="seq" style="margin-top:1.25rem">
      {placeholder("Carpet uplift", "No uplift photograph is published for this office.")}
      {placeholder("Grinding", "No grinding photograph is published for this office.")}
      {placeholder("Levelling", "No levelling photograph is published for this office.")}
      {photo(d, "vinyl-glass.jpg", "Completed commercial vinyl plank beside glazing", 960, 1280, GLASS_CAP)}
    </div>
  </div>
</section>
"""


def stub(depth, eyebrow, heading, paragraphs, links, extra=""):
    items = "".join(f'<p><a href="{rel(depth, href)}">{label}</a></p>' for href, label in links)
    body = "".join(f"<p class=\"lede\">{p}</p>" for p in paragraphs)
    return f"""
<section class="section">
  <div class="wrap split">
    <div>
      <p class="eyebrow">{eyebrow}</p>
      <h1>{heading}</h1>
      {body}
      <div class="actions" style="display:grid">{items}</div>
    </div>
    {extra}
  </div>
</section>
"""


PAGES = []


def add(path, depth, current, title, description, canonical, crumbs, body, has_form=False):
    PAGES.append((path, page(depth, current, title, description, canonical, crumbs, body, has_form)))


def main():
    home_crumbs = [("Home", "https://evolvedfloors.com.au/")]
    add(
        "index.html", 0, "home",
        "Commercial Flooring Gold Coast &amp; Brisbane | Evolved Floors",
        "Flooring supply and installation for fitouts and multi-residential projects across the Gold Coast and Brisbane. View recent work or send plans for pricing.",
        "https://evolvedfloors.com.au/",
        home_crumbs,
        home(0),
    )
    add(
        "commercial-projects/index.html", 1, "commercial",
        "Send Plans for Commercial Flooring Pricing | Evolved Floors",
        "Tell us the site, when pricing is due and when the floor needs to go down. Upload plans or share a tender link for Gold Coast and Brisbane projects.",
        "https://evolvedfloors.com.au/commercial-projects/",
        home_crumbs + [("Commercial", "https://evolvedfloors.com.au/commercial-projects/")],
        commercial(1),
        has_form=True,
    )
    add(
        "commercial-flooring/index.html", 1, "commercial",
        "Office and Retail Fitouts | Evolved Floors",
        "Uplift, substrate, access windows and transitions for office and retail fitouts on the Gold Coast and in Brisbane.",
        "https://evolvedfloors.com.au/commercial-flooring/",
        home_crumbs + [("Fitouts", "https://evolvedfloors.com.au/commercial-flooring/")],
        fitout(1),
    )
    add(
        "projects/gold-coast-office/index.html", 2, "projects",
        "Gold Coast Office, 220 m² | Evolved Floors",
        "Occupied two-storey Gold Coast office. Carpet uplift, grinding, levelling and vinyl plank across 220 m². Client name and timing still to verify.",
        "https://evolvedfloors.com.au/projects/gold-coast-office/",
        home_crumbs + [
            ("Projects", "https://evolvedfloors.com.au/gallery/"),
            ("Gold Coast office", "https://evolvedfloors.com.au/projects/gold-coast-office/"),
        ],
        case(2),
    )

    stubs = [
        ("exclusive/index.html", 1, "signature", "Signature flooring at Bundall | Evolved Floors",
         "https://evolvedfloors.com.au/exclusive/", "Signature",
         "Choose your floor alongside the rest of the home.",
         ["Bring joinery, stone or paint samples to the Bundall studio at 3/99 Ashmore Road. This reference does not confirm a time. Ask for a consultation and the studio will reply.",
          "There is no studio in Byron Bay or elsewhere in Northern NSW."],
         [("contact/", "Request a consultation from the contact notes"), ("index.html", "Back to the homepage")]),
        ("trade-partner/index.html", 1, "trade", "Flooring supply for builders and installers | Evolved Floors",
         "https://evolvedfloors.com.au/trade-partner/", "Trade",
         "Flooring supply for builders and installers.",
         ["Already have a floor layer? The supply form, with product, area and delivery suburb, is part of the WordPress staging build.",
          "Northern NSW is supply only. No trade counter is advertised at the Molendinar warehouse."],
         [("commercial-projects/#tender", "Commercial tender form"), ("contact/", "Call or email the studio")]),
        ("gallery/index.html", 1, "projects", "Projects | Evolved Floors",
         "https://evolvedfloors.com.au/gallery/", "Projects",
         "Project index",
         ["One case study is written in this reference. The full index arrives in the WordPress staging build."],
         [("projects/gold-coast-office/", "Gold Coast office, 220 m²"), ("commercial-projects/#evidence", "Other scopes on the commercial page")]),
        ("about-evolved-floors/index.html", 1, "about", "About Evolved Floors",
         "https://evolvedfloors.com.au/about-evolved-floors/", "About",
         "About Evolved Floors",
         ["The about page, with people and delivery responsibilities, arrives in the WordPress staging build. This note only repeats the service boundary.",
          "Supply and installation on the Gold Coast and in Brisbane. One showroom, at Bundall. Northern NSW is supply only."],
         [("contact/", "Contact"), ("commercial-projects/", "Commercial pricing")]),
        ("contact/index.html", 1, "contact", "Contact Evolved Floors",
         "https://evolvedfloors.com.au/contact/", "Contact",
         "Contact",
         ["Bundall studio, 3/99 Ashmore Road, Bundall QLD 4217. Phone 1300 45 11 32. Email showroom@elfloors.com.au. Hours to verify.",
          "A commercial tender uses the tender form. Home and trade enquiries are separate routes in the WordPress staging build."],
         [("commercial-projects/#tender", "Submit a tender"), ("exclusive/", "Request a Bundall consultation")]),
        ("new-builds/index.html", 1, "commercial", "Multi-residential flooring | Evolved Floors",
         "https://evolvedfloors.com.au/new-builds/", "Multi-residential",
         "Send a development brief.",
         ["Repeat specifications, samples, variations by lot, staged deliveries and handover are priced from the lot schedule. This page does not promise availability.",
          "There is no Brisbane showroom. Site access and dates are confirmed per project."],
         [("commercial-projects/#tender", "Send a development brief"), ("commercial-projects/#indooroopilly", "Indooroopilly carpet scope")]),
        ("privacy-policy/index.html", 1, "about", "Privacy | Evolved Floors",
         "https://evolvedfloors.com.au/privacy-policy/", "Privacy",
         "Privacy",
         ["The current privacy page stays at its existing address until it is rewritten. This reference does not replace it."],
         []),
        ("terms/index.html", 1, "about", "Terms | Evolved Floors",
         "https://evolvedfloors.com.au/terms/", "Terms",
         "Terms",
         ["The current terms stay at their existing address until they are rewritten. This reference does not replace them."],
         []),
    ]
    for path, depth, current, title, canonical, crumb, heading, paragraphs, links in stubs:
        extra = ""
        if path.startswith("exclusive"):
            extra = photo(depth, "bundall-studio.jpg", "Bundall studio interior with flooring samples on the wall", 2268, 1275, STUDIO_CAP, "wide")
        body = stub(depth, crumb, heading, paragraphs, links, extra)
        crumbs = [("Home", "https://evolvedfloors.com.au/"), (crumb, canonical)]
        add(path, depth, current, title, "Design reference note for a later WordPress staging page.", canonical, crumbs, body)

    for path, html in PAGES:
        dest = ROOT / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(html, encoding="utf-8")
        print(path)


if __name__ == "__main__":
    main()
