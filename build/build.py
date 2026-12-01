#!/usr/bin/env python3
"""Generates the static site in ../public from the content below.

Edit the content here, run `python3 build/build.py`, then commit public/.
"""
import json
import os
from html import escape

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")
SITE = "https://littletonhandymanpro.com"
NAME = "Littleton Handyman Services"
PHONE = "970-389-1496"
TEL = "9703891496"

# ---------------------------------------------------------------- content

SERVICES = [
    {
        "slug": "fence-gate-repair",
        "name": "Fence & Gate Repair",
        "short": "Leaning posts, broken pickets, sagging gates and storm-damaged sections.",
        "title": "Fence & Gate Repair in Littleton, CO",
        "meta": "Fence and gate repair in Littleton, CO: replace pickets and rails, reset leaning posts, fix sagging gates and latches. Call or text 970-389-1496 for a quote.",
        "intro": "Colorado is hard on wood fences. Spring wind, heavy wet snow, hail and the constant freeze-thaw cycle loosen posts, split pickets and pull gates out of square. We repair the damage so your fence stands straight and your gate closes the way it should, without replacing the whole run when you don't need to.",
        "includes": [
            "Replacing broken, split or missing pickets",
            "Replacing rotted or cracked rails",
            "Resetting or replacing leaning posts",
            "Fixing sagging gates, hinges and latches",
            "Repairing wind- and storm-damaged sections",
            "Sealing or staining repaired sections to match",
        ],
        "why": "A sagging gate or a leaning post usually gets worse each season as the ground freezes and thaws. Catching it early often means replacing one post or a few boards rather than a whole section.",
        "faq": [
            ("Can you repair just part of my fence?", "Yes. Most fence work is a repair, not a replacement: a few posts, a section of rails or pickets, or a gate. Send photos and we'll tell you what makes sense."),
            ("My gate won't latch. Is that fixable?", "Usually. Gates drift as hinges loosen and posts lean. Re-hanging, adding support, or resetting the post typically gets it closing properly again."),
            ("Do I need HOA approval for fence repairs?", "Like-for-like repairs often don't, but HOA rules vary, especially for changes in style or color. Check with your HOA if you're changing how the fence looks."),
        ],
    },
    {
        "slug": "deck-repair",
        "name": "Deck Repair",
        "short": "Board replacement, loose railings, stairs and general deck upkeep.",
        "title": "Deck Repair in Littleton, CO",
        "meta": "Deck repair in Littleton, CO: replace worn or rotted boards, tighten railings, fix stairs and refresh your deck. Call or text 970-389-1496 for a quote.",
        "intro": "High-altitude sun, dry air and snow sitting on boards all winter wear decks out faster than most people expect. We replace damaged boards, firm up wobbly railings and stairs, and get your deck safe and looking good again before summer.",
        "includes": [
            "Replacing cracked, warped or rotted deck boards",
            "Tightening and repairing loose railings",
            "Repairing deck stairs and treads",
            "Re-securing popped nails and loose boards",
            "Cleaning, sealing and staining",
            "General deck inspection while we're there",
        ],
        "why": "A soft board or a railing that moves is worth looking at sooner rather than later. Small repairs now keep water from spreading into the framing underneath.",
        "faq": [
            ("Can you match my existing deck boards?", "We'll get as close as possible. Older boards weather over time, so new boards may look different until they're stained or have weathered in."),
            ("Do you rebuild entire decks?", "Our focus is repairs and upkeep. If the framing needs major work, we'll tell you honestly what we see."),
            ("When is the best time for deck work?", "Spring through fall is ideal, especially for staining and sealing, which need dry, mild weather."),
        ],
    },
    {
        "slug": "trim-wood-rot-repair",
        "name": "Trim & Wood Rot Repair",
        "short": "Rotted trim, fascia, window and door casing, and exterior wood repairs.",
        "title": "Exterior Trim & Wood Rot Repair in Littleton, CO",
        "meta": "Exterior trim and wood rot repair in Littleton, CO: fascia, window and door trim, siding boards and corner trim, primed and painted. Call 970-389-1496.",
        "intro": "Peeling paint on exterior trim lets water in, and once wood starts to rot it spreads. We cut out damaged trim, fascia and casing, replace it, and prime and paint it so it's sealed against the next storm.",
        "includes": [
            "Window and door trim replacement",
            "Fascia and soffit board repair",
            "Corner boards and exterior wood trim",
            "Replacing damaged siding boards",
            "Caulking and sealing gaps",
            "Priming and painting new wood",
        ],
        "why": "Trim around windows, doors and the bottom of garage doors is where rot usually starts. Fixing it early protects the framing behind it and makes the next exterior paint job last longer.",
        "faq": [
            ("How do I know if trim is rotted?", "Soft spots when you press with a screwdriver, paint that keeps peeling in the same place, or gaps and cracks near the bottom of windows and doors are the common signs."),
            ("Will you paint the new trim?", "Yes. New wood is primed and painted so it's protected, and we'll match your color as closely as possible."),
            ("Should I fix trim before painting my house?", "Yes. Paint won't hold on rotted wood, so repairs should come first."),
        ],
    },
    {
        "slug": "home-maintenance-repairs",
        "name": "Small Jobs & Home Repairs",
        "short": "A handyman for small jobs, odd jobs, repairs and home maintenance.",
        "title": "Handyman for Small Jobs & Home Repairs in Littleton, CO",
        "seo_title": "Handyman for Small Jobs & Home Repairs | Littleton, CO",
        "meta": "Need a handyman for small jobs in Littleton, CO? Odd jobs, home repairs, maintenance and punch lists, no job too small. Call or text 970-389-1496.",
        "intro": "Every house has a list: the door that sticks, the trim that came loose, the thing you keep meaning to replace. We take care of small and medium repairs, replacements and adjustments, so the list gets shorter instead of longer.",
        "includes": [
            "Small jobs and odd jobs around the house",
            "Small and medium household repairs",
            "Replacing worn or broken items",
            "Adjusting sticking doors and loose hardware",
            "Seasonal home upkeep",
            "Pre-sale and move-in punch lists",
            "Combining several small jobs into one visit",
        ],
        "why": "Grouping small jobs together is usually the most efficient way to get them done. Send us your whole list and we'll let you know what we can take care of.",
        "faq": [
            ("Do you take small jobs?", "Yes. Small and medium projects are exactly what we do. If you have several small things, put them all in one request."),
            ("What if my job isn't listed?", "Send us the details. Every project is reviewed individually, and we'll tell you if it's a good fit."),
            ("Can you help get a house ready to sell?", "Yes. Punch lists of repairs and touch-ups before listing are a common job for us."),
        ],
    },
    {
        "slug": "interior-painting",
        "name": "Interior Painting",
        "short": "Rooms, walls, trim and touch-ups, with careful prep.",
        "title": "Interior Painting in Littleton, CO",
        "seo_title": "Interior Painting in Littleton, CO | Painter & Handyman",
        "meta": "Painter and handyman in Littleton, CO for interior painting: rooms, walls, ceilings, trim and touch-ups with careful prep and clean lines. Call or text 970-389-1496 for a quote.",
        "intro": "Good painting is mostly prep. We patch, sand, caulk and protect your floors and furniture before the first coat goes on, so you end up with clean lines and a finish that holds up.",
        "includes": [
            "Single rooms and multiple rooms",
            "Walls, ceilings and trim",
            "Doors and baseboards",
            "Patching nail holes and small dings before painting",
            "Touch-ups and color refreshes",
            "Cleanup when the job is done",
        ],
        "why": "A fresh coat of paint is one of the most affordable ways to change how a room feels, and it's one of the best returns before selling a home.",
        "faq": [
            ("Do I need to move my furniture?", "Clearing small items and valuables helps. We'll move and cover what's needed to protect your furniture and floors."),
            ("Do you supply the paint?", "We can, or we can use paint you've already picked out. Let us know your colors when you request a quote."),
            ("Can you do just one room or an accent wall?", "Yes. Smaller painting jobs are welcome."),
        ],
    },
    {
        "slug": "exterior-painting",
        "name": "Exterior Painting",
        "short": "Exterior painting, prep, and touch-ups for siding, trim, doors and fences.",
        "title": "Exterior Painting in Littleton, CO",
        "seo_title": "Exterior Painting in Littleton, CO | Painter & Handyman",
        "meta": "Painter and handyman in Littleton, CO for exterior painting: siding, trim, doors, garage doors and fences, with scraping, repair and priming done right. Call 970-389-1496.",
        "intro": "Colorado's strong UV and big temperature swings break down exterior paint faster than in most places. We scrape, repair, prime and paint so the finish lasts, from a front door or trim refresh to larger exterior projects.",
        "includes": [
            "Exterior trim and fascia",
            "Front doors and garage doors",
            "Siding sections and touch-ups",
            "Fences and gates",
            "Scraping, sanding and priming",
            "Wood repair before painting",
        ],
        "why": "South- and west-facing walls take the most sun and usually fail first. Touching up those areas on time can push back the need for a full repaint.",
        "faq": [
            ("When can exterior painting be done?", "Paint needs dry weather and mild temperatures to cure properly, so most exterior work happens from spring through early fall."),
            ("Do I need HOA approval for exterior paint?", "Many Littleton-area HOAs, including Highlands Ranch and Ken Caryl Ranch, require approval for exterior color changes. Repainting the same color often doesn't, but check with your HOA first."),
            ("Do you repair the wood before painting?", "Yes. Rotted or damaged trim should be fixed first, or the new paint won't last."),
        ],
    },
    {
        "slug": "flooring",
        "name": "Flooring Installation",
        "short": "Select interior flooring installation and replacement.",
        "title": "Flooring Installation in Littleton, CO",
        "meta": "Select interior flooring installation and replacement in Littleton, CO. Project scope reviewed before scheduling. Call or text 970-389-1496 for a quote.",
        "intro": "We take on select interior flooring installation and replacement projects. Every flooring job is a little different, so we review the scope with you before scheduling to make sure it's the right fit and there are no surprises.",
        "includes": [
            "Select interior flooring installation",
            "Replacing damaged flooring sections",
            "Removing old flooring",
            "Transitions and finishing trim",
            "Baseboard removal and reinstallation",
            "Project scope reviewed before scheduling",
        ],
        "why": "The type of floor, the condition of the subfloor and the size of the room all affect the job. Photos and room sizes help us give you a useful answer quickly.",
        "faq": [
            ("What flooring projects do you take?", "Select interior installation and replacement. Send us the type of flooring, the room sizes and some photos, and we'll tell you if it's a good fit."),
            ("Why is scope reviewed before scheduling?", "Subfloor condition, room layout and materials all affect the work. Reviewing first means an accurate plan and fewer surprises."),
            ("Can you replace just one damaged area?", "Often, yes, depending on the flooring and whether matching material is available."),
        ],
    },
]

AREAS = [
    {
        "slug": "littleton",
        "name": "Littleton",
        "title": "Handyman Services in Littleton, CO",
        "meta": "Local handyman in Littleton, CO: fence and deck repair, trim and wood rot repair, painting, flooring and home maintenance. Call or text 970-389-1496.",
        "intro": "Littleton is home base. From the older houses around historic downtown to the neighborhoods built out through the 70s, 80s and 90s, we help homeowners keep up with the repairs and projects that come with every home.",
        "local": "Many Littleton homes are now 30 to 60 years old, which means original fences, decks and exterior trim are reaching the end of their life. Trim and wood rot repair, fence work and exterior painting are some of our most common Littleton jobs.",
    },
    {
        "slug": "highlands-ranch",
        "name": "Highlands Ranch",
        "title": "Handyman Services in Highlands Ranch, CO",
        "meta": "Handyman services in Highlands Ranch, CO: fence and gate repair, deck repair, exterior trim, painting and home maintenance. Call or text 970-389-1496.",
        "intro": "Highlands Ranch homes built in the 1980s, 90s and early 2000s are hitting the age where decks, fences and exterior trim need attention. We help Highlands Ranch homeowners keep their homes in good shape.",
        "local": "Highlands Ranch has community-wide rules for many exterior changes, such as paint colors and fence styles. Like-for-like repairs are usually straightforward, but if you're changing how something looks, check with the Highlands Ranch Community Association before work starts.",
    },
    {
        "slug": "ken-caryl",
        "name": "Ken Caryl",
        "title": "Handyman Services in Ken Caryl, CO",
        "meta": "Handyman services in Ken Caryl, CO: deck and fence repair, exterior trim and wood rot repair, painting and home maintenance. Call 970-389-1496.",
        "intro": "Ken Caryl homes sit up against the foothills, where wind, sun and snow are a little harder on decks, fences and exterior wood. We help Ken Caryl homeowners with repairs, upkeep and painting.",
        "local": "Ken Caryl Ranch has its own architectural guidelines for exterior changes. Repairs that keep things looking the same are usually simple, but new colors or styles may need approval first.",
    },
    {
        "slug": "columbine",
        "name": "Columbine",
        "title": "Handyman Services in Columbine, CO",
        "meta": "Handyman services in Columbine, CO: fence and gate repair, deck repair, trim and wood rot repair, painting and home maintenance. Call 970-389-1496.",
        "intro": "Many Columbine-area homes date from the 1970s and 80s, and decades of Colorado weather show up on fences, decks and exterior trim. We help Columbine homeowners with the repairs and projects that keep a home in shape.",
        "local": "Common Columbine jobs include replacing rotted trim around windows and garage doors, resetting fence posts and refreshing exterior paint on sun-facing walls.",
    },
    {
        "slug": "englewood",
        "name": "Englewood",
        "title": "Handyman Services in Englewood, CO",
        "meta": "Handyman services in Englewood, CO: home repairs, painting, fence and gate repair, trim repair and flooring. Call or text 970-389-1496 for a quote.",
        "intro": "Englewood has some of the older housing in the south metro, including mid-century homes with plenty of character and plenty of maintenance. We help Englewood homeowners with repairs, painting and updates.",
        "local": "Older homes often need a mix of small jobs at once: sticking doors, worn trim, a room that needs paint. Sending us your whole list is usually the most efficient way to get it done.",
    },
    {
        "slug": "centennial",
        "name": "Centennial",
        "title": "Handyman Services in Centennial, CO",
        "meta": "Handyman services in Centennial, CO: fence and deck repair, exterior trim, interior and exterior painting, flooring and home maintenance. Call 970-389-1496.",
        "intro": "Centennial neighborhoods built from the 1970s through the 1990s are full of homes due for fence, deck and exterior trim work. We help Centennial homeowners with repairs, upkeep and painting.",
        "local": "Many Centennial neighborhoods have HOAs with rules for exterior colors and fence styles. Matching repairs are usually simple; check with your HOA before changing how something looks.",
    },
]

# ---------------------------------------------------------------- template

def svc_url(s):
    return f"/services/{s['slug']}/"


def area_url(a):
    return f"/areas/{a['slug']}/"


BUSINESS_SCHEMA = {
    "@context": "https://schema.org",
    "@type": "HomeAndConstructionBusiness",
    "@id": SITE + "/#business",
    "name": NAME,
    "url": SITE + "/",
    "telephone": "+1-" + PHONE,
    "logo": SITE + "/logo.png",
    "image": SITE + "/logo.png",
    "areaServed": [{"@type": "City", "name": a["name"] + ", CO"} for a in AREAS],
    "hasOfferCatalog": {
        "@type": "OfferCatalog",
        "name": "Handyman services",
        "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "url": SITE + svc_url(s)}}
            for s in SERVICES
        ],
    },
}


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, separators=(",", ":")) + "</script>"


def breadcrumb(items):
    return jsonld({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u}
            for i, (n, u) in enumerate(items)
        ],
    })


def faq_schema(faq):
    return jsonld({
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faq
        ],
    })


def page(path, title, meta, body, extra_head=""):
    canonical = SITE + path
    nav_services = "".join(f'<a href="{svc_url(s)}">{escape(s["name"])}</a>' for s in SERVICES)
    nav_areas = "".join(f'<a href="{area_url(a)}">{escape(a["name"])}</a>' for a in AREAS)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{escape(title)}</title>
<meta name="description" content="{escape(meta)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(meta)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/logo.png">
<link rel="icon" href="/logo.png">
<link rel="stylesheet" href="/styles.css">
{jsonld(BUSINESS_SCHEMA)}
{extra_head}
</head>
<body>
<header class="site-header"><div class="container"><nav>
<a class="brand" href="/">LITTLETON <span>HANDYMAN SERVICES</span></a>
<div class="links">
<a href="/services/">Services</a>
<a href="/areas/">Areas</a>
<a href="/about/">About</a>
<a href="/contact/">Request a Quote</a>
</div>
<a class="call-btn" href="tel:{TEL}">Call {PHONE}</a>
</nav></div></header>
<main>
{body}
</main>
<section class="contact-band"><div class="container">
<h2>Have a project in mind?</h2>
<p>Call or text, or send photos and details and we'll get back to you.</p>
<a class="phone" href="tel:{TEL}">{PHONE}</a>
<div class="band-actions"><a class="primary gold" href="/contact/">Request a Quote</a><a class="secondary light" href="sms:{TEL}">Text Us Photos</a></div>
</div></section>
<footer><div class="container footer-grid">
<div><strong>{NAME}</strong><br>Serving Littleton and the south Denver metro<br><a href="tel:{TEL}">{PHONE}</a></div>
<div><strong>Services</strong>{nav_services}</div>
<div><strong>Areas</strong>{nav_areas}</div>
</div><p class="copy">© 2026 {NAME}. All rights reserved.</p></footer>
<div class="mobile-bar"><a href="tel:{TEL}">Call</a><a href="sms:{TEL}">Text</a><a href="/contact/">Quote</a></div>
</body>
</html>
"""
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        f.write(html)


def cta_box():
    return f"""<aside class="cta-box">
<h3>Get a quote</h3>
<p>Photos help us give you a quicker answer.</p>
<a class="primary block" href="tel:{TEL}">Call {PHONE}</a>
<a class="secondary block" href="sms:{TEL}">Text Photos</a>
<a class="secondary block" href="/contact/">Send Project Details</a>
</aside>"""


def service_cards(items=SERVICES):
    return '<div class="cards">' + "".join(
        f'<a class="card" href="{svc_url(s)}"><h3>{escape(s["name"])}</h3><p>{escape(s["short"])}</p><span class="more">Learn more →</span></a>'
        for s in items
    ) + "</div>"


def area_chips():
    return '<div class="chips">' + "".join(f'<a href="{area_url(a)}">{escape(a["name"])}</a>' for a in AREAS) + "</div>"


HOW_IT_WORKS = f"""<section class="steps-section"><div class="container">
<div class="section-title"><h2>How it works</h2></div>
<ol class="steps">
<li><strong>Tell us about the job.</strong> Call, text, or send the quote form. Photos help a lot.</li>
<li><strong>Get a quote.</strong> We review every project individually and let you know if it's a good fit.</li>
<li><strong>We get it done.</strong> We schedule the work and leave the space clean when we're finished.</li>
</ol></div></section>"""

QUOTE_FORM = f"""<form id="quoteForm" class="quote-form">
<div class="row2">
<div><label for="name">Name</label><input id="name" name="name" required autocomplete="name"></div>
<div><label for="phone">Phone</label><input id="phone" name="phone" type="tel" required autocomplete="tel"></div>
</div>
<label for="email">Email <span>(optional)</span></label><input id="email" name="email" type="email" autocomplete="email">
<label for="town">Town or neighborhood</label><input id="town" name="town" placeholder="e.g. Littleton, Highlands Ranch, Ken Caryl">
<label for="service">Type of project</label>
<select id="service" name="service"><option value="">Choose one (optional)</option>{"".join(f"<option>{escape(s['name'])}</option>" for s in SERVICES)}<option>Something else</option></select>
<label for="project">Tell us about your project</label>
<textarea id="project" name="project" required rows="6" placeholder="What needs to be done? Any details that help us understand the job?"></textarea>
<label for="photos">Photos <span>(optional)</span></label>
<input id="photos" name="photos" type="file" accept="image/*" multiple>
<p class="hint">You can select photos here, or text them to us after we receive your request.</p>
<div class="form-actions"><button type="submit" class="primary">Send Project Details</button><a class="secondary" href="sms:{TEL}">Text Us Photos</a></div>
<p id="formMessage" class="form-message" hidden></p>
</form>
<script>
document.getElementById('quoteForm').addEventListener('submit', function(e) {{
  e.preventDefault();
  const v = id => document.getElementById(id).value.trim();
  const photos = document.getElementById('photos').files.length;
  const body = `New project inquiry from ${{v('name')}}\\nPhone: ${{v('phone')}}` +
    (v('email') ? `\\nEmail: ${{v('email')}}` : '') +
    (v('town') ? `\\nLocation: ${{v('town')}}` : '') +
    (v('service') ? `\\nProject type: ${{v('service')}}` : '') +
    `\\n\\nProject:\\n${{v('project')}}` +
    (photos ? `\\n\\nCustomer has ${{photos}} photo(s) to send.` : '');
  const m = document.getElementById('formMessage');
  m.hidden = false;
  m.textContent = 'Your project details are ready. Tap Send in your text message, then send any project photos there too.';
  window.location.href = 'sms:{TEL}?&body=' + encodeURIComponent(body);
}});
</script>"""

# ---------------------------------------------------------------- pages


def build_home():
    body = f"""<section class="hero"><div class="container hero-grid"><div>
<div class="eyebrow">Littleton &amp; the south Denver metro</div>
<h1>Littleton handyman services.<br><span>Done right.</span></h1>
<p>A local handyman for painting, small jobs and home repairs: fence and deck repair, exterior trim and wood rot, select flooring, and the projects you've been putting off. No job too small.</p>
<div class="hero-actions"><a class="primary" href="tel:{TEL}">Call {PHONE}</a><a class="secondary" href="/contact/">Request a Quote</a></div>
<p class="hero-note">Text photos of your project to <a href="sms:{TEL}">{PHONE}</a> for a faster answer.</p>
</div><div class="logo-card"><img src="/logo.webp" width="600" height="600" alt="Littleton Handyman Services logo"></div></div></section>

<section class="services"><div class="container">
<div class="section-title"><h2>Handyman services for your home</h2><p>Have a project that isn't listed? Tell us what you need and we'll let you know if it's a good fit.</p></div>
{service_cards()}
</div></section>

{HOW_IT_WORKS}

<section><div class="container two-col">
<div>
<h2>Built for Colorado homes</h2>
<p>Hail, wind, heavy spring snow, intense high-altitude sun and constant freeze-thaw cycles are hard on fences, decks, trim and paint. Most of the work we do is repairing that wear before it turns into a bigger, more expensive problem.</p>
<p>We focus on small and medium projects, and we review every job individually so you know what to expect before work begins.</p>
<a class="secondary" href="/about/">About us</a>
</div>
<div>
<h2>Areas we serve</h2>
<p>Based in Littleton and serving nearby communities across the south Denver metro.</p>
{area_chips()}
</div>
</div></section>"""
    page("/", "Littleton Handyman Services | Handyman in Littleton, CO",
         "Local handyman services in Littleton, CO: painting, small jobs, home repairs, fence and deck repair, trim and flooring. No job too small. Call or text 970-389-1496.",
         body)


def build_service(s):
    others = [o for o in SERVICES if o["slug"] != s["slug"]][:3]
    faq_html = "".join(f"<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>" for q, a in s["faq"])
    body = f"""<section class="page-hero"><div class="container">
<p class="crumbs"><a href="/">Home</a> / <a href="/services/">Services</a> / {escape(s['name'])}</p>
<h1>{escape(s['title'])}</h1>
<p class="lead">{escape(s['intro'])}</p>
<div class="hero-actions"><a class="primary" href="tel:{TEL}">Call {PHONE}</a><a class="secondary" href="/contact/">Request a Quote</a></div>
</div></section>
<section><div class="container content-grid"><div>
<h2>What's included</h2>
<ul class="checks">{"".join(f"<li>{escape(i)}</li>" for i in s['includes'])}</ul>
<h2>Why it matters</h2>
<p>{escape(s['why'])}</p>
<h2>Common questions</h2>
<div class="faq">{faq_html}</div>
<h2>Where we offer {escape(s['name'].lower())}</h2>
<p>We provide {escape(s['name'].lower())} in Littleton and nearby communities:</p>
{area_chips()}
</div>{cta_box()}</div></section>
{HOW_IT_WORKS}
<section class="services"><div class="container"><div class="section-title"><h2>Other services</h2></div>{service_cards(others)}</div></section>"""
    page(svc_url(s), s.get("seo_title", s["title"] + " | " + NAME), s["meta"], body,
         breadcrumb([("Home", "/"), ("Services", "/services/"), (s["name"], svc_url(s))]) + faq_schema(s["faq"]))


def build_area(a):
    body = f"""<section class="page-hero"><div class="container">
<p class="crumbs"><a href="/">Home</a> / <a href="/areas/">Areas</a> / {escape(a['name'])}</p>
<h1>{escape(a['title'])}</h1>
<p class="lead">{escape(a['intro'])}</p>
<div class="hero-actions"><a class="primary" href="tel:{TEL}">Call {PHONE}</a><a class="secondary" href="/contact/">Request a Quote</a></div>
</div></section>
<section><div class="container content-grid"><div>
<h2>Home repairs in {escape(a['name'])}</h2>
<p>{escape(a['local'])}</p>
<h2>Services in {escape(a['name'])}</h2>
<ul class="link-list">{"".join(f'<li><a href="{svc_url(s)}"><strong>{escape(s["name"])}</strong></a> — {escape(s["short"])}</li>' for s in SERVICES)}</ul>
<h2>Other areas we serve</h2>
{area_chips()}
</div>{cta_box()}</div></section>
{HOW_IT_WORKS}"""
    page(area_url(a), a["title"] + " | " + NAME, a["meta"], body,
         breadcrumb([("Home", "/"), ("Areas", "/areas/"), (a["name"], area_url(a))]))


def build_hubs():
    page("/services/", "Handyman Services in Littleton, CO | " + NAME,
         "All handyman services from Littleton Handyman Services: fence, deck, trim and wood rot repair, painting, flooring and home maintenance. Call 970-389-1496.",
         f"""<section class="page-hero"><div class="container"><p class="crumbs"><a href="/">Home</a> / Services</p>
<h1>Handyman services in Littleton, CO</h1>
<p class="lead">Exterior repairs, painting, select flooring and home maintenance for homeowners in Littleton and nearby communities. Every project is reviewed individually.</p></div></section>
<section class="services"><div class="container">{service_cards()}</div></section>{HOW_IT_WORKS}""",
         breadcrumb([("Home", "/"), ("Services", "/services/")]))
    page("/areas/", "Areas We Serve | " + NAME,
         "Littleton Handyman Services serves Littleton, Highlands Ranch, Ken Caryl, Columbine, Englewood and Centennial, CO. Call or text 970-389-1496.",
         f"""<section class="page-hero"><div class="container"><p class="crumbs"><a href="/">Home</a> / Areas</p>
<h1>Areas we serve</h1>
<p class="lead">Based in Littleton and serving homeowners across the south Denver metro. Not sure if you're in our area? Just ask.</p></div></section>
<section><div class="container"><div class="cards">{"".join(f'<a class="card" href="{area_url(a)}"><h3>{escape(a["name"])}, CO</h3><p>{escape(a["intro"][:140].rsplit(" ",1)[0])}…</p><span class="more">See services →</span></a>' for a in AREAS)}</div></div></section>""",
         breadcrumb([("Home", "/"), ("Areas", "/areas/")]))


def build_about():
    page("/about/", "About Us | " + NAME,
         "Littleton Handyman Services is a local, owner-operated handyman business serving Littleton and the south Denver metro. Call or text 970-389-1496.",
         f"""<section class="page-hero"><div class="container"><p class="crumbs"><a href="/">Home</a> / About</p>
<h1>About Littleton Handyman Services</h1>
<p class="lead">A local, owner-operated handyman business focused on straightforward, dependable work for homeowners in Littleton and nearby communities.</p></div></section>
<section><div class="container content-grid"><div>
<h2>How we work</h2>
<ul class="checks">
<li>Every project is reviewed individually, so you know if it's a good fit before anything is scheduled.</li>
<li>Clear communication by phone or text, from first photo to finished job.</li>
<li>Repairs first: we fix what can be fixed instead of pushing a full replacement.</li>
<li>We clean up when the job is done.</li>
</ul>
<h2>What we focus on</h2>
<p>Exterior repairs like fences, gates, decks and trim; interior and exterior painting; select flooring projects; and the small and medium repairs every home needs.</p>
<p><a href="/services/">See all services →</a></p>
</div>{cta_box()}</div></section>""",
         breadcrumb([("Home", "/"), ("About", "/about/")]))


def build_contact():
    page("/contact/", "Request a Quote | " + NAME,
         "Request a handyman quote in Littleton, CO. Call or text 970-389-1496, or send your project details and photos.",
         f"""<section class="page-hero"><div class="container"><p class="crumbs"><a href="/">Home</a> / Request a Quote</p>
<h1>Request a quote</h1>
<p class="lead">Tell us a little about your project. Every job is reviewed individually to make sure it's a good fit. Prefer to talk? Call or text <a href="tel:{TEL}">{PHONE}</a>.</p></div></section>
<section><div class="container narrow">{QUOTE_FORM}</div></section>""",
         breadcrumb([("Home", "/"), ("Request a Quote", "/contact/")]))


def build_404():
    page("/404/", "Page not found | " + NAME, "Page not found.",
         f"""<section class="page-hero"><div class="container"><h1>Page not found</h1>
<p class="lead">That page doesn't exist. Try our <a href="/services/">services</a> or <a href="/contact/">request a quote</a>.</p></div></section>""")
    os.replace(os.path.join(ROOT, "404", "index.html"), os.path.join(ROOT, "404.html"))
    os.rmdir(os.path.join(ROOT, "404"))


def build_seo_files():
    paths = ["/", "/services/", "/areas/", "/about/", "/contact/"] + [svc_url(s) for s in SERVICES] + [area_url(a) for a in AREAS]
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for p in paths:
            f.write(f"  <url><loc>{SITE}{p}</loc></url>\n")
        f.write("</urlset>\n")
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")


if __name__ == "__main__":
    build_home()
    for s in SERVICES:
        build_service(s)
    for a in AREAS:
        build_area(a)
    build_hubs()
    build_about()
    build_contact()
    build_404()
    build_seo_files()
    print("built", len(SERVICES) + len(AREAS) + 5, "pages")
