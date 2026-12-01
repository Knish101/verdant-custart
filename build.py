import os, sys

OUT = sys.argv[1]

def ph(t):
    return f'<span class="ph">{t}</span>'

PHONE = ph("[Phone]")
EMAIL = ph("[Email]")
AREA = ph("[Service area]")
BROKER = ph("[Brokerage]")

NAV = [
    ("index.html", "Home"),
    ("about-gary-rollins.html", "About Gary"),
    ("buyers.html", "Buy"),
    ("sellers.html", "Sell"),
    ("testimonials.html", "Reviews"),
]

def header(active):
    items = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{n}</a></li>'
        for h, n in NAV
    )
    return f"""<header class="site-header">
  <div class="container nav">
    <a class="logo" href="index.html"><span class="logo-mark">⌂</span>Unlock Home with Gary</a>
    <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="nav-links">☰</button>
    <ul class="nav-links" id="nav-links">
      {items}
      <li><a class="btn" href="contact.html">Let's talk</a></li>
    </ul>
  </div>
</header>"""

FOOTER = f"""<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <a class="logo" href="index.html"><span class="logo-mark">⌂</span>Unlock Home with Gary</a>
        <p>Gary Rollins helps buyers and sellers across {AREA} move with confidence: clear advice, honest numbers, and someone in your corner from first call to closing.</p>
      </div>
      <div>
        <h4>Explore</h4>
        <ul>
          <li><a href="about-gary-rollins.html">About Gary</a></li>
          <li><a href="buyers.html">Buying a home</a></li>
          <li><a href="sellers.html">Selling a home</a></li>
          <li><a href="testimonials.html">Client reviews</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </div>
      <div>
        <h4>Get in touch</h4>
        <ul>
          <li>📞 {PHONE}</li>
          <li>✉️ {EMAIL}</li>
          <li>📍 {ph("[Office address]")}</li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year></span> Gary Rollins · {BROKER} · License {ph("[#]")}</span>
      <span>Equal Housing Opportunity</span>
    </div>
  </div>
</footer>"""

def page(fname, title, desc, body):
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="icon" href="favicon.ico">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/styles.css">
</head>
<body>
{header(fname)}
<main>
{body}
</main>
{FOOTER}
<script src="assets/site.js"></script>
</body>
</html>
"""
    with open(os.path.join(OUT, fname), "w") as f:
        f.write(html)

CTA = f"""<section class="cta-band">
  <div class="container cta-inner">
    <div>
      <h2>Ready to take the next step?</h2>
      <p>Whether you're buying, selling, or just curious what your home is worth, a 15-minute conversation is a great place to start.</p>
    </div>
    <div class="btn-row" style="margin:0">
      <a class="btn btn-light" href="contact.html">Book a free consultation</a>
    </div>
  </div>
</section>"""

def quote(n):
    return f"""<figure class="quote">
  <div class="stars">★★★★★</div>
  <blockquote>{ph("[Client testimonial " + str(n) + ": paste the exact words from the current site]")}</blockquote>
  <cite>{ph("[Client name]")}<small>{ph("[Bought / Sold in neighborhood]")}</small></cite>
</figure>"""

# ---------------- HOME ----------------
page("index.html",
 "Gary Rollins | Unlock Home with Gary",
 "Gary Rollins is a real estate agent helping buyers and sellers find, price and close on the right home.",
f"""<section class="hero">
  <div class="container hero-grid">
    <div>
      <span class="eyebrow">Real estate in {AREA}</span>
      <h1>The right home starts with the right guide.</h1>
      <p class="lead">I'm Gary Rollins. I help people buy and sell homes with less stress and fewer surprises, so you can focus on the life you're moving toward, not the paperwork in the way.</p>
      <div class="btn-row">
        <a class="btn" href="contact.html">Start a conversation</a>
        <a class="btn btn-outline" href="sellers.html#value">What's my home worth?</a>
      </div>
      <div class="stats">
        <div class="stat"><strong>{ph("[#]")}</strong><span>Years in real estate</span></div>
        <div class="stat"><strong>{ph("[#]")}</strong><span>Families helped home</span></div>
        <div class="stat"><strong>{ph("[#]")}</strong><span>Five-star reviews</span></div>
      </div>
    </div>
    <div class="hero-photo"><span>{ph("[Gary's headshot]")}</span></div>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">How I can help</span>
      <h2>One agent. Every step covered.</h2>
      <p class="lead center">From the first showing to handing over the keys, you get one point of contact who knows your goals and keeps everything moving.</p>
    </div>
    <div class="grid-3">
      <div class="card"><div class="icon">🔑</div><h3>Buying a home</h3><p>Find the right place at the right price, with a clear plan, sharp negotiation and no pressure.</p><a class="more" href="buyers.html">The buyer's journey →</a></div>
      <div class="card"><div class="icon">🏡</div><h3>Selling a home</h3><p>Smart pricing, standout marketing and steady guidance to get you the strongest offer.</p><a class="more" href="sellers.html">How I sell homes →</a></div>
      <div class="card"><div class="icon">📈</div><h3>Free home valuation</h3><p>Get an honest, data-backed estimate of what your home could sell for in today's market.</p><a class="more" href="sellers.html#value">Request a valuation →</a></div>
    </div>
  </div>
</section>

<section>
  <div class="container grid-2">
    <div class="hero-photo" style="aspect-ratio:1/1"><span>{ph("[Photo of Gary with clients or in the community]")}</span></div>
    <div>
      <span class="eyebrow">Meet Gary</span>
      <h2>Local knowledge. Straight answers. Real care.</h2>
      <p>{ph("[Short version of Gary's story from the current About page: background, how long he's lived and worked in the area, what got him into real estate.]")}</p>
      <p>What clients notice first is how much I listen. Before we look at a single house or set a single price, I want to understand what you need and why. Then I'll tell you the truth about the market, even when it isn't what you hoped to hear.</p>
      <a class="btn btn-outline" href="about-gary-rollins.html">Read Gary's story</a>
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">Client stories</span>
      <h2>What working with Gary feels like</h2>
    </div>
    <div class="grid-3">
      {quote(1)}{quote(2)}{quote(3)}
    </div>
    <p class="center" style="margin-top:32px"><a class="btn btn-outline" href="testimonials.html">Read more reviews</a></p>
  </div>
</section>
{CTA}""")

# ---------------- ABOUT ----------------
page("about-gary-rollins.html",
 "About Gary Rollins | Unlock Home with Gary",
 "Meet Gary Rollins: his background, his approach to real estate, and why clients trust him with their biggest move.",
f"""<section class="page-hero">
  <div class="container">
    <span class="eyebrow">About Gary Rollins</span>
    <h1>Helping people find home is personal to me.</h1>
    <p class="lead">A home is more than a transaction. It's where your life happens. My job is to make getting there clear, calm and in your favor.</p>
  </div>
</section>

<section>
  <div class="container grid-2">
    <div class="hero-photo"><span>{ph("[Gary's headshot]")}</span></div>
    <div>
      <h2>My story</h2>
      <p>{ph("[Paragraph 1 from current About page: where Gary is from, his background before real estate.]")}</p>
      <p>{ph("[Paragraph 2: when and why he became an agent, brokerage, designations/certifications.]")}</p>
      <p>{ph("[Paragraph 3: family, community involvement, what he loves about the area.]")}</p>
      <p>Every client gets the same promise: I'll be honest with you, I'll be available when you need me, and I'll treat your money like it's my own.</p>
      <div class="btn-row"><a class="btn" href="contact.html">Work with Gary</a></div>
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">My approach</span>
      <h2>What you can count on</h2>
    </div>
    <div class="grid-3">
      <div class="card"><div class="icon">💬</div><h3>Clear communication</h3><p>You'll always know where things stand. I return calls quickly and explain each step in plain English.</p></div>
      <div class="card"><div class="icon">🧭</div><h3>Honest advice</h3><p>I'll tell you what the numbers really say about pricing, offers and timing, so you can decide with confidence.</p></div>
      <div class="card"><div class="icon">🤝</div><h3>Strong negotiation</h3><p>I protect your interests at every stage, from the first offer through inspection and closing.</p></div>
    </div>
  </div>
</section>

<section>
  <div class="container grid-2">
    <div>
      <span class="eyebrow">Credentials</span>
      <h2>Experience you can verify</h2>
      <ul class="checklist">
        <li>Licensed real estate agent with {BROKER}, License {ph("[#]")}</li>
        <li>{ph("[#]")} years helping buyers and sellers</li>
        <li>{ph("[Designations, e.g. certifications or awards]")}</li>
        <li>Serving {AREA}</li>
      </ul>
    </div>
    <div>
      <span class="eyebrow">Areas served</span>
      <h2>Where I work</h2>
      <p>{ph("[List of cities, neighborhoods and counties from the current site.]")}</p>
      <p>Not sure if your area is covered? <a href="contact.html">Just ask</a>. If I'm not the right fit, I'll connect you with someone who is.</p>
    </div>
  </div>
</section>
{CTA}""")

# ---------------- BUYERS ----------------
page("buyers.html",
 "Buy a Home with Gary Rollins | Unlock Home with Gary",
 "A clear, step-by-step home buying process with Gary Rollins, from pre-approval to closing day.",
f"""<section class="page-hero">
  <div class="container">
    <span class="eyebrow">For buyers</span>
    <h1>Find the home that fits your life, and your budget.</h1>
    <p class="lead">Buying a home is one of the biggest decisions you'll make. I'll help you move quickly when it counts and slow down when it matters.</p>
    <div class="btn-row"><a class="btn" href="contact.html?interest=buying">Start my home search</a></div>
  </div>
</section>

<section>
  <div class="container grid-2">
    <div>
      <span class="eyebrow">The process</span>
      <h2>Your path to the keys</h2>
      <p class="lead">Here's what to expect, step by step.</p>
    </div>
    <div class="steps">
      <div class="step"><div><h3>Plan and get pre-approved</h3><p>We talk through your goals, timeline and budget, and I connect you with trusted lenders so you know exactly what you can afford.</p></div></div>
      <div class="step"><div><h3>Search with purpose</h3><p>I set up searches matched to what you want and flag new listings, often before they hit the big websites.</p></div></div>
      <div class="step"><div><h3>Tour and compare</h3><p>We visit homes together. I point out what photos hide, from layout quirks to future repair costs.</p></div></div>
      <div class="step"><div><h3>Make a winning offer</h3><p>Using recent sales data, we build an offer that's competitive without overpaying, and I negotiate on your behalf.</p></div></div>
      <div class="step"><div><h3>Inspect, appraise, close</h3><p>I coordinate inspections, appraisal and paperwork, and keep everyone on schedule until you have the keys.</p></div></div>
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Questions buyers ask</span><h2>Buyer FAQ</h2></div>
    <details><summary>How much do I need for a down payment?</summary><p>It depends on your loan. Some programs allow very low down payments, and first-time buyer assistance may be available. I'll connect you with a lender who can walk through your options.</p></details>
    <details><summary>Does it cost me anything to work with you as a buyer?</summary><p>We'll go over exactly how compensation works before we start, in writing, so there are no surprises.</p></details>
    <details><summary>How long does buying a home take?</summary><p>Most purchases close 30 to 45 days after an accepted offer. The search itself can take a few weeks or a few months, depending on the market and what you're looking for.</p></details>
    <details><summary>Should I sell my current home first?</summary><p>There are smart ways to do either. We'll look at your finances and the market to decide what keeps you safest.</p></details>
  </div>
</section>
{CTA}""")

# ---------------- SELLERS ----------------
page("sellers.html",
 "Sell Your Home with Gary Rollins | Unlock Home with Gary",
 "Sell your home for top dollar with Gary Rollins: smart pricing, professional marketing and expert negotiation. Free home valuation.",
f"""<section class="page-hero">
  <div class="container">
    <span class="eyebrow">For sellers</span>
    <h1>Sell for the best price, with less stress.</h1>
    <p class="lead">Your home is likely your biggest asset. I'll price it right, show it at its best, and negotiate hard so you walk away with more.</p>
    <div class="btn-row"><a class="btn" href="#value">Get my free home valuation</a></div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head center"><span class="eyebrow">My selling plan</span><h2>What I do to sell your home</h2></div>
    <div class="grid-3">
      <div class="card"><div class="icon">📊</div><h3>Pricing strategy</h3><p>A detailed market analysis of recent sales and competing listings so your price attracts buyers without leaving money on the table.</p></div>
      <div class="card"><div class="icon">📸</div><h3>Standout marketing</h3><p>Professional photos, compelling listing copy, online exposure and targeted promotion to put your home in front of serious buyers.</p></div>
      <div class="card"><div class="icon">🛠️</div><h3>Prep and staging advice</h3><p>Practical, budget-friendly recommendations on which updates pay off and which to skip.</p></div>
      <div class="card"><div class="icon">🚪</div><h3>Showings handled</h3><p>I coordinate showings and open houses and share buyer feedback with you along the way.</p></div>
      <div class="card"><div class="icon">⚖️</div><h3>Expert negotiation</h3><p>I review every offer with you, beyond the price, to find the strongest terms and the surest path to closing.</p></div>
      <div class="card"><div class="icon">✅</div><h3>Smooth closing</h3><p>From inspection requests to final walkthrough, I manage the details so nothing slips through the cracks.</p></div>
    </div>
  </div>
</section>

<section class="section-alt" id="value">
  <div class="container grid-2">
    <div>
      <span class="eyebrow">Free, no obligation</span>
      <h2>What's your home worth?</h2>
      <p class="lead">Online estimates can be off by tens of thousands of dollars. Tell me about your home and I'll prepare a personal, data-backed valuation for you.</p>
      <ul class="checklist">
        <li>Recent comparable sales near you</li>
        <li>Current competition and market trends</li>
        <li>Upgrades that could raise your price</li>
      </ul>
    </div>
    <div class="card">
      <form name="home-valuation" method="POST" data-netlify="true">
        <input type="hidden" name="form-name" value="home-valuation">
        <div><label for="v-address">Property address</label><input id="v-address" name="address" required></div>
        <div class="form-row">
          <div><label for="v-name">Name</label><input id="v-name" name="name" required></div>
          <div><label for="v-phone">Phone</label><input id="v-phone" name="phone" type="tel"></div>
        </div>
        <div><label for="v-email">Email</label><input id="v-email" name="email" type="email" required></div>
        <div><label for="v-timeline">When are you thinking of selling?</label>
          <select id="v-timeline" name="timeline"><option>Just curious</option><option>Within 3 months</option><option>3 to 6 months</option><option>6+ months</option></select></div>
        <button class="btn" type="submit">Get my valuation</button>
        <div class="form-success">Thank you! Gary will be in touch shortly.</div>
      </form>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head"><span class="eyebrow">Questions sellers ask</span><h2>Seller FAQ</h2></div>
    <details><summary>How do you decide on a list price?</summary><p>I study recent sales of similar homes, active competition and current buyer demand, then walk you through the numbers so we choose a price together.</p></details>
    <details><summary>Do I need to make repairs before listing?</summary><p>Not always. I'll walk through your home and point out the few improvements most likely to pay off, and what you can safely leave alone.</p></details>
    <details><summary>How long will it take to sell?</summary><p>It depends on price, condition and the market. I'll share local averages for homes like yours during our first meeting.</p></details>
  </div>
</section>
{CTA}""")

# ---------------- TESTIMONIALS ----------------
page("testimonials.html",
 "Client Reviews | Gary Rollins",
 "Read what buyers and sellers say about working with Gary Rollins.",
f"""<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Client reviews</span>
    <h1>Don't just take my word for it.</h1>
    <p class="lead">The best measure of my work is how my clients feel at the closing table, and years later. Here's what some of them have to say.</p>
  </div>
</section>
<section>
  <div class="container">
    <div class="grid-3">
      {quote(1)}{quote(2)}{quote(3)}{quote(4)}{quote(5)}{quote(6)}
    </div>
  </div>
</section>
{CTA}""")

# ---------------- CONTACT ----------------
page("contact.html",
 "Contact Gary Rollins | Unlock Home with Gary",
 "Contact Gary Rollins to talk about buying or selling a home. Call, email or send a message.",
f"""<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Contact</span>
    <h1>Let's talk about your move.</h1>
    <p class="lead">No pressure and no obligation. Tell me a little about what you're planning and I'll get back to you, usually the same day.</p>
  </div>
</section>
<section>
  <div class="container grid-2">
    <div>
      <ul class="contact-list">
        <li><span class="icon">📞</span><div><strong>Call or text</strong>{PHONE}</div></li>
        <li><span class="icon">✉️</span><div><strong>Email</strong>{EMAIL}</div></li>
        <li><span class="icon">📍</span><div><strong>Office</strong>{ph("[Office address]")}<br>{BROKER}</div></li>
        <li><span class="icon">🕒</span><div><strong>Availability</strong>{ph("[Hours]")}</div></li>
      </ul>
    </div>
    <div class="card">
      <form name="contact" method="POST" data-netlify="true">
        <input type="hidden" name="form-name" value="contact">
        <div class="form-row">
          <div><label for="c-name">Name</label><input id="c-name" name="name" required></div>
          <div><label for="c-phone">Phone</label><input id="c-phone" name="phone" type="tel"></div>
        </div>
        <div><label for="c-email">Email</label><input id="c-email" name="email" type="email" required></div>
        <div><label for="c-interest">I'm interested in</label>
          <select id="c-interest" name="interest"><option value="buying">Buying a home</option><option value="selling">Selling a home</option><option value="both">Buying and selling</option><option value="other">Something else</option></select></div>
        <div><label for="c-msg">Message</label><textarea id="c-msg" name="message" placeholder="Tell me about your timeline, budget, or questions..."></textarea></div>
        <button class="btn" type="submit">Send message</button>
        <p class="form-note">Your information stays private and is never shared.</p>
        <div class="form-success">Thanks for reaching out! Gary will get back to you soon.</div>
      </form>
    </div>
  </div>
</section>
<script>
  (function () {{
    var i = new URLSearchParams(location.search).get('interest');
    if (i) document.getElementById('c-interest').value = i;
  }})();
</script>""")

print("ok")
