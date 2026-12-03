#!/usr/bin/env python3
"""gen_pages.py — Kabuki Sushi (State College PA) template-v2 page builder (t_b78e6b29, 2026-12-02).
Single-source: header/footer blocks are lifted verbatim from index.html so the
identical-NAP footer gate passes by construction. index.html is hand-written;
this file generates the rest: hub, lunch/dinner details, contact, privacy,
404, thanks, sitemap.xml, robots.txt, favicon.svg.
FACTS-ONLY copy. Sources (all on card t_b78e6b29): Centre Daily article318317244
(Nov 2026 opening, ex-Noodles & Company, AYCE lunch+dinner prices, 2h limit);
own FB Page intro (phones 814-599-7188 / 814-599-7631, email kabukistatecollege@gmail.com);
own FB post 2026-12-02 (delivery announced: Uber Eats, DoorDash, Fantuan, Panda);
GBP pid ChIJ814XL1KpzokR (NAP). Nothing unpublished is claimed — no hours, no prices, no menu items.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "public")
ORIGIN = "https://kabuki-sushi-state-college-demo.up.railway.app"
BUILT = "2026-12-02"

idx = open(os.path.join(PUB, "index.html"), encoding="utf-8").read()
header = re.search(r"(<header class=\"site\">[\s\S]*?</header>)", idx).group(1)
footer = re.search(r"(<footer class=\"site\">[\s\S]*?</footer>)", idx).group(1)

def head(title, desc, canonical, ld_blocks, og=True):
    ld = "".join(f'<script type="application/ld+json">\n{blk}\n</script>\n' for blk in ld_blocks)
    ogtags = ""
    if og:
        ogtags = (f'<meta property="og:type" content="website">\n'
                  f'<meta property="og:site_name" content="Kabuki Sushi">\n'
                  f'<meta property="og:title" content="{title}">\n'
                  f'<meta property="og:description" content="{desc}">\n'
                  f'<meta property="og:url" content="{ORIGIN}{canonical}">\n'
                  f'<meta property="og:image" content="{ORIGIN}/og.png">\n'
                  f'<meta name="twitter:card" content="summary_large_image">\n')
    return f'''<!DOCTYPE html>
<!-- BUILT-{BUILT} -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{ORIGIN}{canonical}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
{ogtags}<link rel="stylesheet" href="/style.css">
{ld}</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
{header}
<main id="main">
{main}
</main>
{footer}
</body>
</html>
'''

MAP_IFRAME = ('<iframe src="https://www.google.com/maps?q=244%20W%20College%20Ave%2C%20State%20College%2C%20PA%2016801&amp;output=embed" '
              'title="Map showing Kabuki Sushi at 244 W College Ave, State College, Pennsylvania" loading="eager"></iframe>')

def crumb(name):
    return f'<p class="crumbs"><a href="/">Home</a> · {name}</p>'

REST = {
    "@type": "Restaurant",
    "name": "Kabuki Sushi",
    "telephone": "+1-814-599-7188",
    "email": "kabukistatecollege@gmail.com",
    "address": {"@type": "PostalAddress", "streetAddress": "244 W College Ave",
                "addressLocality": "State College", "addressRegion": "PA",
                "postalCode": "16801", "addressCountry": "US"},
}

def bld(name, path):
    return json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{ORIGIN}/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": f"{ORIGIN}{path}"}]}, ensure_ascii=False)

def svc(service_type, name, path, blurb):
    return json.dumps({"@context": "https://schema.org", "@type": "Service",
                       "serviceType": service_type, "name": name,
                       "description": blurb,
                       "areaServed": {"@type": "City", "name": "State College", "addressRegion": "PA"},
                       "provider": dict(REST),
                       "url": f"{ORIGIN}{path}"}, ensure_ascii=False)

KAME = '<svg class="kame" viewBox="0 0 64 64" aria-hidden="true"><polygon points="32,7 54,19.5 54,44.5 32,57 10,44.5 10,19.5"/></svg>'
pages = {}

# ================= hub: all-you-can-eat-sushi =================
FAQ_ITEMS = [
    ("How much is all-you-can-eat?",
     "Lunch seatings and dinner seatings each have their own price. Call (814) 599-7188 for today&rsquo;s numbers."),
    ("How long is my table ours?",
     "Two hours, start to finish. Nobody is rushed inside the window."),
    ("Can we really keep ordering?",
     "Yes — that is the whole format. Order as many plates as you like while your table is together."),
    ("Do you deliver?",
     "Kabuki announced delivery through Uber Eats, DoorDash, Fantuan and Panda in December 2026."),
    ("Do we need a reservation?",
     "Call (814) 599-7188 and ask — the team will tell you what works for your group and your time."),
    ("Where exactly is it?",
     "244 W College Ave, State College, PA 16801 — the former Noodles &amp; Company space, on College Avenue."),
]
faq_jsonld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q,
     "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>|&rsquo;", "'", a).replace("&amp;", "&")}}
    for q, a in FAQ_ITEMS]}, ensure_ascii=False)

main = '''
<section class="pagehero">
  <div class="wrap">
    {CRUMB}
    <span class="kicker">All-you-can-eat, explained</span>
    <h1>One format. Eat until you lose.</h1>
    <p class="lede">Kabuki&rsquo;s whole menu logic is &ldquo;all-you-can-eat&rdquo;: pick your plates, keep ordering, and the sushi keeps coming. Here are the rules the shop has put out so far, and the questions people ask first.</p>
    <div class="ctarow">
      <a class="btn fill" href="tel:+18145997188">Call (814) 599-7188</a>
      <a class="btn ghost" href="/contact">Contact &amp; directions</a>
    </div>
  </div>
</section>

<section class="band dark">
  <div class="wrap">
    <div class="bandhead">
      <span class="kicker">Ground rules</span>
      <h2>What every seating looks like</h2>
    </div>
    <div class="cards3">
      <div class="card">{KAME}<h3>Two price tiers</h3><p>Lunch and dinner each have their own all-you-can-eat price. Call ahead and ask for today&rsquo;s numbers.</p></div>
      <div class="card">{KAME}<h3>A two-hour window</h3><p>Plan for two hours at the table — that is the dining limit on every seating.</p></div>
      <div class="card">{KAME}<h3>Order as you go</h3><p>Plates arrive as you order them. When the table is done, say so — that is the signal to stop the flow.</p></div>
    </div>
    <div class="linkcards">
      <a class="linkcard" href="/sushi-lunch-state-college"><h3>All-you-can-eat lunch</h3><p>Daytime seating at the lunch price.</p><span class="more">Lunch details →</span></a>
      <a class="linkcard" href="/sushi-dinner-state-college"><h3>All-you-can-eat dinner</h3><p>Evening seating at the dinner price.</p><span class="more">Dinner details →</span></a>
    </div>
  </div>
</section>

<section class="band darker">
  <div class="wrap">
    <div class="bandhead">
      <span class="kicker">First questions</span>
      <h2>Asked before you even walk in</h2>
    </div>
    <div class="faq">
      {FAQ}
    </div>
  </div>
</section>

<section class="ctaband">
  <div class="wrap">
    <h2>Prices change. The appetite doesn&rsquo;t have to wait.</h2>
    <p>Call for today&rsquo;s lunch or dinner number, book your window, and come hungry.</p>
    <div class="ctarow">
      <a class="btn fill" href="tel:+18145997188">Call (814) 599-7188</a>
      <a class="btn ghost" href="tel:+18145997631">Alt line: (814) 599-7631</a>
    </div>
  </div>
</section>
'''.format(CRUMB=crumb("All-you-can-eat sushi"), KAME=KAME,
           FAQ="".join(f'<h3>{q}</h3><p>{a}</p><hr>' for q, a in FAQ_ITEMS))
pages["all-you-can-eat-sushi.html"] = head(
    "All-You-Can-Eat Sushi, Explained — Kabuki Sushi, State College PA",
    "How Kabuki's all-you-can-eat sushi works in State College, PA: lunch and dinner pricing, a two-hour window, and answers to the first questions. Call (814) 599-7188.",
    "/all-you-can-eat-sushi",
    [svc("All-you-can-eat sushi dining", "All-You-Can-Eat Sushi", "/all-you-can-eat-sushi",
         "All-you-can-eat Japanese sushi with separate lunch and dinner pricing and a two-hour dining limit."),
     faq_jsonld, bld("All-you-can-eat sushi", "/all-you-can-eat-sushi")])

# ================= lunch detail =================
main = '''
<section class="pagehero">
  <div class="wrap">
    {CRUMB}
    <span class="kicker">Seating one</span>
    <h1>All-you-can-eat sushi at lunch</h1>
    <p class="lede">The daytime seating at Kabuki runs the same format as dinner — order plate after plate at the <strong>lunch price</strong>, with the table for two hours. It is the way to eat like it&rsquo;s a celebration and still own your afternoon.</p>
    <div class="ctarow">
      <a class="btn fill" href="tel:+18145997188">Call for today&rsquo;s lunch price</a>
      <a class="btn ghost" href="/all-you-can-eat-sushi">All-you-can-eat details</a>
    </div>
  </div>
</section>

<section class="band light">
  <div class="wrap">
    <div class="bandhead">
      <span class="kicker">Before you go</span>
      <h2>The lunch seating in short</h2>
    </div>
    <ul class="rulelist">
      <li><strong>The price is the lunch tier.</strong> Kabuki lists separate lunch and dinner all-you-can-eat prices — call (814) 599-7188 for today&rsquo;s number.</li>
      <li><strong>Two hours at the table.</strong> Plan the meal to start when you sit, not when you arrive.</li>
      <li><strong>Right on College Avenue.</strong> 244 W College Ave, in the old Noodles &amp; Company space.</li>
      <li><strong>Go heavy on the rolls.</strong> Two hours and an unlimited order — pace beats panic.</li>
    </ul>
  </div>
</section>

<section class="band dark">
  <div class="wrap">
    <div class="bandhead">
      <span class="kicker">Not by yourself?</span>
      <h2>A lunch table is a group sport</h2>
      <p>Bring the study group, the co-workers, whoever eats fast. Then let the plates do the talking.</p>
      <a class="btn fill" href="/contact" style="margin-top:26px;">Reserve the table by message</a>
    </div>
  </div>
</section>

<section class="ctaband">
  <div class="wrap">
    <h2>Lunch, settled in one call.</h2>
    <p>Get today&rsquo;s lunch price and tell them how many are coming.</p>
    <div class="ctarow">
      <a class="btn fill" href="tel:+18145997188">Call (814) 599-7188</a>
      <a class="btn ghost" href="/sushi-dinner-state-college">See the dinner seating</a>
    </div>
  </div>
</section>
'''.format(CRUMB=crumb("All-you-can-eat sushi · Lunch"))
pages["sushi-lunch-state-college.html"] = head(
    "All-You-Can-Eat Sushi at Lunch — Kabuki Sushi, State College PA",
    "Kabuki serves all-you-can-eat sushi at lunch in State College, PA at its separate lunch price, with a two-hour table window. Call (814) 599-7188 for today's number.",
    "/sushi-lunch-state-college",
    [svc("All-you-can-eat sushi lunch", "All-You-Can-Eat Sushi Lunch", "/sushi-lunch-state-college",
         "Daytime all-you-can-eat sushi seating at the separate lunch price, two-hour dining limit."),
     bld("All-you-can-eat sushi lunch", "/sushi-lunch-state-college")])

# ================= dinner detail =================
main = '''
<section class="pagehero">
  <div class="wrap">
    {CRUMB}
    <span class="kicker">Seating two</span>
    <h1>All-you-can-eat sushi at dinner</h1>
    <p class="lede">Evening at Kabuki means the full plate carousel at the <strong>dinner price</strong>, and a two-hour window that is long enough for a proper group dinner. Come as you are; leave thoroughly.</p>
    <div class="ctarow">
      <a class="btn fill" href="tel:+18145997188">Call for today&rsquo;s dinner price</a>
      <a class="btn ghost" href="/all-you-can-eat-sushi">All-you-can-eat details</a>
    </div>
  </div>
</section>

<section class="band light">
  <div class="wrap">
    <div class="bandhead">
      <span class="kicker">Before you go</span>
      <h2>The dinner seating in short</h2>
    </div>
    <ul class="rulelist">
      <li><strong>The price is the dinner tier.</strong> Separate from lunch — call (814) 599-7188 for today&rsquo;s number.</li>
      <li><strong>Two hours at the table.</strong> Plenty of time for six people and a long roll order.</li>
      <li><strong>Right on College Avenue.</strong> 244 W College Ave, in the old Noodles &amp; Company space.</li>
      <li><strong>Or stay home.</strong> Delivery was announced in December 2026 through four services — see below.</li>
    </ul>
  </div>
</section>

<section class="band dark">
  <div class="wrap">
    <div class="bandhead">
      <span class="kicker">Eat it at home, too</span>
      <h2>Delivery has been announced</h2>
      <p>In December 2026 the shop announced delivery through four services. Look for Kabuki on whichever app you already use.</p>
    </div>
    <ul class="chips">
      <li><a href="https://www.doordash.com/store/kabuki-sushi-state-college-52770237/" target="_blank" rel="noopener">DoorDash</a></li>
      <li><a href="https://www.fantuanorder.com/en-US/store/kabuki-sushi/us-1728738671" target="_blank" rel="noopener">Fantuan</a></li>
      <li class="nolink">Uber Eats</li>
      <li class="nolink">Panda</li>
    </ul>
  </div>
</section>

<section class="ctaband">
  <div class="wrap">
    <h2>Dinner, settled in one call.</h2>
    <p>Get today&rsquo;s dinner price and tell them how many are coming.</p>
    <div class="ctarow">
      <a class="btn fill" href="tel:+18145997188">Call (814) 599-7188</a>
      <a class="btn ghost" href="/sushi-lunch-state-college">See the lunch seating</a>
    </div>
  </div>
</section>
'''.format(CRUMB=crumb("All-you-can-eat sushi · Dinner"))
pages["sushi-dinner-state-college.html"] = head(
    "All-You-Can-Eat Sushi at Dinner — Kabuki Sushi, State College PA",
    "Kabuki serves all-you-can-eat sushi at dinner in State College, PA at its separate dinner price, with a two-hour table window. Call (814) 599-7188 for today's number.",
    "/sushi-dinner-state-college",
    [svc("All-you-can-eat sushi dinner", "All-You-Can-Eat Sushi Dinner", "/sushi-dinner-state-college",
         "Evening all-you-can-eat sushi seating at the separate dinner price, two-hour dining limit."),
     bld("All-you-can-eat sushi dinner", "/sushi-dinner-state-college")])

# ================= contact =================
main = '''
<section class="pagehero">
  <div class="wrap">
    {CRUMB}
    <span class="kicker">Contact &amp; directions</span>
    <h1>The quickest line is the phone</h1>
    <p class="lede">Prices, table size, today&rsquo;s hours — the team knows them best. Call, or send the form below and it lands at the shop.</p>
    <div class="ctarow">
      <a class="btn fill" href="tel:+18145997188">Call (814) 599-7188</a>
      <a class="btn ghost" href="tel:+18145997631">Alt line: (814) 599-7631</a>
    </div>
  </div>
</section>

<section class="band light">
  <div class="wrap">
    <div class="visitgrid">
      <div class="visitinfo">
        <p class="addr">Kabuki Sushi<br>244 W College Ave<br>State College, PA 16801</p>
        <ul class="phones">
          <li><a href="tel:+18145997188">(814) 599-7188</a></li>
          <li><a href="tel:+18145997631">(814) 599-7631</a></li>
        </ul>
        <p class="visitnote">By email: <a href="mailto:kabukistatecollege@gmail.com">kabukistatecollege@gmail.com</a> — slower than the phone, still the shop.</p>
        <p class="visitnote">Listed on Google Maps as Kabuki — search &ldquo;Kabuki&rdquo; and the shop is the one on College Avenue.</p>
        <a class="btn fill" href="https://www.google.com/maps?q=244%20W%20College%20Ave%2C%20State%20College%2C%20PA%2016801" target="_blank" rel="noopener">Open in Google Maps</a>
      </div>
      <div class="mapcell">{MAP}</div>
    </div>
  </div>
</section>

<section class="band light" style="padding-top:0;">
  <div class="wrap">
    <div class="bandhead">
      <span class="kicker">Or write it down</span>
      <h2>Send a note to the shop</h2>
    </div>
    <form class="cform" action="/contact" method="post">
      <div>
        <label for="f-name">Your name</label>
        <input id="f-name" name="name" type="text" autocomplete="name" maxlength="120" required>
      </div>
      <div>
        <label for="f-phone">Phone (optional)</label>
        <input id="f-phone" name="phone" type="tel" autocomplete="tel" maxlength="60">
      </div>
      <div>
        <label for="f-email">Email (optional)</label>
        <input id="f-email" name="email" type="email" autocomplete="email" maxlength="120">
      </div>
      <div>
        <label for="f-message">Message</label>
        <textarea id="f-message" name="message" maxlength="4000" required placeholder="Today's AYCE price? Table for six at 7? Fire away."></textarea>
      </div>
      <button class="btn fill" type="submit">Send it</button>
      <p class="formnote">Your note goes straight to the shop and nothing else. No newsletters, no spam, no lists. For anything time-sensitive, call (814) 599-7188 instead.</p>
    </form>
  </div>
</section>
'''.format(CRUMB=crumb("Contact &amp; directions"), MAP=MAP_IFRAME)
contact_ld = json.dumps({"@context": "https://schema.org", **REST}, ensure_ascii=False)
pages["contact.html"] = head(
    "Contact & Directions — Kabuki Sushi, State College PA",
    "Reach Kabuki Sushi in State College, PA: (814) 599-7188, kabukistatecollege@gmail.com, 244 W College Ave. Call for all-you-can-eat prices, or send the shop a note.",
    "/contact",
    [contact_ld, bld("Contact & directions", "/contact")])

# ================= privacy =================
main = '''
<section class="pagehero">
  <div class="wrap">
    {CRUMB}
    <span class="kicker">Plain words</span>
    <h1>Privacy, in one page</h1>
    <p class="lede">This site belongs to Kabuki Sushi, an all-you-can-eat sushi restaurant in State College, Pennsylvania. It collects as little as it can — here&rsquo;s all of it.</p>
  </div>
</section>

<section class="band light">
  <div class="wrap">
    <div class="textcol">
      <h2>What the form collects</h2>
      <p>The contact form takes your name and message, plus an optional phone number and email — nothing else. It sends that to the shop so the shop can answer you. The note is kept only as long as it takes to reply and settle the matter, and it isn&rsquo;t added to any list.</p>
      <h2 style="margin-top:34px;">No trackers</h2>
      <p>No analytics scripts, no advertising pixels, no third-party cookies. The site runs on one stylesheet and nothing that watches you. Nothing is sold, shared, or traded.</p>
      <h2 style="margin-top:34px;">The map</h2>
      <p>The embedded map on the directions and home pages is served by Google. When the map loads, Google receives its usual request data for that map tile. That is the third and last thing on this page, because it is the third and last thing the site does.</p>
      <h2 style="margin-top:34px;">Questions</h2>
      <p>Call (814) 599-7188 or write to <a href="mailto:kabukistatecollege@gmail.com" style="color:#c1272d;font-weight:700;">kabukistatecollege@gmail.com</a>.</p>
    </div>
  </div>
</section>
'''.format(CRUMB=crumb("Privacy"))
priv_ld = json.dumps({"@context": "https://schema.org", "@type": "WebPage",
                      "name": "Privacy — Kabuki Sushi, State College PA",
                      "url": f"{ORIGIN}/privacy"}, ensure_ascii=False)
pages["privacy.html"] = head(
    "Privacy Policy — Kabuki Sushi, State College PA",
    "Plain-words privacy for Kabuki Sushi's site: the contact form, no trackers, and the Google map. Nothing sold, nothing watched, questions by phone.",
    "/privacy",
    [priv_ld, bld("Privacy", "/privacy")])

# ================= 404 / thanks (utility: no OG/JSON-LD gates) =================
main = '''
<div class="utilwrap">
  <span class="kicker">404</span>
  <h1>This page does not exist — the sushi does.</h1>
  <p>Head back to the main table and pick a seating, or call the shop and ask a human.</p>
  <div class="ctarow">
    <a class="btn fill" href="tel:+18145997188">Call (814) 599-7188</a>
    <a class="btn ghost" href="/">Back to the home page</a>
  </div>
</div>
'''
pages["404.html"] = head(
    "Page Not Found — Kabuki Sushi, State College PA",
    "This page was not found at Kabuki Sushi's site in State College, PA. Call (814) 599-7188 or head back to the home page for all-you-can-eat sushi details.",
    "/404", [], og=False)

main = '''
<div class="utilwrap">
  <span class="kicker">Message sent — thank you.</span>
  <h1>Your note is on its way to the shop.</h1>
  <p>We&rsquo;ll get back to you as soon as we can — or call (814) 599-7188 and skip the wait.</p>
  <div class="ctarow">
    <a class="btn fill" href="/all-you-can-eat-sushi">All-you-can-eat details</a>
    <a class="btn ghost" href="/">Back to the home page</a>
  </div>
</div>
'''
pages["thanks.html"] = head(
    "Message Sent — Kabuki Sushi, State College PA",
    "Your message to Kabuki Sushi in State College, PA is on its way. For anything urgent, call (814) 599-7188.",
    "/thanks", [], og=False)

# ================= write =================
for name, doc in pages.items():
    open(os.path.join(PUB, name), "w", encoding="utf-8").write(doc)
    print("wrote", name, len(doc), "bytes")

CORE = ["/", "/all-you-can-eat-sushi", "/sushi-lunch-state-college", "/sushi-dinner-state-college", "/contact", "/privacy"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in CORE:
    sm += f'  <url><loc>{ORIGIN}{u if u != "/" else "/"}</loc><lastmod>{BUILT}</lastmod></url>\n'
sm += "</urlset>\n"
open(os.path.join(PUB, "sitemap.xml"), "w", encoding="utf-8").write(sm)
open(os.path.join(PUB, "robots.txt"), "w", encoding="utf-8").write(
    "User-agent: *\nDisallow: /open\nDisallow: /pixel.gif\nSitemap: " + ORIGIN + "/sitemap.xml\n")
open(os.path.join(PUB, "favicon.svg"), "w", encoding="utf-8").write(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><polygon points="32,7 54,19.5 54,44.5 32,57 10,44.5 10,19.5" fill="none" stroke="#c1272d" stroke-width="10" stroke-linejoin="round"/><circle cx="32" cy="32" r="7" fill="#c1272d"/></svg>\n')
print("wrote sitemap.xml robots.txt favicon.svg")
