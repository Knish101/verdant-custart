#!/usr/bin/env python3
"""Builds the Unlock Home with Gary website.

Run from the repository root:   python3 build.py

Every page is written to <slug>/index.html so the URLs match the original
WordPress site (e.g. /about-gary-rollins/). Blog posts come from
data/posts.json and keep their original /YYYY/MM/DD/slug/ addresses.
"""
import html
import json
import os
import re
from datetime import datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://unlockhomewithgary.com"

# ---------------------------------------------------------------- facts
PHONE = "908-444-1700"
TEL = "tel:+19084441700"
WHATSAPP = "https://wa.me/19084441700"
EMAIL = "rollins.gary@gmail.com"
WEICHERT = "https://gary-rollinsii.weichert.com/"
ZOOM = "https://scheduler.zoom.us/gary-rollins-ii/real-estate-"
YOUTUBE = "https://www.youtube.com/channel/UCWco7NSwQXPTWvTxW2q-exQ"
INSTAGRAM = "https://www.instagram.com/gary.rollins.sellsnj/"
HEADSHOT = "/assets/img/gary-headshot.jpg"
TOWNS = "Edison, Metuchen, South Plainfield, Piscataway, New Brunswick"

# ---------------------------------------------------------------- navigation
BUY_MENU = [
    ("/buy-a-home-central-nj/", "Buy a home"),
    ("/first-time-home-buyers-nj/", "First-time buyers"),
    ("/homes-for-sale/", "Search homes for sale"),
    None,
    ("/edison-nj-homes-for-sale/", "Edison homes"),
    ("/south-plainfield-nj-homes-for-sale/", "South Plainfield homes"),
    ("/piscataway-nj-homes-for-sale/", "Piscataway homes"),
    ("/middlesex-county-nj-homes-for-sale/", "Middlesex County homes"),
    None,
    ("/middlesex-county-nj-condos-for-sale/", "Condos"),
    ("/middlesex-county-nj-townhomes-for-sale/", "Townhomes"),
    ("/middlesex-county-nj-multifamily-homes-for-sale/", "Multifamily homes"),
    ("/middlesex-county-nj-new-construction/", "New construction"),
    None,
    ("/free-nj-home-buyer-checklist/", "Free buyer checklist"),
]
SELL_MENU = [
    ("/listing-agent-edison-metuchen-nj/", "Edison & Metuchen listing agent"),
    ("/south-plainfield-listing-agent/", "South Plainfield listing agent"),
    ("/home-valuation-central-nj/", "What's my home worth?"),
    ("/home-staging/", "Home staging"),
    None,
    ("/services-2/", "All services"),
    ("/listings/", "Featured homes"),
    ("/free-nj-home-seller-checklist/", "Free seller checklist"),
]


def submenu(items):
    out = []
    for it in items:
        if it is None:
            out.append('<li class="sep" role="separator"></li>')
        else:
            out.append(f'<li><a href="{it[0]}">{it[1]}</a></li>')
    return '<ul class="submenu">' + "".join(out) + "</ul>"


def header(path):
    def cur(prefixes):
        return ' aria-current="page"' if any(path == p for p in prefixes) else ""

    buy = [i[0] for i in BUY_MENU if i]
    sell = [i[0] for i in SELL_MENU if i]
    return f"""<header class="site-header">
  <div class="container nav">
    <a class="logo" href="/"><span class="logo-mark">⌂</span>Unlock Home with Gary</a>
    <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="nav-links">☰</button>
    <ul class="nav-links" id="nav-links">
      <li class="has-menu"><a href="/buy-a-home-central-nj/"{cur(buy)}>Buy</a>{submenu(BUY_MENU)}</li>
      <li class="has-menu"><a href="/listing-agent-edison-metuchen-nj/"{cur(sell)}>Sell</a>{submenu(SELL_MENU)}</li>
      <li><a href="/about-gary-rollins/"{cur(['/about-gary-rollins/'])}>About Gary</a></li>
      <li><a href="/central-nj-real-estate-blog/"{' aria-current="page"' if path.startswith('/central-nj-real-estate-blog/') or re.match(r'^/20\d\d/', path) else ''}>Blog</a></li>
      <li><a class="btn" href="/contact/">Let's talk</a></li>
    </ul>
  </div>
</header>"""


FOOTER = f"""<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <a class="logo" href="/"><span class="logo-mark">⌂</span>Unlock Home with Gary</a>
        <p>Gary Rollins II is a full-time Realtor with Weichert Realtors, helping buyers and sellers in {TOWNS} and across Central New Jersey.</p>
        <ul>
          <li>📞 <a href="{TEL}">{PHONE}</a> · <a href="{WHATSAPP}">WhatsApp</a></li>
          <li>✉️ <a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>📍 Edison, New Jersey area</li>
          <li>▶️ <a href="{YOUTUBE}">YouTube: NJ Luxury Living</a> · <a href="{INSTAGRAM}">Instagram</a></li>
        </ul>
      </div>
      <div>
        <h4>Buying</h4>
        <ul>
          <li><a href="/buy-a-home-central-nj/">Buy a home</a></li>
          <li><a href="/first-time-home-buyers-nj/">First-time buyers</a></li>
          <li><a href="/homes-for-sale/">Search homes</a></li>
          <li><a href="/edison-nj-homes-for-sale/">Edison homes</a></li>
          <li><a href="/south-plainfield-nj-homes-for-sale/">South Plainfield homes</a></li>
          <li><a href="/piscataway-nj-homes-for-sale/">Piscataway homes</a></li>
          <li><a href="/middlesex-county-nj-homes-for-sale/">Middlesex County homes</a></li>
          <li><a href="/free-nj-home-buyer-checklist/">Free buyer checklist</a></li>
        </ul>
      </div>
      <div>
        <h4>Selling</h4>
        <ul>
          <li><a href="/listing-agent-edison-metuchen-nj/">Edison &amp; Metuchen listing agent</a></li>
          <li><a href="/south-plainfield-listing-agent/">South Plainfield listing agent</a></li>
          <li><a href="/home-valuation-central-nj/">Home valuation</a></li>
          <li><a href="/home-staging/">Home staging</a></li>
          <li><a href="/services-2/">All services</a></li>
          <li><a href="/free-nj-home-seller-checklist/">Free seller checklist</a></li>
          <li><a href="/about-gary-rollins/">About Gary</a> · <a href="/central-nj-real-estate-blog/">Blog</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year></span> Gary Rollins II · Weichert Realtors</span>
      <span>Equal Housing Opportunity</span>
    </div>
  </div>
</footer>"""

SCHEMA = json.dumps({
    "@context": "https://schema.org",
    "@type": "RealEstateAgent",
    "name": "Gary Rollins II, Weichert Realtors",
    "url": SITE + "/",
    "telephone": "+1-908-444-1700",
    "email": EMAIL,
    "image": SITE + HEADSHOT,
    "address": {"@type": "PostalAddress", "streetAddress": "230 Arlington Ave",
                "addressRegion": "NJ", "postalCode": "07080-3204", "addressCountry": "US"},
    "areaServed": ["Edison, NJ", "Metuchen, NJ", "South Plainfield, NJ", "Piscataway, NJ",
                   "New Brunswick, NJ", "Middlesex County, NJ"],
    "sameAs": [YOUTUBE, INSTAGRAM, WEICHERT],
})


def write(path, title, desc, body, schema=False, extra_head=""):
    canon = SITE + path
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <link rel="canonical" href="{canon}">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(desc)}">
  <meta property="og:url" content="{canon}">
  <meta property="og:type" content="website">
  <link rel="icon" href="/favicon.ico">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/assets/styles.css">
  {'<script type="application/ld+json">' + SCHEMA + '</script>' if schema else ''}{extra_head}
</head>
<body>
{header(path)}
<main>
{body}
</main>
{FOOTER}
<script src="/assets/site.js"></script>
</body>
</html>
"""
    from urllib.parse import unquote
    out = os.path.join(ROOT, unquote(path.strip("/")), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    PAGES.append(path)


PAGES = []

# ---------------------------------------------------------------- building blocks


def page_hero(eyebrow, h1, lead, buttons=""):
    return f"""<section class="page-hero">
  <div class="container">
    <span class="eyebrow">{eyebrow}</span>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
    {('<div class="btn-row">' + buttons + '</div>') if buttons else ''}
  </div>
</section>"""


def btn(href, label, style="", ext=False):
    t = ' target="_blank" rel="noopener"' if ext else ""
    return f'<a class="btn {style}" href="{href}"{t}>{label}</a>'


SEARCH_BTNS = btn(WEICHERT, "Browse homes on my Weichert site", ext=True) + btn("#search-form", "Request a personalized search", "btn-outline")


def cta(title="Let's talk about your next move",
        text="Have a question about buying, selling, or what your home is worth? Book a free 15-minute call or send me a message, and I'll personally follow up.",
        primary=None):
    primary = primary or btn(ZOOM, "Book a free 15-minute call", "btn-light", ext=True)
    return f"""<section class="cta-band">
  <div class="container cta-inner">
    <div>
      <h2>{title}</h2>
      <p>{text}</p>
    </div>
    <div class="btn-row" style="margin:0">
      {primary}
      <a class="btn btn-ghost" href="{TEL}">Call {PHONE}</a>
    </div>
  </div>
</section>"""


def faq(items):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)


def faq_section(items, title="Frequently asked questions", alt=True):
    return f"""<section{' class="section-alt"' if alt else ''}>
  <div class="container">
    <div class="section-head"><span class="eyebrow">Questions</span><h2>{title}</h2></div>
    {faq(items)}
  </div>
</section>"""


def contact_form(name, button="Send message", interest=None, message_ph="Tell me about your plans, timeline or questions...",
                 extra_fields="", phone_required=False):
    sel = ""
    if interest is not None:
        opts = [("buying", "Buying a home"), ("selling", "Selling a home"), ("both", "Buying and selling"),
                ("valuation", "A home valuation"), ("staging", "Home staging"), ("other", "Something else")]
        sel = '<div><label for="c-interest">I\'m interested in</label><select id="c-interest" name="interest">' + "".join(
            f'<option value="{v}"{" selected" if v == interest else ""}>{l}</option>' for v, l in opts) + "</select></div>"
    req = " required" if phone_required else ""
    return f"""<form name="{name}" method="POST" data-netlify="true" netlify-honeypot="bot-field">
  <input type="hidden" name="form-name" value="{name}">
  <p hidden><label>Leave this empty <input name="bot-field"></label></p>
  <div class="form-row">
    <div><label for="{name}-name">Name</label><input id="{name}-name" name="name" autocomplete="name" required></div>
    <div><label for="{name}-phone">Phone</label><input id="{name}-phone" name="phone" type="tel" autocomplete="tel"{req}></div>
  </div>
  <div><label for="{name}-email">Email</label><input id="{name}-email" name="email" type="email" autocomplete="email" required></div>
  {sel}{extra_fields}
  <div><label for="{name}-msg">Message</label><textarea id="{name}-msg" name="message" placeholder="{message_ph}"></textarea></div>
  <button class="btn" type="submit" data-label="{button}">{button}</button>
  <p class="form-note">Your information goes only to Gary and is never shared or sold.</p>
  <div class="form-success" role="status">Thank you! Gary will be in touch soon.</div>
</form>"""


def search_form_section(heading="Tell me about your home search"):
    return f"""<section class="section-alt" id="search-form">
  <div class="container split">
    <div>
      <span class="eyebrow">Personal help</span>
      <h2>{heading}</h2>
      <p class="lead">Share your preferred towns, budget, move date and any listings you've saved. I'll follow up with a practical next step, even if you're still comparing towns.</p>
      <p>Prefer to talk? Call or text <a href="{TEL}">{PHONE}</a>.</p>
    </div>
    <div class="card">{contact_form("home-search", "Send my search", message_ph="Towns, price range, bedrooms, move date, listing links...")}</div>
  </div>
</section>"""


def explore_buy():
    tiles = [
        ("/edison-nj-homes-for-sale/", "Edison homes", "Search by ZIP: 08817, 08820, 08837"),
        ("/south-plainfield-nj-homes-for-sale/", "South Plainfield homes", "Compare homes and plan showings"),
        ("/piscataway-nj-homes-for-sale/", "Piscataway homes", "Plus official research links"),
        ("/middlesex-county-nj-homes-for-sale/", "Middlesex County homes", "Compare towns across the county"),
        ("/middlesex-county-nj-condos-for-sale/", "Condos", "What to check beyond the price"),
        ("/middlesex-county-nj-townhomes-for-sale/", "Townhomes", "Floor plans, HOAs and upkeep"),
        ("/middlesex-county-nj-multifamily-homes-for-sale/", "Multifamily homes", "Two-family and investment properties"),
        ("/middlesex-county-nj-new-construction/", "New construction", "Compare what's really included"),
        ("/first-time-home-buyers-nj/", "First-time buyers", "The process, step by step"),
    ]
    return '<div class="link-grid">' + "".join(
        f'<a class="link-tile" href="{h}">{t}<small>{s}</small></a>' for h, t, s in tiles) + "</div>"


def explore_section(title="Explore towns and home types"):
    return f"""<section>
  <div class="container">
    <div class="section-head"><span class="eyebrow">Keep exploring</span><h2>{title}</h2></div>
    {explore_buy()}
  </div>
</section>"""


def two_col(eyebrow, title, left_html, right_html, alt=False):
    return f"""<section{' class="section-alt"' if alt else ''}>
  <div class="container grid-2">
    <div><span class="eyebrow">{eyebrow}</span><h2>{title}</h2>{left_html}</div>
    <div>{right_html}</div>
  </div>
</section>"""


def steps(items):
    return '<div class="steps">' + "".join(
        f'<div class="step"><div><h3>{t}</h3><p>{d}</p></div></div>' for t, d in items) + "</div>"


def checklist(items):
    return '<ul class="checklist">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def cards(items, cols="grid-3"):
    out = []
    for it in items:
        icon, title, text = it[:3]
        link = f'<a class="more" href="{it[3]}">{it[4]} →</a>' if len(it) > 3 else ""
        out.append(f'<div class="card"><div class="icon">{icon}</div><h3>{title}</h3><p>{text}</p>{link}</div>')
    return f'<div class="{cols}">' + "".join(out) + "</div>"


def checklist_promo():
    return f"""<section>
  <div class="container">
    <div class="section-head center"><span class="eyebrow">Free guides</span><h2>Free New Jersey buying &amp; selling checklists</h2>
    <p class="lead center">One-page checklists that walk you through every step, from preparation to closing, including NJ-specific steps like attorney review.</p></div>
    <div class="grid-2" style="gap:24px">
      <div class="card"><div class="icon">🔑</div><h3>Home Buyer Checklist</h3><p>Budget and pre-approval, offers, attorney review, inspections, appraisal and closing.</p><a class="more" href="/free-nj-home-buyer-checklist/">Get the buyer checklist →</a></div>
      <div class="card"><div class="icon">🏡</div><h3>Home Seller Checklist</h3><p>Preparation, pricing with comparable sales, disclosures, attorney review, inspections and closing costs.</p><a class="more" href="/free-nj-home-seller-checklist/">Get the seller checklist →</a></div>
    </div>
  </div>
</section>"""


# ================================================================ PAGES

# ---------------------------------------------------------------- Home
write("/", "Edison Realtor Gary Rollins II | Buy & Sell in Central NJ | Weichert",
      "Gary Rollins II of Weichert Realtors helps buyers and sellers in Edison, Metuchen, South Plainfield, Piscataway and Central New Jersey with pricing, staging, marketing and clear guidance to closing.",
      f"""<section class="hero">
  <div class="container hero-grid">
    <div>
      <span class="eyebrow">Edison Realtor · Weichert Realtors</span>
      <h1>Buy and sell in Central New Jersey with confidence.</h1>
      <p class="lead">I'm Gary Rollins, a full-time Realtor helping buyers and homeowners in Edison, Metuchen, South Plainfield, Piscataway and the surrounding communities. You get honest pricing advice, a clear plan, and someone in your corner from the first question to the closing table.</p>
      <div class="btn-row">
        {btn('/home-valuation-central-nj/', "What's my home worth?")}
        {btn('/buy-a-home-central-nj/', 'Get help buying', 'btn-outline')}
      </div>
      <div class="hero-badges">
        <span class="badge">e-PRO®</span><span class="badge">SRS · Seller Representative Specialist</span><span class="badge">ABR · Accredited Buyer's Representative</span>
      </div>
    </div>
    <div class="hero-side">
      <img class="headshot" src="{HEADSHOT}" alt="Gary Rollins II, Realtor with Weichert Realtors" width="250" height="312">
      <div><p class="name">Gary Rollins II</p><small>Weichert Realtors · Central New Jersey</small></div>
      <a href="{TEL}" class="btn btn-outline">📞 {PHONE}</a>
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">How I can help</span>
      <h2>Buying, selling, or just planning ahead</h2>
    </div>
    <div class="grid-3">
      <div class="card"><img class="card-img" src="/assets/img/buying.jpg" alt="Home for sale in Edison, NJ" loading="lazy"><h3>Buying</h3><p>Personal buyer representation from first search to closing, focused on Edison and the surrounding Central NJ neighborhoods.</p><a class="more" href="/buy-a-home-central-nj/">How I help buyers →</a></div>
      <div class="card"><img class="card-img" src="/assets/img/selling.jpg" alt="Bright kitchen in a move-in-ready Central New Jersey home" loading="lazy"><h3>Selling</h3><p>Full-service listing representation: pricing strategy, staging guidance, marketing and negotiation to get you the strongest result.</p><a class="more" href="/listing-agent-edison-metuchen-nj/">How I sell homes →</a></div>
      <div class="card"><img class="card-img" src="/assets/img/valuation.jpg" alt="Home valuation workspace overlooking an Edison neighborhood" loading="lazy"><h3>Free home valuation</h3><p>A data-backed estimate built from local sales, current competition and your home's own features, not an online guess.</p><a class="more" href="/home-valuation-central-nj/">Request a valuation →</a></div>
    </div>
  </div>
</section>

<section>
  <div class="container split">
    <div class="sticky">
      <span class="eyebrow">My selling plan</span>
      <h2>How I'll sell your Edison-area home</h2>
      <p class="lead">You'll know what happens before launch, while your home is on the market, and after you accept an offer. We tailor the plan to your property and agree on services and negotiable brokerage compensation before you commit.</p>
      <div class="btn-row">{btn('/listing-agent-edison-metuchen-nj/', 'See the full listing process')}{btn('/home-staging/', 'About home staging', 'btn-outline')}</div>
    </div>
    {steps([
        ("Understand your goals and price your home", "We start with your timeline and next move, then review comparable sales, current competition, condition and features to recommend a pricing strategy."),
        ("Prepare and stage with what you own", "I help you prioritize decluttering, furniture placement and presentation. Staging guidance using your own furnishings is included at no extra charge when you list with me."),
        ("Coordinate photography and marketing", "We agree on the marketing plan before launch: photography, MLS exposure, online distribution, social media, video, email promotion and open houses."),
        ("Review showings and feedback", "I coordinate showings, share feedback and activity, and we assess whether presentation, access, marketing or price needs attention."),
        ("Compare offers and negotiate", "We weigh price, financing, contingencies, concessions and timing. I negotiate on your instructions and work alongside your attorney."),
        ("Coordinate the path to closing", "I help manage inspections, appraisal and the final walkthrough, staying involved with your attorney, lender and closing team."),
    ])}
  </div>
</section>

<section class="section-alt">
  <div class="container grid-2">
    <img class="photo" src="/assets/img/1509-kenyon-ave.jpg" alt="Exterior of 1509 Kenyon Avenue in South Plainfield, with front entrance, landscaping and solar panels" loading="lazy">
    <div>
      <span class="eyebrow">Presentation example</span>
      <h2>1509 Kenyon Avenue, South Plainfield</h2>
      <p>A property I've represented as both listing agent and homeowner. This exterior photo shows buyers the front entrance, landscaping and overall layout before they ever book a visit.</p>
      <p>That's the goal for every listing: help buyers understand the space and its features online so the right people show up in person. For your home, we'll decide which features to highlight, what to prepare before photography, and how it all fits your marketing plan.</p>
      {btn('/listings/', 'See featured homes', 'btn-outline')}
    </div>
  </div>
</section>

<section>
  <div class="container grid-2">
    <div>
      <span class="eyebrow">Meet Gary</span>
      <h2>Local knowledge, straight answers, steady guidance</h2>
      <p>As a Weichert Realtor serving Edison and the surrounding Central New Jersey communities, I combine local market knowledge, professional training and plain-English advice to help buyers and sellers move forward with confidence.</p>
      <p>Before real estate, I built a career in leadership, negotiation and contract management, including federal government experience. That background shows up in how I handle contracts, timelines and the details that keep a sale on track.</p>
      <div class="btn-row">{btn('/about-gary-rollins/', "Read Gary's story")}{btn(YOUTUBE, 'Watch on YouTube', 'btn-outline', ext=True)}</div>
    </div>
    <div>
      <span class="eyebrow">Find your next home</span>
      <h2>Start your search</h2>
      <p>Browse current listings on my Weichert site, or explore guides for specific towns and home types.</p>
      {explore_buy()}
    </div>
  </div>
</section>
{checklist_promo()}
<section class="section-alt" id="contact">
  <div class="container split">
    <div>
      <span class="eyebrow">Contact Gary</span>
      <h2>Let's talk about your real estate goals</h2>
      <p class="lead">Share a few details and I'll personally follow up to answer questions, talk through options, or set up a consultation.</p>
      <ul class="contact-list">
        <li><span class="icon">📞</span><div><strong>Call or text</strong><a href="{TEL}">{PHONE}</a></div></li>
        <li><span class="icon">✉️</span><div><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li><span class="icon">📅</span><div><strong>Free 15-minute Zoom call</strong><a href="{ZOOM}" target="_blank" rel="noopener">Pick a time</a></div></li>
      </ul>
    </div>
    <div class="card">{contact_form('home-contact', interest='buying', phone_required=True)}</div>
  </div>
</section>""", schema=True)

# ---------------------------------------------------------------- About
write("/about-gary-rollins/", "About Gary Rollins II | Central NJ Realtor | Weichert Realtors",
      "Meet Gary Rollins II, a full-time Weichert Realtor serving Edison, South Plainfield, Metuchen and Central New Jersey. e-PRO, SRS and ABR designations.",
      f"""<section class="hero">
  <div class="container hero-grid">
    <div>
      <span class="eyebrow">About Gary Rollins</span>
      <h1>Your trusted Central New Jersey Realtor</h1>
      <p class="lead">Gary Rollins is a full-time Weichert Realtor serving Edison, South Plainfield, Metuchen and the surrounding Central New Jersey communities.</p>
      <div class="btn-row">{btn(ZOOM, 'Book a free 15-minute Zoom call', ext=True)}{btn(TEL, 'Call ' + PHONE, 'btn-outline')}</div>
    </div>
    <div class="hero-side"><img class="headshot" src="{HEADSHOT}" alt="Gary Rollins II, Weichert Realtors" width="250" height="312"></div>
  </div>
</section>

<section class="section-alt">
  <div class="container prose">
    <span class="eyebrow">In Gary's words</span>
    <h2>Why I do this work</h2>
    <p>Real estate is my passion, and what I enjoy most is helping homeowners reach their goals through a smooth, rewarding sale. Every home has a story, and every homeowner deserves a thoughtful strategy, excellent service, and the confidence of having the right professional by their side.</p>
    <p>My background is in leadership, negotiation and contract management, so I bring a strategic, detail-oriented approach to every transaction. I help homeowners across Central New Jersey position their properties for success through smart pricing, thoughtful marketing, skilled negotiation and clear communication from listing to closing.</p>
    <p>To me, luxury isn't a price point. It's the experience. Whether you're selling a longtime family home, downsizing, or starting your next chapter, you'll get personal service that reflects your goals and brings out the best in your property. From preparing your home for market to navigating offers and managing closing details, I work to keep the process informed, organized and as stress-free as possible.</p>
    <p>My goal is simple: help you get the most from your home, protect your interests, and move forward with confidence. I aim to make every client feel valued and every sale a positive experience.</p>
    <p><strong>Thinking about selling in Central New Jersey?</strong> I'd welcome the chance to talk through your goals and build a strategy around you and your property.</p>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head center"><span class="eyebrow">Training you can count on</span><h2>Credentials &amp; professional designations</h2></div>
    {cards([
        ("💻", "e-PRO®", "Certified in modern digital marketing, online advertising and secure communication, so your listing gets maximum exposure and you stay informed at every stage."),
        ("🏷️", "SRS: Seller Representative Specialist", "Trained to advocate for sellers: designing pricing and marketing strategies, managing negotiations, and navigating inspections and appraisals for the strongest possible outcome."),
        ("🔑", "ABR: Accredited Buyer's Representative", "Focused on representing buyers with care, from analyzing the market and refining your search to structuring offers, explaining contracts and guiding you to closing."),
    ])}
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="section-head center"><span class="eyebrow">Why work with Gary</span><h2>What clients can expect</h2></div>
    <div class="grid-2" style="gap:24px">
      <div class="card"><div class="icon">📍</div><h3>Deep local knowledge</h3><p>Gary serves Edison, South Plainfield, Metuchen and nearby communities, with a focus on Middlesex County, and brings practical insight into neighborhoods, schools, commuting and local trends.</p></div>
      <div class="card"><div class="icon">📋</div><h3>Process-driven and detail-oriented</h3><p>Drawing on his federal government experience, Gary is meticulous with contracts, timelines, disclosures and documentation. Clients value his clear explanations and his habit of heading off surprises early.</p></div>
      <div class="card"><div class="icon">🧭</div><h3>Calm, client-first guidance</h3><p>Gary listens carefully, communicates directly, and stays steady in competitive markets. The goal is to make a complex process feel manageable, so you always know what comes next.</p></div>
      <div class="card"><div class="icon">🏢</div><h3>Backed by Weichert Realtors</h3><p>As part of Weichert Realtors, Gary brings a proven brand, strong marketing platforms and a regional network to support clients before, during and after the sale.</p></div>
    </div>
  </div>
</section>
{cta('Ready to talk?', 'Have questions about buying or selling in Central New Jersey? Gary is happy to walk through your options and next steps.')}""", schema=True)

# ---------------------------------------------------------------- Services
write("/services-2/", "Real Estate Services in Central NJ | Gary Rollins II | Weichert",
      "Home selling and buying services from Gary Rollins II, Weichert Realtors, for Edison, Metuchen, South Plainfield, Piscataway, New Brunswick and Middlesex County.",
      page_hero("Services", "Real estate services for Central New Jersey",
                f"Buying or selling in Middlesex County? I'm Gary Rollins with Weichert Realtors, serving {TOWNS} and nearby towns with full-service representation from first conversation to closing.",
                btn('#sell', 'Selling services') + btn('#buy', 'Buying services', 'btn-outline')) + f"""
<section id="sell">
  <div class="container split">
    <div class="sticky">
      <span class="eyebrow">Sell my home</span>
      <h2>Sell your home in Central New Jersey</h2>
      <p class="lead">Selling starts with a plan built around your property, your timeline and your next move.</p>
      <p>Whether you're ready to list or just exploring what your home could sell for, I'll help you understand your options and pick practical next steps.</p>
      <div class="btn-row">{btn(ZOOM, 'Book a free 15-minute call', ext=True)}{btn('/free-nj-home-seller-checklist/', 'Free seller checklist', 'btn-outline')}</div>
      <p style="margin-top:1.5rem">Specialized pages: <a href="/listing-agent-edison-metuchen-nj/">Edison &amp; Metuchen listing agent</a> · <a href="/south-plainfield-listing-agent/">South Plainfield listing agent</a> · <a href="/home-valuation-central-nj/">home valuation</a> · <a href="/home-staging/">home staging</a></p>
    </div>
    <div class="card">
      <h3>My listing services include</h3>
      {checklist([
          "Personalized home valuation and pricing guidance based on comparable sales, current competition, condition and your home's unique features",
          "Preparation recommendations to prioritize repairs, decluttering, curb appeal and presentation",
          "Complimentary staging guidance using your existing furnishings when you list with me",
          "Coordinated photography and property descriptions that highlight your home's strongest features",
          "A tailored marketing plan that can include MLS exposure, online distribution, social media, video, email promotion and open houses",
          "Showing coordination, buyer feedback and clear updates on how your listing is performing",
          "Offer evaluation and negotiation on price, financing, contingencies, concessions and closing timelines",
          "Coordination with your attorney and other professionals from accepted offer through closing",
          "Guidance if you're relocating or coordinating a sale with your next purchase",
      ])}
    </div>
  </div>
</section>
<section class="section-alt" id="buy">
  <div class="container split">
    <div class="sticky">
      <span class="eyebrow">Home buying</span>
      <h2>Buy a home in Central New Jersey</h2>
      <p class="lead">The right home fits your budget, your daily routine and your long-term goals, not just the listing photos.</p>
      <p>My approach is practical: explore the neighborhood, test your commute, understand the costs, and ask questions before you decide. Whether it's your first home, a bigger space, a downsize or a relocation, I'm here to help you find a home that works for the way you live.</p>
      <div class="btn-row">{btn(ZOOM, 'Book a free 15-minute call', ext=True)}{btn('/free-nj-home-buyer-checklist/', 'Free buyer checklist', 'btn-outline')}</div>
    </div>
    <div class="card">
      <h3>My buying services include</h3>
      {checklist([
          "A free buyer consultation on your goals, budget, timeline and must-haves",
          "Help preparing for your search, including mortgage pre-approval and lender introductions if needed",
          "A personalized home search and listing alerts based on your preferences",
          "Local insight into neighborhoods, commuting, amenities and property types",
          "Private showings and help evaluating each home's layout, condition and potential",
          "Comparable sales analysis so you can judge asking prices and make informed offers",
          "Offer preparation and negotiation on price, contingencies, seller concessions and timing",
          "Clear explanations of buyer representation, negotiable brokerage compensation and potential out-of-pocket costs before you commit",
          "Coordination with your attorney, lender, inspector and other professionals",
          "Guidance through inspections, appraisal, the final walkthrough and closing",
          "Relocation help for buyers moving to Central New Jersey",
      ])}
    </div>
  </div>
</section>
{explore_section('Explore buyer services and homes for sale')}
{cta()}""")

# ---------------------------------------------------------------- Buy a home
write("/buy-a-home-central-nj/", "Buy a Home in Central NJ | Gary Rollins II | Weichert Realtors",
      "Buy a home in Edison, Metuchen, South Plainfield, Piscataway, New Brunswick and Central New Jersey with Gary Rollins II of Weichert Realtors.",
      page_hero("For buyers", "Buy a home in Central New Jersey",
                f"Your next home should fit your daily life as well as your budget. I'm Gary Rollins with Weichert Realtors, helping buyers explore {TOWNS} and the surrounding communities.",
                SEARCH_BTNS) + f"""
<section>
  <div class="container grid-2">
    <div>
      <span class="eyebrow">How it works</span>
      <h2>From first conversation to closing day</h2>
      <p class="lead">Wherever you are in the process, even if you're still comparing towns, we'll find a sensible next step without assuming you're ready to make an offer.</p>
    </div>
    {steps([
        ("Build a search around your next move", "A free buyer consultation covers your timing, preferred towns, price range, space needs, and what you'd trade for the right location. If you're also selling, we'll plan how both moves fit together."),
        ("Look beyond bedroom counts", "Bring your commute destinations, parking needs, accessibility preferences, outdoor-space priorities and comfort level with renovations. I'll turn those into a focused search."),
        ("Tour and compare with purpose", "I coordinate private showings and help you compare layout, visible condition, location and asking price."),
        ("Make an informed offer", "We review relevant comparable sales and the terms that matter to you. You'll get a clear explanation of buyer representation, negotiable brokerage compensation and potential out-of-pocket costs before you commit."),
        ("Stay organized through closing", "After your offer is accepted, I help coordinate communication and access for inspections, the appraisal, the final walkthrough and closing preparations. Your lender, attorney and inspector advise within their own roles."),
    ])}
  </div>
</section>
{search_form_section()}
{explore_section()}
{faq_section([
    ("Can you help if I'm buying my first home?", "Yes. We'll walk through the search, showings, offer and closing at a pace that helps you understand each decision. See my <a href='/first-time-home-buyers-nj/'>first-time buyer guide</a>."),
    ("Can I browse before scheduling a consultation?", f"Absolutely. Use my <a href='{WEICHERT}' target='_blank' rel='noopener'>Weichert property search</a>, then send me the addresses or listing links you want to discuss."),
    ("I'm still choosing between towns. Is it too early to reach out?", "Not at all. We can start with your routine, budget and space needs, then narrow down the towns worth touring."),
], alt=False)}
{cta()}""")

# ---------------------------------------------------------------- First-time buyers
write("/first-time-home-buyers-nj/", "First-Time Home Buyers in Central NJ | Gary Rollins II",
      "First-time home buyer help in Central New Jersey from Gary Rollins II, Weichert Realtors. Understand each step, from lender conversations to closing.",
      page_hero("First-time buyers", "Buying your first home in Central New Jersey",
                "You don't need to know every real estate term before you start. I'm Gary Rollins with Weichert Realtors, and I help first-time buyers break the process into clear steps and prepare for each decision ahead.",
                SEARCH_BTNS) + f"""
<section>
  <div class="container grid-2">
    <div>
      <span class="eyebrow">Your roadmap</span>
      <h2>What to expect, step by step</h2>
      <p class="lead">Tell me what you've already learned and which parts feel unclear. We'll start there.</p>
    </div>
    {steps([
        ("Start with a conversation and a realistic search", "We'll talk through your goals, timing, preferred towns and what you need from your first home. If you haven't spoken with a lender yet, we can discuss that next step and introductions."),
        ("Understand the full cost", "Ask your lender to explain payment estimates, financing options and the cash you'll need. The asking price is only one part of planning a purchase."),
        ("Prepare before you make an offer", "I help you choose properties, coordinate showings and evaluate each home's layout, condition and fit. We'll review comparable sales and talk through the offer process before a deadline makes it feel rushed."),
        ("Know how we'll work together", "Before you commit, we'll cover buyer representation, negotiable brokerage compensation and potential out-of-pocket costs. Bring questions at any stage."),
        ("Navigate offer to closing", "After an accepted offer there are still appointments, documents and decisions. Your attorney, lender and inspector each have a role. I coordinate communication, access, inspection scheduling and the walkthrough, so you always have someone to call."),
    ])}
  </div>
</section>
<section class="section-alt">
  <div class="container prose">
    <span class="eyebrow">Assistance programs</span>
    <h2>Questions about first-time buyer programs</h2>
    <p>If you'd like to explore assistance programs, ask a participating lender to confirm current availability, eligibility and conditions. Don't build your budget around a benefit that hasn't been confirmed.</p>
    <p>A good starting point is my <a href="/2026/10/31/new-jersey-down-payment-help-explained/">New Jersey down payment assistance overview</a>, which lists programs worth discussing with your lender.</p>
    <p>Also helpful: <a href="/free-nj-home-buyer-checklist/">the free NJ home buyer checklist</a>.</p>
  </div>
</section>
{search_form_section()}
{faq_section([
    ("Do I need to choose a town before contacting you?", "No. We can begin with your routine, space needs and budget, then identify the places worth exploring."),
    ("Can you guarantee financing or assistance?", "No. Lenders and program administrators decide eligibility and terms. My role is to help with your property search and the real estate transaction."),
], alt=False)}
{cta()}""")

# ---------------------------------------------------------------- Homes for sale
write("/homes-for-sale/", "Search Homes for Sale in Central NJ | Gary Rollins II",
      "Search homes for sale in Edison, Metuchen, South Plainfield, Piscataway, New Brunswick and Central New Jersey, or request a personalized search from Gary Rollins II.",
      page_hero("Home search", "Search homes for sale in Central New Jersey",
                f"Ready to start looking? Browse homes on my Weichert property search, or tell me what you need and I'll help focus the search. I serve buyers across {TOWNS} and the surrounding communities.",
                SEARCH_BTNS) + f"""
<section>
  <div class="container grid-2">
    <div>
      <span class="eyebrow">How to search</span>
      <h2>Browse on my Weichert site</h2>
      <p>The property search button opens my separate Weichert website. Enter your preferred town or area and use the price, bedroom and property-type filters there.</p>
      <p>Found something you like? Send me the address or listing link. I'll confirm it's still available, review the details with you, and arrange a showing.</p>
      {btn(WEICHERT, 'Open the property search', ext=True)}
    </div>
    <div>
      <span class="eyebrow">Get more from showings</span>
      <h2>Turn your shortlist into a showing plan</h2>
      <p>For each home, note why it interests you and what the listing doesn't answer. That helps us compare homes consistently and use showing time well.</p>
      <p>My buyer services include a personalized search and listing alerts. We start with a few practical priorities and refine as you learn what matters during showings. Before you offer, we'll review comparable sales and discuss price, timing and terms, and I'll explain buyer representation and negotiable compensation before you commit.</p>
    </div>
  </div>
</section>
{explore_section('Choose a starting point')}
{search_form_section('Request a personalized search')}
{faq_section([
    ("Does this site show a live MLS feed?", "Property browsing happens on my linked Weichert website. This site connects you to that search and to personal help from me."),
    ("Can I ask about a home I found on another website?", "Yes. Send me the address or listing link and tell me what you'd like to know or when you'd like to see it."),
], alt=False)}""")

# ---------------------------------------------------------------- Edison
EDI = "https://gary-rollinsii.weichert.com/areas/"
write("/edison-nj-homes-for-sale/", "Edison, NJ Homes for Sale | Search by ZIP | Gary Rollins II",
      "Search Edison, NJ homes for sale by ZIP code (08817, 08820, 08837) and get local help comparing homes, commutes and costs from Gary Rollins II, Weichert Realtors.",
      page_hero("Edison, NJ", "Edison, NJ homes for sale",
                "Start with current listings on my Weichert site, then use the ZIP code links to focus on the parts of Edison you'd like to tour. I'll help you check availability and build a shortlist around your budget and commute.",
                btn(EDI + 'edison+twp/nj', 'Browse Edison Township homes', ext=True) + btn(EDI + 'edison/nj', 'Browse Edison listings', 'btn-outline', ext=True)) + f"""
<section>
  <div class="container">
    <p class="note">My Weichert site groups listings under both "Edison" and "Edison Twp." Check both for the fullest picture, or pick a ZIP code below.</p>
    <div class="section-head"><span class="eyebrow">By ZIP code</span><h2>Search Edison homes by ZIP</h2></div>
    <div class="grid-3">
      <div class="card"><div class="icon">08817</div><h3>08817</h3><p>Compare the trip from each address to Edison Station and Route 27 if either is part of your commute.</p><a class="more" href="{EDI}08817/nj" target="_blank" rel="noopener">See 08817 homes →</a></div>
      <div class="card"><div class="icon">08820</div><h3>08820</h3><p>Looking near Oak Tree Road? Test how long it takes to reach Metropark Station in neighboring Iselin.</p><a class="more" href="{EDI}08820/nj" target="_blank" rel="noopener">See 08820 homes →</a></div>
      <div class="card"><div class="icon">08837</div><h3>08837</h3><p>Check how close each home puts you to Roosevelt Park, Menlo Park Mall and the Route 1 stops you use most.</p><a class="more" href="{EDI}08837/nj" target="_blank" rel="noopener">See 08837 homes →</a></div>
    </div>
  </div>
</section>
<section class="section-alt">
  <div class="container prose">
    <span class="eyebrow">Before you tour</span>
    <h2>How to compare two Edison homes</h2>
    <h3>Test the commute</h3>
    <p>Take a practice trip from each address at the hours you'd really leave for work. Edison Station and Metropark are both on NJ TRANSIT's Northeast Corridor line. Include parking or drop-off time, and check the schedule for the trip home.</p>
    <h3>Check the home and the monthly costs</h3>
    <p>For a detached home, look at the driveway, the layout, and the age of the roof and major systems. For a condo or townhouse, ask about association dues, what they cover, and whether an assessment is planned. Use the current tax bill for each address when comparing monthly costs.</p>
    <h3>Map your everyday life</h3>
    <p>If outdoor space matters, add Roosevelt Park or an Edison entrance to the Middlesex Greenway to your tour route, and see how errands and drives fit into a normal day.</p>
    <p>Learn more: <a href="/2026/10/26/best-neighborhoods-in-edison/">Edison neighborhoods guide</a> · <a href="/2026/10/17/edison-station-commute/">Edison Station commute</a> · <a href="/free-nj-home-buyer-checklist/">free NJ buyer checklist</a> · <a href="/middlesex-county-nj-homes-for-sale/">other Middlesex County towns</a></p>
  </div>
</section>
{search_form_section('Request an Edison home search or showing')}""")

# ---------------------------------------------------------------- South Plainfield homes
write("/south-plainfield-nj-homes-for-sale/", "South Plainfield, NJ Homes for Sale | Gary Rollins II",
      "Find South Plainfield, NJ homes for sale and get help comparing properties, planning showings and evaluating prices with Gary Rollins II, Weichert Realtors.",
      page_hero("South Plainfield, NJ", "South Plainfield, NJ homes for sale",
                "Looking for a home in South Plainfield? I'll help you compare available properties, organize showings, and see how each home fits your plans.",
                SEARCH_BTNS) + f"""
<section>
  <div class="container">
    {cards([
        ("🎯", "Make your search specific", "Share your price range, move date, bedroom needs, parking requirements and preferred style. We'll focus on homes that meet your priorities instead of chasing every new listing. Considering Edison, Piscataway or Metuchen too? We can compare real properties across towns."),
        ("👀", "Look beyond the listing photos", "At showings, consider the floor plan, storage, stairs, outdoor space and any work the home may need. Drive the surrounding streets and test your important trips at the times you'd travel. Confirm school assignments directly with the district."),
        ("🔁", "Buying and selling at once", "If you already own a home, your sale and purchase need to line up. I'll help you plan showing schedules, preparation and the order of your next steps. My <a href='/south-plainfield-listing-agent/'>South Plainfield listing page</a> covers the selling side."),
    ])}
  </div>
</section>
{search_form_section()}
{faq_section([
    ("How can I see available South Plainfield homes?", f"Open my <a href='{WEICHERT}' target='_blank' rel='noopener'>Weichert search</a> and enter South Plainfield. Send me the homes you want to see and I'll confirm availability and arrange showings."),
    ("Can you help me compare asking prices?", "Yes. We'll review relevant comparable sales and differences in condition, size and location before discussing an offer."),
    ("Why South Plainfield?", "Read my take in <a href='/2026/10/17/why-south-plainfield-nj/'>Why South Plainfield, NJ</a>."),
], alt=False)}""")

# ---------------------------------------------------------------- Piscataway
write("/piscataway-nj-homes-for-sale/", "Piscataway, NJ Homes for Sale | Gary Rollins II",
      "Search Piscataway, NJ homes for sale, plus official research links for taxes, flood risk, zoning and schools. Local buyer help from Gary Rollins II, Weichert Realtors.",
      page_hero("Piscataway, NJ", "Piscataway, NJ homes for sale",
                "Start on my Weichert agent site and select Piscataway, NJ to browse homes, townhouses and condos. Then use the research links below to dig into any address that catches your eye. I'll help you compare homes and plan showings.",
                btn(WEICHERT, 'Browse homes on my Weichert site', ext=True) + btn('#search-form', 'Request a personalized search', 'btn-outline')) + f"""
<section>
  <div class="container">
    <p class="note">The button opens my Weichert agent homepage. Choose Piscataway, NJ in the search there.</p>
    {cards([
        ("🧭", "Compare what affects daily life", "Tell me where you travel for work, how much space you need, and whether parking, a home office, outdoor space or low maintenance matters most. Weighing attached and detached homes? We'll compare costs, shared spaces and upkeep property by property."),
        ("📅", "Choose showings with a purpose", "Save addresses and listing links with a note on why each stands out. I'll build a showing plan and list questions to raise. At visits, look at storage, access, light, layout, condition and surroundings, and check your own routes from each address."),
        ("🔍", "Investigate before you offer", "We'll compare recent sales, see how the price fits the home's features and condition, and weigh competition and timing. I'll help you research taxes, assessments, flood exposure, open permits, additions, HOA rules, solar agreements, disclosures and visible repairs, and verify with the right officials and professionals."),
    ])}
  </div>
</section>
<section class="section-alt">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Do your homework</span><h2>Official Piscataway property research resources</h2>
    <p class="lead">Public databases may not reflect recent changes, so confirm important details with the responsible office before relying on them.</p></div>
    <ul class="resource-list">
      <li><a href="https://www.state.nj.us/treasury/taxation/lpt/TaxListSearchPublicWebpage.shtml" target="_blank" rel="noopener">New Jersey property tax and assessment information</a><br>Parcel information, assessed values and reported taxes. Verify the current bill with the Township.</li>
      <li><a href="https://www.piscatawaynj.org/" target="_blank" rel="noopener">Piscataway Township</a><br>Municipal offices for tax bills, assessments, permits, zoning and local services.</li>
      <li><a href="https://www.middlesexcountynj.gov/government/departments/county-clerk" target="_blank" rel="noopener">Middlesex County Clerk land records</a><br>Recorded deeds and land records. A professional title search is a separate step.</li>
      <li><a href="https://dep.nj.gov/floodresilience/" target="_blank" rel="noopener">NJDEP flood risk information</a><br>Flood-risk mapping and seller disclosure guidance for a specific property.</li>
      <li><a href="https://www.piscatawayschools.org/" target="_blank" rel="noopener">Piscataway Township Schools</a><br>Verify school assignments and enrollment by address.</li>
      <li><a href="https://ecode360.com/PI0430" target="_blank" rel="noopener">Piscataway Township code &amp; zoning ordinance</a><br>Local zoning rules. Confirm permitted uses or planned changes with the zoning office.</li>
    </ul>
    <p class="note">School assignments should always be confirmed directly with the district.</p>
  </div>
</section>
{search_form_section()}
{faq_section([
    ("Can I include neighboring towns in my search?", "Yes. Tell me which towns to compare, and we'll apply the same priorities across your search."),
    ("How do I request a showing?", "Send the address or listing link, your preferred times, and whether you've already talked with a lender."),
], alt=False)}""")

# ---------------------------------------------------------------- Middlesex homes
write("/middlesex-county-nj-homes-for-sale/", "Middlesex County, NJ Homes for Sale | Gary Rollins II",
      "Compare Middlesex County, NJ towns, property types and homes for sale with Gary Rollins II, Weichert Realtors. Edison, Metuchen, South Plainfield, Piscataway and New Brunswick.",
      page_hero("Middlesex County, NJ", "Middlesex County, NJ homes for sale",
                "Middlesex County gives buyers lots of ways to approach a Central New Jersey move. I'll help you compare towns, property types and individual homes, with your needs at the center of the search.",
                SEARCH_BTNS) + f"""
<section>
  <div class="container">
    {cards([
        ("📍", "Start with towns and priorities", f"My buyer services cover {TOWNS}. We'll begin with places that fit your routine and widen the search only when there's a reason. Tell me your budget, timing, space, commute and parking or outdoor preferences. Still deciding? Read my <a href='/2026/10/26/best-towns-in-middlesex-county-nj/'>best towns in Middlesex County</a> guide."),
        ("🏘️", "Compare property types first", "Detached homes, condos, townhomes, multifamily and new construction each raise different questions. Review the full ownership picture for each: taxes, insurance estimates, association charges and maintenance. Ask your lender about financing for the specific property."),
        ("📝", "From browsing to a shortlist", f"Browse Middlesex County on my <a href='{WEICHERT}' target='_blank' rel='noopener'>Weichert search</a>, then send me the listings you like. I'll confirm details, coordinate showings and review comparable sales before you decide to offer. A free buyer consultation helps if your plans are still taking shape."),
    ])}
  </div>
</section>
{explore_section('Explore Middlesex County by town and home type')}
{search_form_section()}
{faq_section([
    ("Should I search the whole county?", "You can start broad, then narrow around your price range, travel needs and property priorities. A shortlist of towns usually makes showings more productive."),
    ("Do you help with both buying and selling?", "Yes. My <a href='/services-2/'>services</a> and <a href='/home-valuation-central-nj/'>home valuation</a> pages cover the selling side, and we can plan how a sale and purchase fit together."),
], alt=False)}""")


# ---------------------------------------------------------------- property type pages
def type_page(path, title, desc, eyebrow, h1, lead, card_items, faqs):
    write(path, title, desc, page_hero(eyebrow, h1, lead, SEARCH_BTNS) + f"""
<section><div class="container">{cards(card_items)}</div></section>
{search_form_section()}
{faq_section(faqs, alt=False)}
{explore_section()}""")


type_page("/middlesex-county-nj-condos-for-sale/", "Middlesex County, NJ Condos for Sale | Gary Rollins II",
          "Search Middlesex County, NJ condos for sale and learn what to check beyond the price: dues, rules, assessments and access. Help from Gary Rollins II, Weichert Realtors.",
          "Condos", "Middlesex County, NJ condos for sale",
          "A good condo search looks at the unit and the ownership arrangement around it. I help Middlesex County buyers evaluate available condos and prepare the right questions before deciding.",
          [("🛋️", "Find a unit that fits your routine", "Start with your towns, budget and space needs. Think about stairs or elevators, parking, storage, outdoor areas, and whether you need a room for work or guests. At showings, notice the layout, shared areas, sound, light, and the path from parking to your door."),
           ("📑", "Compare association details too", "Request the association information and review it with your attorney and lender: dues and what they cover, maintenance responsibilities, rules and any reported assessments. If pets, renting, renovations or parking matter, confirm the rules first, because they vary by community."),
           ("✅", "Build a focused shortlist", f"Share your towns, bedroom count, price range and access needs. I'll help compare candidates, arrange showings and review sales when you find a fit. Or browse condos yourself on my <a href='{WEICHERT}' target='_blank' rel='noopener'>Weichert search</a>.")],
          [("Are condo dues included in the asking price?", "No. The asking price and recurring association charges are separate. Confirm the charges, and what they cover, for every property you consider."),
           ("Is a townhome always different from a condo?", "Not necessarily. A building's appearance doesn't establish its legal ownership structure. Review the property documents and maintenance responsibilities.")])

type_page("/middlesex-county-nj-townhomes-for-sale/", "Middlesex County, NJ Townhomes for Sale | Gary Rollins II",
          "Search Middlesex County, NJ townhomes for sale. Compare floor plans, HOA arrangements and maintenance with help from Gary Rollins II, Weichert Realtors.",
          "Townhomes", "Middlesex County, NJ townhomes for sale",
          "Townhomes offer a different balance of interior space, outdoor areas and maintenance. I help Middlesex County buyers compare the details that make a particular townhome work for them.",
          [("📐", "Match the floor plan to how you live", "How many levels will you use daily? Where are the bedrooms? How do the entry, garage, kitchen and living areas connect? Two homes with the same bedroom count can live very differently. Check storage, laundry, parking and outdoor space too."),
           ("🔧", "Know what you own and maintain", "\"Townhome\" describes a style, not an ownership setup. Review the documents for each property with your attorney. Where there's an association, confirm dues, services, rules, assessments, and who handles roofs, siding, landscaping and shared areas."),
           ("🎯", "Search with clear priorities", f"Tell me your towns, budget, bedrooms and any garage, access or outdoor needs. We'll build a shortlist and schedule private showings. Browse on my <a href='{WEICHERT}' target='_blank' rel='noopener'>Weichert search</a> and send me links anytime.")],
          [("Does every townhome have an HOA?", "No single arrangement applies to every property. Check the ownership documents and any association requirements for the home you're considering."),
           ("Can you help compare a townhome and a detached home?", "Yes. We'll compare layout, price, recurring charges, outdoor space and maintenance around your priorities.")])

type_page("/middlesex-county-nj-multifamily-homes-for-sale/", "Middlesex County, NJ Multifamily Homes for Sale | Gary Rollins II",
          "Search Middlesex County, NJ multifamily and two-family homes for sale with Gary Rollins II, Weichert Realtors. Know what to verify before you buy.",
          "Multifamily", "Middlesex County, NJ multifamily homes for sale",
          "Buying a multifamily home means looking closely at how the property is set up and how you plan to use it. I help Middlesex County buyers find candidates and organize the questions that matter.",
          [("🏠", "Start with how you'll use it", "Will you live in one unit, or buy purely as a rental? Share your goals, towns, budget and unit count. Your plans shape what your lender, attorney and other professionals need to review, while I run the property search."),
           ("🔎", "Look at the building and each unit", "Check entrances, layouts, parking, storage, utilities and visible condition. Ask about occupancy, leases, maintenance and building systems. Confirm the permitted use and unit count with the municipality. A listing description isn't proof every unit is legal."),
           ("📄", "Review documents, not projections", "Ask for leases, expense records and other property information, and have your professionals review them. I don't promise rental income or returns. My role is finding properties, coordinating showings, comparing sales and guiding the transaction.")],
          [("Can you help me find a two-family property?", "Yes. Tell me the towns, price range and unit configuration you want, and I'll focus the search."),
           ("Can I assume a property is approved for the advertised number of units?", "No. Confirm permitted use and unit count through municipal records and professional review before relying on it.")])

type_page("/middlesex-county-nj-new-construction/", "New Construction Homes in Middlesex County, NJ | Gary Rollins II",
          "Compare new construction homes in Middlesex County, NJ with buyer representation from Gary Rollins II, Weichert Realtors. Know what's included before you sign.",
          "New construction", "New construction homes in Middlesex County, NJ",
          "Buying new is about more than picking a floor plan. I help Middlesex County buyers compare newly built homes and organize questions about the property, included features and the purchase process.",
          [("🏗️", "Compare what the price includes", "Model homes and marketing images often show upgrades that aren't included. Request specs for the actual home or plan, and get written details on what's included versus extra before comparing two advertised prices."),
           ("⏱️", "Discuss timing and representation early", "If the home isn't finished, ask about the schedule, remaining work, selection deadlines and how changes or delays are handled. Review the contract with your attorney. <strong>Contact me before your first builder visit</strong> if you want representation, since builder registration rules vary."),
           ("🧾", "Keep the review specific", "New homes still deserve careful review. Ask your professionals about inspections, documents, financing, warranties and closing requirements. Tell me your towns, budget, move date and whether you'd consider a home still under construction.")],
          [("Are the model-home finishes always included?", "No. Ask for the included-features list and written pricing for any upgrades on the specific property."),
           ("Can you help me compare new and existing homes?", "Yes. We'll compare actual candidates on layout, condition, location, timing and the questions each purchase raises.")])

# ---------------------------------------------------------------- Edison & Metuchen listing agent
write("/listing-agent-edison-metuchen-nj/", "Edison NJ Listing Agent | Gary Rollins II | Weichert Realtors",
      "Edison and Metuchen NJ listing agent Gary Rollins II of Weichert Realtors: pricing from local comparable sales, free staging guidance, marketing, negotiation and coordination to closing.",
      page_hero("Edison &amp; Metuchen listing agent", "Sell your Edison or Metuchen home with a clear plan",
                "You deserve to know exactly what your listing agent will do before you sign. Here's my 11-step process, from comparable sales and a market-supported price to staging, marketing, negotiation and closing.",
                btn('/home-valuation-central-nj/', 'Request a free home valuation') + btn(ZOOM, 'Schedule a free 15-minute seller call', 'btn-outline', ext=True)) + f"""
<section>
  <div class="container split">
    <div class="sticky">
      <img class="headshot" src="{HEADSHOT}" alt="Gary Rollins, Weichert Realtors, Edison listing agent" width="250" height="312" style="max-width:200px;margin-bottom:24px">
      <span class="eyebrow">My approach</span>
      <h2>A plan built around your home and your goals</h2>
      <p>I help homeowners in Edison, Metuchen and the surrounding Central New Jersey communities prepare their homes, set a pricing strategy, market to buyers and handle every detail from listing through closing.</p>
      <p>All brokerage compensation is negotiable and discussed before you sign.</p>
    </div>
    <div class="prose">
      <h3>1. Understand your goals and your next move</h3>
      <p>Before recommending a price or discussing photos, I want to know what a successful sale means to you. Are you relocating, buying, or downsizing? Do you need a specific closing date? In our first conversation we'll cover:</p>
      <ul><li>Your ideal listing and moving dates</li><li>Your expectations for the sale</li><li>Mortgage payoff or financial considerations to plan around</li><li>Improvements, condition and known issues</li><li>Whether the sale must line up with another purchase</li><li>How showings will work around your household, pets and schedule</li></ul>
      <p>I'll also explain the proposed services, marketing plan, negotiable compensation and agreement terms so you understand the relationship before committing.</p>

      <h3>2. Walk through your home together</h3>
      <p>We'll look at presentation, layout, condition, natural light, storage and outdoor spaces, and talk about what makes your home distinctive and what buyers will ask. It's also the time to gather details on renovations, permits, equipment and warranties. Accurate information makes a better listing and flags anything to clarify with your attorney.</p>
      <p class="note">My view: not every seller needs a major renovation. Often cleaning, paint touch-ups, furniture placement and better lighting matter more than expensive upgrades. I'll help you spend your time and money where it counts.</p>

      <h3>3. Study your competition</h3>
      <p>Your asking price should be backed by evidence. I'll prepare a comparative market analysis using recent sales, active competition and other market data, adjusting for condition, size, layout, lot, location and features. <a href="/home-valuation-central-nj/">More on my valuation process.</a></p>
      <p><strong>Edison:</strong> look beyond a township-wide average. I'll evaluate the homes most relevant to yours, considering factors like proximity to Edison Station or Metropark, major roads, surrounding development, lot and the style and condition of competing homes. (School assignments should be confirmed with official sources.) See my <a href="/2026/10/26/best-neighborhoods-in-edison/">Edison neighborhoods guide</a>.</p>
      <p><strong>Metuchen:</strong> I'll look closely at proximity to downtown and the train, parking, outdoor space, updates, and each home's character and condition. A renovated older home and one needing major work call for different comparisons, even next door.</p>
      <p>Edison and Metuchen aren't interchangeable markets, and I'll always show you the evidence behind my recommendation.</p>

      <h3>4. Create a preparation and staging plan</h3>
      <p>Your plan may include decluttering counters, closets and storage; deep cleaning and addressing odors; paint touch-ups; selected minor repairs; better lighting; rearranging furniture; tidying landscaping and the entrance; and preparing patios and decks.</p>
      <p>When you list with me, <a href="/home-staging/">staging guidance using your own furnishings</a> is complimentary. Any extra services or purchases are discussed separately before you decide.</p>

      <h3>5. Prepare your listing materials</h3>
      <p>Buyers usually meet your home online first. I'll coordinate the photography and content in our agreed plan, help prepare each room before the shoot, and write a description that highlights what matters, like an updated kitchen, flexible space, outdoor improvements, storage or location. Accuracy comes first, so what buyers see online matches what they find in person.</p>

      <h3>6. Launch with a coordinated marketing plan</h3>
      <p>Before launch we'll review the details, price, showing setup and marketing. Your plan can include:</p>
      <ul><li>MLS exposure and online distribution through participating platforms</li><li>Photography and an informative property description</li><li>Social media promotion</li><li>Property video or short-form content</li><li>Email promotion</li><li>Outreach to agents working with buyers</li><li>Open houses when they suit your home and schedule</li></ul>
      <p>We agree on what's included rather than assuming every option fits every home. Short on time? Read <a href="/2026/11/01/how-to-sell-a-house-fast-in-new-jersey/">how to sell a house fast in New Jersey</a>.</p>

      <h3>7. Coordinate showings</h3>
      <p>We'll set showing instructions that balance buyer access with your daily life, covering notice, pets, valuables and preparation. Open houses are planned in advance. I'll gather feedback and help you tell one buyer's taste apart from a pattern worth acting on.</p>

      <h3>8. Review activity and adjust when the evidence supports it</h3>
      <p>We'll agree up front on how we'll communicate and review progress. If interest is softer than expected, we'll look at price versus competition, presentation online and in person, showing availability, condition, and new listings or sales that change the picture. You deserve a direct conversation when something needs attention.</p>

      <h3>9. Evaluate offers beyond the price</h3>
      <p>The highest price isn't always the best fit. We'll review price and deposit, financing and documentation, inspection and appraisal contingencies, any home-sale contingency, requested concessions or compensation, closing date, included or excluded items, and other terms. I negotiate on your instructions while your attorney advises on legal terms.</p>

      <h3>10. Coordinate the contract, inspections and appraisal</h3>
      <p>I stay involved through attorney review, inspections, financing and appraisal, coordinating access and communication and tracking progress. If an inspection or appraisal raises an issue, I'll explain your options and work with your attorney on a response. No agent can remove every uncertainty, but I'll keep you informed and help you handle issues as they come.</p>

      <h3>11. Prepare for the final walkthrough and closing</h3>
      <p>Depending on your contract, that may include confirming agreed repairs and paperwork, coordinating access, reviewing move-out timing, preparing for the walkthrough, gathering keys, remotes and manuals, and confirming what stays and what goes. Your attorney and closing team handle the legal and settlement details. I stay available through the handoff.</p>

      <h3>What sellers should expect from a listing agent</h3>
      <p>You should understand the pricing recommendation, the marketing plan and what happens next, and feel comfortable asking why. My commitment is practical guidance, clear communication and a strategy that reflects your home and your goals.</p>
      <p>Thinking of selling on your own? My guide to <a href="/2026/11/05/for-sale-by-owner-edison-nj/">for sale by owner in Edison, NJ</a> covers pricing, showings, disclosures and how to compare what you'd net either way.</p>
    </div>
  </div>
</section>
{cta('Thinking about selling in Edison or Metuchen?', "You don't need a firm listing date to start preparing. Let's talk about your home's likely market position, what to prepare, and the steps ahead. Not ready yet? Grab the free NJ seller checklist.", btn(ZOOM, 'Schedule a free 15-minute seller call', 'btn-light', ext=True))}""")

# ---------------------------------------------------------------- South Plainfield listing agent
write("/south-plainfield-listing-agent/", "South Plainfield NJ Listing Agent | Gary Rollins II | Weichert",
      "Sell your South Plainfield, NJ home with Gary Rollins II of Weichert Realtors: local pricing strategy, free staging guidance, marketing, offers and closing coordination.",
      page_hero("South Plainfield listing agent", "Sell your South Plainfield home with a local strategy",
                "Your sale deserves a plan built around your property, neighborhood and timeline. I serve South Plainfield and the surrounding Middlesex County communities with practical pricing, preparation, marketing and negotiation.",
                btn('/home-valuation-central-nj/', 'Get a free home valuation') + btn(ZOOM, 'Book a free 15-minute call', 'btn-outline', ext=True)) + f"""
<section>
  <div class="container">
    {cards([
        ("📊", "A local strategy, not a one-size-fits-all listing", "We start with recent comparable sales, active competition and your home's condition, upgrades, layout and location. South Plainfield buyers compare different styles, lot sizes and access to commuter routes and amenities. I'll explain the evidence behind a recommended price range and the tradeoffs of each pricing approach."),
        ("🪴", "Prepare and present your home", "I'll walk through the property and set practical priorities: curb appeal, maintenance, room layout, lighting and photo prep. <a href='/home-staging/'>Staging guidance with your existing furniture and décor</a> is included at no extra charge when you list with me."),
        ("🤝", "Marketing, showings and offers", "Your plan can combine MLS exposure, professional presentation, digital promotion, video, open houses and buyer follow-up. I'll help review price, financing, contingencies, timing and concessions, then coordinate with everyone involved through closing."),
    ])}
  </div>
</section>
<section class="section-alt">
  <div class="container grid-2">
    <img class="photo" src="/assets/img/1509-kenyon-ave.jpg" alt="1509 Kenyon Avenue, South Plainfield" loading="lazy">
    <div>
      <span class="eyebrow">Local experience</span>
      <h2>I know South Plainfield firsthand</h2>
      <p>I've represented 1509 Kenyon Avenue in South Plainfield as both listing agent and homeowner, so I understand the local market from both sides of the table.</p>
      <p>Whether you're ready to list or exploring options months ahead, start with a local pricing conversation. See my full <a href="/services-2/">seller services</a> and the <a href="/listing-agent-edison-metuchen-nj/">step-by-step listing process</a>.</p>
      <p class="note">All brokerage compensation terms are negotiable and discussed before you sign a listing agreement.</p>
    </div>
  </div>
</section>
{cta('Ready to discuss your South Plainfield sale?')}""")

# ---------------------------------------------------------------- Home valuation
write("/home-valuation-central-nj/", "What Is My Home Worth? Free Central NJ Home Valuation | Gary Rollins II",
      "Request a free, local home valuation in Edison, Metuchen, South Plainfield, Piscataway or Middlesex County from Gary Rollins II, Weichert Realtors.",
      page_hero("Free home valuation", "What is my home worth in Central New Jersey?",
                "Considering a sale in Edison, Metuchen, South Plainfield, Piscataway or nearby? A local comparative market analysis shows where your home likely stands, so you can choose a listing strategy with confidence.",
                btn('#valuation-form', 'Request my free valuation')) + f"""
<section>
  <div class="container grid-2">
    <div>
      <span class="eyebrow">My method</span>
      <h2>How I estimate your home's market value</h2>
      <p>I review recent comparable sales, current listings, pending activity where available, location, floor plan, condition, lot, improvements and buyer competition.</p>
      <p>Online estimates can be a starting point, but they often miss real differences in renovation quality, layout or features. That's where a local, in-person look makes the difference.</p>
    </div>
    <div class="card">
      <h3>What you'll learn in a seller consultation</h3>
      {checklist([
          "How your home compares with nearby properties",
          "Listing-price approaches and their tradeoffs",
          "Preparation and staging priorities",
          "Likely selling expenses, and questions for your attorney or lender",
          "Suggested next steps for your timeline",
      ])}
    </div>
  </div>
</section>
<section class="section-alt" id="valuation-form">
  <div class="container split">
    <div>
      <span class="eyebrow">Free, no obligation</span>
      <h2>Request your home valuation</h2>
      <p class="lead">Tell me about your home and I'll prepare a personal, data-backed analysis.</p>
      <p class="note">A comparative market analysis is a pricing tool, not a formal appraisal or a guarantee of sale price. Results depend on market conditions and buyer response.</p>
      <p>Learn more about my <a href="/listing-agent-edison-metuchen-nj/">Edison &amp; Metuchen listing process</a> or <a href="/services-2/">Central NJ services</a>.</p>
    </div>
    <div class="card">{contact_form('home-valuation', 'Get my valuation', message_ph='Bedrooms, bathrooms, recent updates, anything special about your home...', extra_fields='''
  <div><label for="v-address">Property address</label><input id="v-address" name="address" autocomplete="street-address" required></div>
  <div><label for="v-timeline">When are you thinking of selling?</label><select id="v-timeline" name="timeline"><option>Just curious</option><option>Within 3 months</option><option>3 to 6 months</option><option>6 to 12 months</option><option>More than a year</option></select></div>''')}</div>
  </div>
</section>""")

# ---------------------------------------------------------------- Home staging
write("/home-staging/", "Home Staging in Edison, Metuchen & Central NJ | Gary Rollins II",
      "Home staging using your existing furniture in Edison, Metuchen, South Plainfield and Piscataway. Free with a listing, or a standalone service for FSBO sellers. Gary Rollins II, Weichert.",
      page_hero("Home staging", "Home staging with the furniture you already own",
                "Thoughtful furniture placement, less clutter, and a clear purpose for each room can help your home show its best. I offer staging guidance in Edison, Metuchen, South Plainfield, Piscataway and nearby communities.",
                btn('/contact/?interest=staging', 'Request a staging consultation') + btn(ZOOM, 'Book a free 15-minute seller call', 'btn-outline', ext=True)) + f"""
<section>
  <div class="container">
    <div class="grid-2" style="gap:24px">
      <div class="card"><div class="icon">🎁</div><h3>Free when you list with me</h3><p>When I'm your listing agent, staging guidance using your existing furniture and personal items is included at no extra charge, and tied into your pricing, photography and marketing plan.</p></div>
      <div class="card"><div class="icon">🏷️</div><h3>Available for FSBO sellers</h3><p>Selling on your own? Book staging guidance as a separate service with no listing agreement required. We'll confirm the scope and quote before you book.</p></div>
    </div>
  </div>
</section>
<section class="section-alt">
  <div class="container">
    <div class="section-head"><span class="eyebrow">My approach</span><h2>Start with what you have</h2>
    <p class="lead">Preparing to sell doesn't mean replacing your furniture. We look at how your furniture, lighting, artwork and accessories can help buyers understand each space and picture themselves in it.</p></div>
    {cards([
        ("🛋️", "Furniture placement", "Arrangements that create clear walking paths, open up doors and windows, highlight fireplaces and built-ins, give each room a purpose, and keep oversized pieces from crowding the space. Sometimes the best fix is just moving one chair."),
        ("📦", "Decluttering without emptiness", "Clear countertops, edit shelves, reduce accessories, and organize visible storage. We'll talk about photos and collections that draw attention from the home, aiming for a comfortable, lived-in look that's easy to keep up between showings."),
        ("💡", "Décor, lighting and accessories", "Before suggesting purchases, I look for what you already own: a lamp from another room, simpler bedding, a different piece of art. If a purchase or outside service would help, I'll explain why so you can decide."),
    ])}
  </div>
</section>
<section>
  <div class="container grid-2">
    <div>
      <span class="eyebrow">What's included</span>
      <h2>What staging guidance covers</h2>
      <p>Every home is different, so we agree on scope before starting. Depending on your needs:</p>
      {checklist([
          "A walkthrough to assess presentation and layout",
          "Furniture placement using your existing pieces",
          "Room-by-room decluttering priorities",
          "Lighting, artwork and accessory suggestions",
          "Guidance for the entrance, living areas, bedrooms and outdoor spaces",
          "What to pack away or relocate",
          "Preparation for listing photography",
          "A simple routine for getting ready before showings",
      ])}
      <p class="note">Furniture rental, storage, moving labor, cleaning, repairs and purchases are separate unless specifically agreed.</p>
    </div>
    <div>
      <span class="eyebrow">The process</span>
      <h2>How it works</h2>
      {steps([
          ("Discuss your home and plans", "Your timeline, budget and goals. Are you living there during the sale? When are photos planned? Which rooms worry you most?"),
          ("Walk through the property", "We view the home as a buyer would, looking at furniture scale, walking paths, light, storage and the features worth spotlighting."),
          ("Prioritize the changes", "You'll know what to tackle first: the most useful changes separated from the optional ones. A manageable plan, not a shopping list."),
          ("Prepare for photos and showings", "Clear surfaces, arrange bedding, open window coverings, keep walkways clear, and settle on a quick routine you can repeat."),
      ])}
    </div>
  </div>
</section>
<section class="section-alt">
  <div class="container prose">
    <span class="eyebrow">For sale by owner</span>
    <h2>Standalone staging for FSBO sellers</h2>
    <p>Selling yourself? You can still get expert help preparing for market, including arranging your furniture, simplifying rooms and getting ready for photos and showings.</p>
    <p>A staging consultation doesn't require listing with me. It focuses on presentation only, and doesn't include MLS placement, buyer representation, contract negotiation or transaction management. <a href="/contact/?interest=staging">Contact me</a> to discuss your property and get a quote before booking.</p>
    <h2>Every style of home</h2>
    <p>Colonial, split-level, ranch, townhouse or condo, the approach begins with the layout and the furniture you own. A compact living room may need simpler seating, while an open plan may benefit from clearly defined zones. As a local agent, I connect presentation choices to how buyers actually judge a home in photos and showings.</p>
  </div>
</section>
{faq_section([
    ("Do I need to buy new furniture?", "Not necessarily. The service focuses on your existing furniture and décor. If something extra would help, I'll explain why and you decide."),
    ("Can you help if I'm selling my home myself?", "Yes. Book staging guidance as a separate service, with no listing agreement. We'll confirm scope and fee before you book."),
    ("Is home staging free when I list with you?", "Staging guidance using your existing furniture and personal items is included at no extra charge with my listing services. Rental, moving, storage, repairs, cleaning and purchases aren't automatically included."),
    ("Do I have to move out before staging?", "No. We can plan around an occupied home and focus on changes you can keep up while living there."),
    ("Can you help with a vacant home?", "My staging service works best when furniture is available. For a vacant home, we can discuss whether a separate furnishing or rental service makes sense."),
    ("Will staging guarantee a higher price or faster sale?", "No. Staging improves presentation, but results also depend on price, condition, location, competition and demand. I won't promise a specific price or timeline."),
    ("When should I schedule a consultation?", "Ideally before listing photos, so you have time to make changes. Already on the market? We can talk about whether a refresh would help."),
], alt=False)}
{cta('Prepare your home for its next chapter', "You don't need to know where every piece belongs before we start. That's what we'll work out together. Request a standalone staging consultation, or book a free 15-minute call about listing with complimentary staging.")}""")

# ---------------------------------------------------------------- Listings
FEAT = [p for p in json.load(open(os.path.join(ROOT, "data", "posts.json"), encoding="utf-8")) if 1433 in p["categories"]]
feat_html = "".join(
    f'<a class="link-tile" href="{p["link"].replace(SITE, "")}">{html.unescape(re.sub("<[^>]+>", "", p["title"]["rendered"]))}<small>Read the featured listing →</small></a>'
    for p in FEAT)
write("/listings/", "Featured Homes & Listings in Central NJ | Gary Rollins II",
      "Featured homes and listings from Gary Rollins II, Weichert Realtors, in Central New Jersey. Ask about any property or request a private showing.",
      page_hero("Featured homes", "Featured homes in Central New Jersey",
                "Highlighted listings, recent sales and market snapshots for Central New Jersey buyers and sellers. For complete, current listings with photos and details, use my Weichert property search.",
                btn(WEICHERT, 'See all current listings', ext=True) + btn('#request-info', 'Request info', 'btn-outline')) + f"""
<section>
  <div class="container grid-2">
    <img class="photo" src="/assets/img/1509-kenyon-ave.jpg" alt="Exterior of 1509 Kenyon Avenue, South Plainfield" loading="lazy">
    <div>
      <span class="eyebrow">Featured · South Plainfield</span>
      <h2>1509 Kenyon Avenue</h2>
      <p>A South Plainfield home I've represented as both listing agent and homeowner, with a welcoming front entrance, mature landscaping and solar panels.</p>
      <p>Interested in homes like this, or want to know what yours could sell for? Let's talk.</p>
      <div class="btn-row">{btn('#request-info', 'Ask about this property')}{btn('/home-valuation-central-nj/', "What's my home worth?", 'btn-outline')}</div>
    </div>
  </div>
</section>
{('<section class="section-alt"><div class="container"><div class="section-head"><span class="eyebrow">From the blog</span><h2>More featured listings</h2></div><div class="link-grid">' + feat_html + '</div></div></section>') if feat_html else ''}
<section id="request-info">
  <div class="container split">
    <div>
      <span class="eyebrow">Request info</span>
      <h2>Ask about a property</h2>
      <p class="lead">Ask about any Central New Jersey listing, request a private showing, or get more details.</p>
      <p>Or call <a href="{TEL}">{PHONE}</a>.</p>
    </div>
    <div class="card">{contact_form('listing-info', 'Send request', message_ph='Property address or listing link, and what you would like to know...')}</div>
  </div>
</section>""")


# ---------------------------------------------------------------- Checklists
def checklist_page(kind):
    buyer = kind == "buyer"
    path = f"/free-nj-home-{kind}-checklist/"
    title = f"Free New Jersey Home {'Buyer' if buyer else 'Seller'} Checklist | Gary Rollins II"
    items = (["Set a budget, get pre-approved, and plan for closing costs",
              "Navigate NJ offers, attorney review, inspections and disclosures",
              "Prepare for the appraisal, final walkthrough and closing"] if buyer else
             ["Prepare your home, review comparable sales, and plan your asking price",
              "Understand seller disclosures, NJ attorney review and inspections",
              "Budget for closing costs and organize final closing requirements"])
    lead = ("Get organized before you shop for a home in Central New Jersey. This free one-page checklist walks you from pre-approval to closing."
            if buyer else
            "Get ready to sell your New Jersey home with confidence. This free one-page checklist walks you from preparing and pricing to closing.")
    name = f"{kind}-checklist"
    form = f"""<form name="{name}" method="POST" data-netlify="true" netlify-honeypot="bot-field" data-redirect="/nj-{kind}-checklist-thank-you/" action="/nj-{kind}-checklist-thank-you/">
  <input type="hidden" name="form-name" value="{name}">
  <p hidden><label>Leave this empty <input name="bot-field"></label></p>
  <div><label for="{name}-name">Full name</label><input id="{name}-name" name="name" autocomplete="name" required></div>
  <div><label for="{name}-email">Email address</label><input id="{name}-email" name="email" type="email" autocomplete="email" required></div>
  <div><label for="{name}-phone">Phone number</label><input id="{name}-phone" name="phone" type="tel" autocomplete="tel" required></div>
  <label class="checkbox"><input type="checkbox" name="tips_opt_in" value="yes"> Optional: email me occasional Central NJ home buying and selling tips.</label>
  <button class="btn" type="submit" data-label="Get my free checklist">Get my free {'buyer' if buyer else 'seller'} checklist</button>
  <p class="form-note">By submitting, you're requesting this free checklist and allowing Gary Rollins to contact you about it. Promotional emails are optional and not required to get the PDF. No purchase or obligation.</p>
</form>"""
    write(path, title,
          f"Free one-page New Jersey home {kind} checklist from Gary Rollins II, Weichert Realtors. " + lead,
          f"""<section class="hero">
  <div class="container hero-grid">
    <div>
      <span class="eyebrow">Free guide from Gary Rollins II · Weichert Realtors</span>
      <h1>Free New Jersey Home {'Buyer' if buyer else 'Seller'} Checklist</h1>
      <p class="lead">{lead}</p>
      <h3 style="margin-top:2rem">What's inside</h3>
      {checklist(items)}
      <p>Questions about {'buying' if buyer else 'selling'} in Edison, Metuchen, South Plainfield or elsewhere in Central New Jersey? Call <a href="{TEL}">{PHONE}</a>.</p>
    </div>
    <div class="card">
      <h3>Get your free checklist</h3>
      <p class="form-note" style="margin-bottom:1rem">Enter your name, email and phone to get your PDF.</p>
      {form}
    </div>
  </div>
</section>""")


checklist_page("buyer")
checklist_page("seller")


def thanks_page(kind):
    buyer = kind == "buyer"
    write(f"/nj-{kind}-checklist-thank-you/", f"Thank You: Free NJ Home {'Buyer' if buyer else 'Seller'} Checklist | Gary Rollins II",
          f"Download your free New Jersey home {kind} checklist.",
          f"""<section class="hero">
  <div class="container prose center" style="text-align:center">
    <span class="eyebrow">Free Central New Jersey real estate resource</span>
    <h1>Your free NJ home {kind} checklist is ready</h1>
    <p class="lead center">Thanks for requesting the New Jersey Home {'Buyer' if buyer else 'Seller'} Checklist. Open and save your free PDF below.</p>
    <div class="btn-row" style="justify-content:center">{btn(f'/assets/docs/NJ-Home-{"Buyer" if buyer else "Seller"}-Checklist.pdf', 'Download my free checklist (PDF)')}</div>
    <p style="margin-top:2rem">Questions about {'buying a home' if buyer else 'selling your home'} in Edison, Metuchen, South Plainfield or elsewhere in Central New Jersey? Call Gary at <a href="{TEL}">{PHONE}</a>.</p>
    <p class="form-note">Gary Rollins · Weichert Realtors · Free educational resource. This checklist is not legal, tax or financial advice.</p>
  </div>
</section>""", extra_head='\n  <meta name="robots" content="noindex">')


thanks_page("buyer")
thanks_page("seller")

# ---------------------------------------------------------------- Contact (new)
write("/contact/", "Contact Gary Rollins II | Central NJ Realtor | Weichert Realtors",
      "Contact Gary Rollins II, Weichert Realtors, about buying or selling in Edison and Central New Jersey. Call 908-444-1700, email, or book a free 15-minute Zoom call.",
      page_hero("Contact", "Let's talk about your next move",
                "No pressure, no obligation. Share a few details and I'll personally follow up to answer questions, discuss options, or set up a consultation.") + f"""
<section>
  <div class="container split">
    <div>
      <ul class="contact-list">
        <li><span class="icon">📞</span><div><strong>Call or text</strong><a href="{TEL}">{PHONE}</a></div></li>
        <li><span class="icon">💬</span><div><strong>WhatsApp</strong><a href="{WHATSAPP}">Message me on WhatsApp</a></div></li>
        <li><span class="icon">✉️</span><div><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li><span class="icon">📅</span><div><strong>Free 15-minute Zoom call</strong><a href="{ZOOM}" target="_blank" rel="noopener">Book a time that works for you</a></div></li>
        <li><span class="icon">📍</span><div><strong>Serving</strong>Edison, Metuchen, South Plainfield, Piscataway, New Brunswick and Central New Jersey</div></li>
        <li><span class="icon">▶️</span><div><strong>Follow along</strong><a href="{YOUTUBE}" target="_blank" rel="noopener">YouTube: NJ Luxury Living</a> · <a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram @gary.rollins.sellsnj</a></div></li>
      </ul>
    </div>
    <div class="card">{contact_form('contact', interest='buying', phone_required=True)}</div>
  </div>
</section>""")

# ================================================================ BLOG
CATS = {1428: "Buying in New Jersey", 1429: "Choosing a Real Estate Agent", 1434: "Community & Lifestyle",
        1433: "Featured Listings", 1430: "Market Updates", 1432: "Mortgages & Financing",
        1431: "New Jersey Towns & Relocation", 1427: "Selling in Central NJ", 1365: "Technology and Homes",
        1: "General"}
REDIRECTS = {
    "/560-2/": "/listing-agent-edison-metuchen-nj/",
    "/2026/07/04/how-to-sell-a-house-fast-in-new-jersey/": "/2026/11/01/how-to-sell-a-house-fast-in-new-jersey/",
}
BLOG_IMG_DIR = os.path.join(ROOT, "assets", "blog")


def local_img(url):
    """Map an original WordPress image URL to its downloaded copy in /assets/blog/."""
    url = html.unescape(url or "")
    m = re.search(r"wp-content/uploads/([^?\"']+)", url)
    if not m:
        return None
    base = os.path.splitext(m.group(1).replace("/", "-"))[0] + ".jpg"
    return "/assets/blog/" + base if os.path.exists(os.path.join(BLOG_IMG_DIR, base)) else None


def _swap_img(m):
    tag = m.group(0)
    src = local_img(m.group(1))
    if not src:
        return ""
    alt = re.search(r'alt="([^"]*)"', tag)
    return f'<img src="{src}" alt="{alt.group(1) if alt else ""}" loading="lazy">'


def clean_content(c):
    c = re.sub(r'<img[^>]*?src="([^"]+)"[^>]*>', _swap_img, c)
    c = re.sub(r'https?://(?:www\.)?unlockhomewithgary\.com(?=/)', "", c)
    c = re.sub(r'\s(?:class|style|data-[\w-]+|srcset|sizes|decoding|fetchpriority)="[^"]*"', "", c)
    c = re.sub(r"<p>\s*</p>", "", c)
    # The original pages had broken WhatsApp links
    c = c.replace("https://wa.me1", "https://wa.me/1")
    # Old WordPress addresses that redirect on the original site
    for old, new in REDIRECTS.items():
        c = c.replace(f'href="{old}"', f'href="{new}"')
    return c


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()


posts = json.load(open(os.path.join(ROOT, "data", "posts.json"), encoding="utf-8"))
cards_html = []
used = set()
for p in posts:
    path = p["link"].replace(SITE, "")
    title = text(p["title"]["rendered"])
    excerpt = text(p["excerpt"]["rendered"])
    excerpt = re.sub(r"\s*\[(?:…|&hellip;|\.\.\.)\]\s*$", "…", excerpt)
    date = datetime.fromisoformat(p["date"])
    datestr = date.strftime("%B %-d, %Y")
    cats = [c for c in p["categories"] if c in CATS]
    catname = CATS[cats[0]] if cats else "General"
    used.update(cats or [1])
    img = local_img(p.get("jetpack_featured_media_url"))
    body = clean_content(p["content"]["rendered"])
    hero_img = f'<img class="post-hero-img" src="{img}" alt="">' if img else ""
    write(path, f"{title} | Gary Rollins II", excerpt[:300] or title,
          f"""<section style="padding-top:56px">
  <div class="container">
    <div class="article">
      <p class="meta"><a href="/central-nj-real-estate-blog/">Blog</a> · <span class="cat">{html.escape(catname)}</span> · {datestr}</p>
      <h1>{html.escape(title)}</h1>
      {hero_img}
      <div class="prose">{body}</div>
      <div class="author-box">
        <img src="{HEADSHOT}" alt="Gary Rollins II">
        <div>
          <strong>Gary Rollins II · Weichert Realtors</strong>
          <p>Full-time Realtor helping buyers and sellers in Edison, Metuchen, South Plainfield, Piscataway and Central New Jersey.</p>
          <div class="btn-row" style="margin:0">{btn('/contact/', 'Ask Gary a question')}{btn(TEL, 'Call ' + PHONE, 'btn-outline')}</div>
        </div>
      </div>
      <p style="margin-top:32px"><a href="/central-nj-real-estate-blog/">← Back to all articles</a></p>
    </div>
  </div>
</section>""", extra_head=f'\n  <meta property="article:published_time" content="{p["date"]}">')
    cards_html.append(
        f'<a class="post-card" href="{path}" data-cats="{" ".join(str(c) for c in (cats or [1]))}">'
        + (f'<img src="{img}" alt="" loading="lazy">' if img else '<div class="post-fallback" aria-hidden="true">⌂</div>')
        + f'<div class="body"><span class="meta"><span class="cat">{html.escape(catname)}</span> · {date.strftime("%b %-d, %Y")}</span>'
        + f'<h3>{html.escape(title)}</h3><p>{html.escape(excerpt[:170])}{"…" if len(excerpt) > 170 else ""}</p></div></a>')

chips = '<button class="chip" data-filter="all" aria-pressed="true">All</button>' + "".join(
    f'<button class="chip" data-filter="{cid}" aria-pressed="false">{html.escape(name)}</button>'
    for cid, name in CATS.items() if cid in used)
write("/central-nj-real-estate-blog/", "Central NJ Real Estate Blog | Gary Rollins II | Weichert Realtors",
      "Central New Jersey real estate advice from Gary Rollins II: buying and selling guides, Edison market updates, mortgages, towns and relocation.",
      page_hero("Blog", "Central NJ real estate blog",
                "Practical guides on buying and selling in New Jersey, Edison and Middlesex County market updates, financing basics and town-by-town insight.") + f"""
<section>
  <div class="container">
    <div class="filters" role="group" aria-label="Filter by topic">{chips}</div>
    <p class="meta" style="margin-bottom:20px"><span id="post-count">{len(posts)}</span> articles</p>
    <div class="post-grid">{''.join(cards_html)}</div>
  </div>
</section>
{cta()}""")

# ---------------------------------------------------------------- sitemap & 404
with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for p in PAGES:
        if "thank-you" in p:
            continue
        f.write(f"  <url><loc>{SITE}{p}</loc></url>\n")
    f.write("</urlset>\n")
with open(os.path.join(ROOT, "_redirects"), "w") as f:
    for old, new in REDIRECTS.items():
        f.write(f"{old} {new} 301\n")
with open(os.path.join(ROOT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")

write("/404/", "Page not found | Gary Rollins II", "Page not found.",
      page_hero("404", "We couldn't find that page", "It may have moved. Try one of these instead.",
                btn('/', 'Home') + btn('/central-nj-real-estate-blog/', 'Blog', 'btn-outline') + btn('/contact/', 'Contact', 'btn-outline')),
      extra_head='\n  <meta name="robots" content="noindex">')
os.replace(os.path.join(ROOT, "404", "index.html"), os.path.join(ROOT, "404.html"))
os.rmdir(os.path.join(ROOT, "404"))

print(f"Built {len(PAGES)} pages ({len(posts)} blog posts).")
