#!/usr/bin/env python3
"""Build stats.html (Med spa software + marketing statistics) from first-party releases and data/stats-final.json."""
import json, os, html
os.chdir(os.path.dirname(os.path.abspath(__file__)))
H = open('_header.html').read().replace('style="color:var(--accent)"', '')
F = open('_footer.html').read()
HOME = os.path.expanduser('~')
bench = json.load(open(f'{HOME}/mbc-bench/release.json'))
census = json.load(open(f'{HOME}/mbc-census/release.json'))
ads = json.load(open(f'{HOME}/ads-intel/ad-stats-study/release.json'))
share = json.load(open('data/booking-platform-share.json'))
final = json.load(open('data/stats-final.json')) if os.path.exists('data/stats-final.json') else {"sections": [], "faq": []}
esc = lambda s: html.escape(str(s), quote=True)
A = bench['all']

# ---- sources (numbered) ----
SRC = []
def cite(name, url):
    for i, (n, u) in enumerate(SRC):
        if u == url:
            return i + 1
    SRC.append((name, url)); return len(SRC)

FP_BENCH = cite('MoreBookedConsults, Med Spa Online Booking Benchmark (509 med spa websites, October 2026)', 'https://morebookedconsults.com/blog/med-spa-booking-statistics/')
FP_CENSUS = cite('MoreBookedConsults, U.S. Med Spa Census 2026 (31,689 Google listings, September 2026)', 'https://morebookedconsults.com/blog/med-spa-census/')
FP_ADS = cite('MoreBookedConsults, Med Spa Advertising Statistics 2026 (570 Meta ads, October 2026)', 'https://morebookedconsults.com/blog/med-spa-advertising-statistics/')
sup = lambda n: f'<sup><a href="#src-{n}">[{n}]</a></sup>'

def card(v, label, note='', n=None):
    return f'<div class="st"><b>{v}</b><span>{label}</span>{f"<small>{note}</small>" if note else ""}{sup(n) if n else ""}</div>'

def bars(rows, unit='%', maxv=None, cls=''):
    maxv = maxv or max(r[1] for r in rows)
    return '<div class="bars ' + cls + '">' + ''.join(
        f'<div class="br"><span class="bl">{esc(n)}</span><span class="bt"><i style="width:{v / maxv * 100:.1f}%"></i></span><b>{v:g}{unit}</b></div>' for n, v in rows) + '</div>'

LOGO = {'Boulevard': 'boulevard.png', 'Aesthetic Record': 'aestheticrecord.png', 'Vagaro': 'vagaro.png', 'Zenoti': 'zenoti.png', 'Moxie': 'moxie.png',
        'Mangomint': 'mangomint.png', 'PatientNow': 'patientnow.png', 'GlossGenius': 'glossgenius.jpg', 'Jane': 'jane.jpg', 'Square Appointments': 'square-appointments.jpg',
        'Acuity': 'acuity.jpg', 'Mindbody': 'mindbody.jpg', 'AestheticsPro': 'aestheticspro.png', 'OptiMantra': 'optimantra.png'}
SLUG = {'Boulevard': 'boulevard', 'Aesthetic Record': 'aesthetic-record', 'Vagaro': 'vagaro', 'Zenoti': 'zenoti', 'Moxie': 'moxie', 'Mangomint': 'mangomint',
        'PatientNow': 'patientnow', 'GlossGenius': 'glossgenius', 'Jane': 'jane', 'Square Appointments': 'square-appointments', 'Acuity': 'acuity',
        'Mindbody': 'mindbody', 'AestheticsPro': 'aestheticspro', 'OptiMantra': 'optimantra'}

def share_rows():
    out = ''
    top = share['platforms'][0]['pctOfBooking']
    for p in share['platforms']:
        n = p['name']
        f = LOGO.get(n)
        icon = f'<span class="lg sm"><img src="logos/{f}" alt="" onerror="this.parentNode.classList.add(\'nol\');this.remove()"></span>' if f and os.path.exists('logos/' + f) else '<span class="lg sm nol"></span>'
        name = f'<a href="{SLUG[n]}.html">{esc(n)}</a>' if n in SLUG and os.path.exists(SLUG[n] + '.html') else esc(n)
        out += f'<div class="sr">{icon}<span class="sn">{name}</span><span class="bt"><i style="width:{p["pctOfBooking"] / top * 100:.1f}%"></i></span><b>{p["pctOfBooking"]:.1f}%</b><small>{p["sites"]} sites</small></div>'
    return out

def third_party_sections():
    out = ''
    for s in final['sections']:
        cards = ''.join(card(c['v'], c['label'], c.get('note', ''), cite(c['src'], c['url'])) for c in s.get('cards', []))
        rows = ''.join(f'<li><span>{r["stat"]}{sup(cite(r["src"], r["url"]))}</span></li>' for r in s.get('list', []))
        chart = ''
        if s.get('bars'):
            chart = f'<div class="chart"><h3>{s["bars"]["title"]}</h3>{bars([(b[0], b[1]) for b in s["bars"]["rows"]], s["bars"].get("unit", "%"))}<p class="cap">{s["bars"]["cap"]}{sup(cite(s["bars"]["src"], s["bars"]["url"]))}</p></div>'
        out += f'''<section class="sec ss" id="{s["id"]}"><div class="wrap">
  <div class="sh"><h2>{s["h2"]}</h2>{"".join(f"<p>{p}</p>" for p in s["intro"])}</div>
  {f'<div class="sts">{cards}</div>' if cards else ''}
  {chart}
  {f'<ul class="slist">{rows}</ul>' if rows else ''}
</div></section>'''
    return out

# ---- first-party numbers ----
ob, one, nob, nb1 = A['online_booking'], A['booking_1tap'], A['no_booking'], A['neither_book_nor_call_first']
seg = bench.get('segments', {})
treat = [(t['treatment'], t['pct']) for t in ads['treatmentMix'] if t['pct'] >= 5]

TP = third_party_sections()
faq_items = [
    ("What booking software do most med spas use?", f"In our crawl of {share['sites']} med spa websites in October 2026, the most common booking systems were Aesthetic Record, Boulevard and Vagaro, followed by Square Appointments, Jane and Moxie. No single platform had more than {share['platforms'][0]['pctOfBooking']:.0f}% of the spas with online booking."),
    ("How many med spas offer online booking?", f"{ob['pct']}% of the med spa websites we checked let clients reach online booking within 3 taps of the homepage, and {one['pct']}% had it one tap away. About {nob['pct']:.0f}% had no online booking we could find."),
    ("How many med spas run online ads?", f"In our census of {census['listings']:,} med spa Google listings, {census['either_ad_tag_pct']}% of websites we could read had a Meta pixel or Google Ads tag installed, which is a minimum estimate of how many advertise."),
    ("How many reviews does a typical med spa have?", f"The median med spa on Google has a {census['median_rating']:.1f} star rating and {census['median_reviews']} reviews, and {census['under_10_reviews_pct']}% have fewer than 10 reviews."),
] + [tuple(x) for x in final.get('faq', [])] + [
    ("Can I use these statistics?", "Yes. Please link to this page as the source and mention the date the data was collected."),
]
faq = ''.join(f'<details><summary>{esc(q)}</summary><p>{a}</p></details>' for q, a in faq_items)
sources = ''.join(f'<li id="src-{i + 1}">{esc(n)}. <a href="{esc(u)}" rel="nofollow noopener" target="_blank">{esc(u)}</a></li>' for i, (n, u) in enumerate(SRC))
schema = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": html.unescape(__import__('re').sub('<[^>]+>', '', a))}} for q, a in faq_items]})
hero_cards = final.get('heroCards', [])
hc = card(f"{share['platforms'][0]['pctOfBooking']:.0f}%", "Top booking platform's share", f"No platform dominates ({share['withBooking']} spas)", FP_BENCH) + \
     card(f"{ob['pct']:.0f}%", 'Offer online booking', 'Within 3 taps of the homepage', FP_BENCH) + \
     card(f"{census['either_ad_tag_pct']:.0f}%", 'Have ad tracking installed', 'Meta pixel or Google Ads tag', FP_CENSUS) + \
     ''.join(card(c['v'], c['label'], c.get('note', ''), cite(c['src'], c['url'])) for c in hero_cards[:1])

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Med Spa Software Statistics</title>
<meta name="description" content="Med spa software, booking, financing and marketing statistics for 2026, including first-party data on which booking software {share['sites']} med spas use.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Young+Serif&family=DM+Serif+Display&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
<link rel="stylesheet" href="stats.css">
<script type="application/ld+json">{schema}</script>
<link rel="stylesheet" href="theme-v5.css">
</head>
<body>
{H}
<div class="wrap crumbs"><a href="index.html">Home</a><span>›</span>Industry statistics</div>

<section class="sx-hero">
  <div class="wrap">
    <div class="sx-box">
      <h1>Med spa software and marketing statistics <span>2026</span></h1>
      <p class="sx-sub">Which booking software med spas really use, how many offer online booking, how they advertise, and what owners spend on software, financing and marketing.</p>
      <p class="sx-sub">The first sections are our own data from thousands of med spa websites, Google listings and ads, and every figure links to its source.</p>
      <div class="sx-meta">
        <div class="by"><img src="gabe.webp" alt="Gabe Meierotto" width="44" height="44"><span>By <b>Gabe Meierotto</b>, former Director of CRO at LaserAway</span></div>
        <span class="pill">Updated December 2026</span>
        <a class="pill" href="#cite">Cite this page</a>
        <a class="pill" href="#sources">{{NSRC}} sources</a>
      </div>
      <div class="sts hero-sts">{hc}</div>
    </div>
  </div>
</section>

<nav class="sx-toc"><div class="wrap">
  <a href="#booking-software">Booking software share</a><a href="#online-booking">Online booking</a><a href="#online-presence">Online presence</a><a href="#advertising">Advertising</a>{"".join(f'<a href="#{s["id"]}">{s["toc"]}</a>' for s in final['sections'])}<a href="#faq">FAQ</a><a href="#method">Methodology</a>
</div></nav>

<section class="sec ss" id="booking-software"><div class="wrap">
  <div class="sh"><span class="fp">Our data</span><h2>Which booking software do med spas use?</h2>
    <p>We checked {share['sites']} randomly sampled med spa websites in October 2026 and recorded the booking system behind each "Book" button.</p>
    <p>Of the {share['withBooking']} spas with online booking, no single platform had more than {share['platforms'][0]['pctOfBooking']:.0f}% of the market.</p>
  </div>
  <div class="chart wide">
    <h3>Share of med spas with online booking, by booking platform</h3>
    <div class="share">{share_rows()}</div>
    <p class="cap">Base: {share['withBooking']} med spa websites with online booking, from a random sample of {share['sites']} live sites. "Other or custom" includes Calendly, Booksy, Phorest and in-house forms. "Website builder tools" are Wix and GoDaddy booking.{sup(FP_BENCH)}</p>
  </div>
  <div class="insight"><b>What this means for owners</b><p>The market is split between med spa specialists (Aesthetic Record, Boulevard, Moxie, Zenoti) and general booking tools (Vagaro, Square, Jane, Acuity).</p><p>If a general tool works for you today, the switch to a med spa platform is worth a look once you sell memberships or chart injections.</p><a class="btn-o" href="software.html">Compare med spa software</a></div>
</div></section>

<section class="sec ss" id="online-booking"><div class="wrap">
  <div class="sh"><span class="fp">Our data</span><h2>How many med spas offer online booking?</h2>
    <p>{ob['pct']}% of med spa websites let a client reach online booking within 3 taps of the homepage on a phone.</p>
    <p>That leaves roughly 1 in 3 spas asking new clients to call or fill out a form.</p>
  </div>
  <div class="sts">
    {card(f"{ob['pct']}%", 'Online booking within 3 taps', f"{ob['count']} of {ob['base']} sites", FP_BENCH)}
    {card(f"{one['pct']}%", 'Booking one tap away', 'Or on the homepage itself', FP_BENCH)}
    {card(f"{nob['pct']}%", 'No online booking found', 'Call or form only', FP_BENCH)}
    {card(f"{nb1['pct']}%", 'No book or call button', 'On the first mobile screen', FP_BENCH)}
  </div>
  <div class="chart">
    <h3>What a new client sees on a med spa's mobile homepage</h3>
    {bars([('Book button on the homepage', A['book_btn_any']['pct']), ('Tap-to-call anywhere', A['tel_any']['pct']), ('Book button on first screen', A['book_btn_first']['pct']), ('Tap-to-call on first screen', A['tel_first']['pct']), ('Chat or text widget', A['chat']['pct']), ('Text-us link', A['sms']['pct'])], '%', 100)}
    <p class="cap">Share of {A['sites']} med spa mobile homepages, October 2026.{sup(FP_BENCH)}</p>
  </div>
</div></section>

<section class="sec ss" id="online-presence"><div class="wrap">
  <div class="sh"><span class="fp">Our data</span><h2>How med spas show up online</h2>
    <p>We counted {census['listings']:,} open Google listings with the primary category "Medical spa" in September 2026, about {census['per100k_us']:.1f} for every 100,000 Americans.</p>
    <p>{census['ownership']['single_site_pct']}% are single-location businesses, so most med spas buy software and marketing as small, owner-run companies.</p>
  </div>
  <div class="sts">
    {card(f"{census['listings']:,}", 'Med spa Google listings', 'Primary category Medical spa', FP_CENSUS)}
    {card(f"{census['ownership']['single_site_pct']}%", 'Single-location', f"{census['ownership']['chain_5plus_pct']}% belong to 5+ location brands", FP_CENSUS)}
    {card(f"{census['no_website_pct']}%", 'Have no website', f"Another {census['platform_page_pct']}% use only a booking or social page", FP_CENSUS)}
    {card(f"{census['median_reviews']}", 'Median Google reviews', f"{census['under_10_reviews_pct']}% have fewer than 10", FP_CENSUS)}
  </div>
  <div class="two">
    <div class="chart"><h3>Marketing tools found on med spa websites</h3>
      {bars([('Link to Instagram', census['instagram_link_pct']), ('Link to Facebook', census['facebook_link_pct']), ('Meta pixel or Google Ads tag', census['either_ad_tag_pct']), ('Link to TikTok', census['tiktok_link_pct']), ('Meta pixel', census['meta_pixel_pct']), ('Google Ads tag', census['google_ads_tag_pct'])], '%', 100)}
      <p class="cap">Share of {census['sites_read']:,} med spa homepages we could read. Ad tags are a minimum estimate of who advertises.{sup(FP_CENSUS)}</p></div>
    <div class="chart"><h3>Meta pixel installed: single spas vs chains</h3>
      {bars([('Single-location spas', census['meta_pixel_pct_single']), ('5+ location brands', census['meta_pixel_pct_chain'])], '%', 100, 'big')}
      <p class="cap">Chains are more than twice as likely to have Meta ad tracking set up.{sup(FP_CENSUS)}</p></div>
  </div>
</div></section>

<section class="sec ss" id="advertising"><div class="wrap">
  <div class="sh"><span class="fp">Our data</span><h2>How med spas advertise</h2>
    <p>We read {ads['ads']} active Meta ads from {ads['advertisers']} U.S. med spas and aesthetic practices in October 2026.</p>
    <p>Independent spas lead with prices far more often than chains do.</p>
  </div>
  <div class="sts">
    {card(f"{ads['price']['all']}%", 'Ads that show a price', f"Independents {ads['price']['indie']}% vs chains {ads['price']['chain']}%", FP_ADS)}
    {card(f"{ads['anyOffer']['all']}%", 'Ads with any offer', 'Price, discount, freebie or deadline', FP_ADS)}
    {card(f"${ads['botoxUnit']['median']:.0f}", 'Median advertised Botox price', f"Per unit, {ads['botoxUnit']['advertisers']} advertisers", FP_ADS)}
    {card(f"{ads['free']['all']}%", 'Ads offering something free', 'Consult, add-on or bonus', FP_ADS)}
  </div>
  <div class="chart"><h3>What med spa ads promote</h3>
    {bars(treat, '%')}
    <p class="cap">Share of {ads['ads']} Meta ads by main treatment.{sup(FP_ADS)}</p></div>
</div></section>

{TP}

<section class="sec ss" id="faq"><div class="wrap"><div class="sh"><h2>Frequently asked questions</h2></div><div class="faq">{faq}</div></div></section>

<section class="sec ss" id="method"><div class="wrap narrow">
  <div class="sh"><h2>Methodology</h2></div>
  <p><b>Booking software share and online booking.</b> We drew a random sample of 600 own-domain med spa websites from Google listings with the primary category "Medical spa" and checked each on a phone-sized browser on October 16, 2026.</p>
  <p>509 sites were live and readable, and we followed the main book button up to 3 taps to identify the booking platform from its links and scripts.</p>
  <p>We hand-checked sites where no booking was found.</p>
  <p><b>Online presence.</b> We pulled every open Google listing with the primary category "Medical spa" in September 2026 ({census['listings']:,} listings) and read {census['sites_read']:,} homepages for ad tags and social links.</p>
  <p>Chains were grouped by shared domain.</p>
  <p><b>Advertising.</b> We collected active Meta ads from U.S. med spas on October 4, 2026, removed non-providers and ads without readable copy, and coded {ads['ads']} ads for prices, offers and treatments.</p>
  <p><b>Third-party figures.</b> Every other number links to the original publisher.</p>
  <p>Many operations figures come from software companies' own customer data, so we name the company next to each one.</p>
</div></section>

<section class="sec ss" id="cite"><div class="wrap narrow">
  <div class="cite"><b>Cite this page</b><p id="citeTxt">MoreBookedConsults. "Med Spa Software and Marketing Statistics 2026." Updated December 2026. https://morebookedconsults.com/med-spa-software-statistics/</p><button class="btn-o" onclick="navigator.clipboard&&navigator.clipboard.writeText(document.getElementById('citeTxt').textContent);this.textContent='Copied'">Copy citation</button></div>
</div></section>

<section class="sec ss" id="sources"><div class="wrap narrow"><div class="sh"><h2>Sources</h2></div><ol class="srcs">{sources}</ol></div></section>

{F}
</body>
</html>
'''
page = page.replace('{NSRC}', str(len(SRC)))
open('stats.html', 'w').write(page)
print('built stats.html with', len(SRC), 'sources')
