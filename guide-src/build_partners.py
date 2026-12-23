#!/usr/bin/env python3
"""Build the partner list pages + partners hub.
Data: data/partner-<category>.json (written by research agents; facts sourced from each company's own site, dated).
Usage: python3 build_partners.py           -> every category with a data file, plus partners.html
Styles: site.css + list.css. Header/footer from _header.html/_footer.html.
No scores: we have not evaluated these vendors, so companies are listed, not ranked.
"""
import json, os, html
os.chdir(os.path.dirname(os.path.abspath(__file__)))
esc = lambda s: html.escape(str(s), quote=True)
CK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>'
XX = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round"><path d="M18 6 6 18M6 6l12 12"/></svg>'
H0 = open('_header.html').read().replace('style="color:var(--accent)"', '')
H = H0.replace('href="partners.html"', 'href="partners.html" style="color:var(--accent)"', 1)
F = open('_footer.html').read()

# category -> page config
PAGES = {
    'good-faith-exams': dict(file='good-faith-exam-services.html', url='/good-faith-exam-services/', nav='Good faith exams',
        title='Best Good Faith Exam Services for Med Spas', h1='Best good faith exam services <span>for med spas</span>',
        noun='good faith exam service', plural='good faith exam services', short='GFE services',
        sub='We compared {n} telehealth good faith exam services on price per exam, states covered and how the exam works, so you can clear new clients before treatment.',
        meta='Compare {n} good faith exam services for med spas: price per exam, states covered, wait times and what to ask before you sign up. Facts checked December 2026.',
        logos={'qualiphy': 'qualiphy.png'}),
    'medical-directors': dict(file='med-spa-medical-director.html', url='/med-spa-medical-director/', nav='Medical directors',
        title='Med Spa Medical Director Services', h1='Med spa medical director services <span>compared</span>',
        noun='medical director service', plural='medical director services', short='medical director services',
        sub='We compared {n} companies that find or supply a medical director for med spas, on price, states covered and what the physician actually does.',
        meta='Compare {n} medical director services for med spas: monthly cost, states covered, chart review and what to ask before you sign. Facts checked December 2026.',
        logos={'moxie': 'moxie.png'}),
    'consultants': dict(file='best-med-spa-consultants.html', url='/best-med-spa-consultants/', nav='Consultants',
        title='Best Med Spa Consultants', h1='Best med spa consultants <span>for 2026</span>',
        noun='med spa consultant', plural='med spa consultants', short='consultants',
        sub='We compared {n} med spa business consultants on what they help with, how they charge and who they fit, from opening a spa to fixing one that has stalled.',
        meta='Compare {n} med spa consultants and consulting firms: startup help, operations, pricing and what to ask before you hire one. Facts checked December 2026.',
        logos={'acara-partners': 'acara.png', 'acara': 'acara.png', 'illumination-consulting': 'illumination.png', 'illumination': 'illumination.png'}),
    'insurance': dict(file='med-spa-insurance.html', url='/med-spa-insurance/', nav='Insurance',
        title='Med Spa Insurance: Malpractice and Liability Options', h1='Med spa insurance <span>options compared</span>',
        noun='med spa insurance provider', plural='med spa insurance providers', short='insurance options',
        sub='We compared {n} carriers, programs and brokers that cover med spas, on what they write, who they cover and how to get a quote.',
        meta='Compare {n} med spa insurance options: malpractice, general liability and business coverage for owners and providers, plus what to ask before you buy. Checked December 2026.',
        logos={'cmf-group': 'cmf.png', 'cmf': 'cmf.png', 'heffernan': 'heffernan.png', 'heffernan-insurance-brokers': 'heffernan.png', 'hiscox': 'hiscox.png'}),
    'supplies': dict(file='med-spa-supply-companies.html', url='/med-spa-supply-companies/', nav='Supply companies',
        title='Med Spa Supply Companies', h1='Med spa supply companies <span>compared</span>',
        noun='med spa supplier', plural='med spa supply companies', short='suppliers',
        sub='We compared {n} manufacturers, distributors and skincare brands med spas buy from, on how to open an account, what they require and what to watch for.',
        meta='Compare {n} med spa supply companies: injectable manufacturer accounts, medical distributors and backbar skincare, plus what to ask before you order. Checked December 2026.',
        logos={}),
    'franchises': dict(sort='units', sortNote='Sorted by clinics open, most first.',
        note='Costs, fees, royalties and clinic counts come from each brand\'s Franchise Disclosure Document (the year is on each card). They are listed, not ranked.',
        file='med-spa-franchises.html', url='/med-spa-franchises/', nav='Franchises',
        title='Med Spa Franchises: Costs and Terms Compared', h1='Med spa franchises <span>compared</span>',
        noun='med spa franchise', plural='med spa franchises', short='franchises',
        sub='We compared {n} med spa franchise brands on startup cost, franchise fee and royalty, using each brand\'s own franchise disclosure numbers.',
        meta='Compare {n} med spa franchises: initial investment, franchise fee, royalty and terms from each brand\'s disclosure documents, plus what to ask. Checked December 2026.',
        logos={}),
    'website-design': dict(hub=False, parent=('agencies.html', 'Marketing agencies'), file='best-med-spa-website-design-companies.html', url='/best-med-spa-website-design-companies/', nav='Website designers',
        title='Best Med Spa Website Design Companies', h1='Best med spa website design companies <span>for 2026</span>',
        noun='med spa website designer', plural='med spa website design companies', short='website designers',
        sub='We compared {n} companies that build med spa websites on price, platform, who owns the site and how long the build takes.',
        meta='Compare {n} med spa website design companies: build price, platform, site ownership and launch time, plus what to ask before you sign. Checked December 2026.',
        logos={}),
    'ai-receptionists': dict(sort='baa', sortNote='Tools that sign a HIPAA business associate agreement come first. Within that, published prices come first, cheapest first.', hub=False, parent=('software.html', 'Software'), file='best-ai-receptionist-for-med-spas.html', url='/best-ai-receptionist-for-med-spas/', nav='AI receptionists',
        title='Best AI Receptionist for Med Spas', h1='Best AI receptionists <span>for med spas</span>',
        noun='AI receptionist', plural='AI receptionists for med spas', short='AI receptionists',
        sub='We compared {n} AI phone and text receptionists on price, which booking systems they connect to and what happens when they can\'t answer.',
        meta='Compare {n} AI receptionists for med spas: price, booking software integrations, call handling and what to ask before you sign. Checked December 2026.',
        logos={}),
    'iv-marketing': dict(hub=False, parent=('agencies.html', 'Marketing agencies'), file='best-iv-therapy-marketing-agencies.html', url='/best-iv-therapy-marketing-agencies/', nav='IV therapy marketing',
        title='Best IV Therapy Marketing Agencies', h1='Best IV therapy marketing agencies <span>for 2027</span>',
        noun='IV therapy marketing agency', plural='IV therapy marketing agencies', short='agencies',
        sub='We compared {n} marketing agencies that work with IV therapy and hydration clinics, on services, price and contract terms.',
        meta='Compare {n} IV therapy marketing agencies: services, published prices, contract terms and what to ask before you hire one.',
        logos={}),
    'weight-loss-marketing': dict(hub=False, parent=('agencies.html', 'Marketing agencies'), file='best-weight-loss-clinic-marketing-agencies.html', url='/best-weight-loss-clinic-marketing-agencies/', nav='Weight loss clinic marketing',
        title='Best Weight Loss Clinic Marketing Agencies', h1='Best weight loss clinic marketing agencies <span>for 2027</span>',
        noun='weight loss clinic marketing agency', plural='weight loss clinic marketing agencies', short='agencies',
        sub='We compared {n} agencies that market medical weight loss clinics, on services, price, contract terms and how they handle ad rules.',
        meta='Compare {n} weight loss clinic marketing agencies: services, prices, contracts and ad-policy experience, plus what to ask before you hire.',
        logos={}),
    'ps-website-design': dict(hub=False, parent=('agencies.html', 'Marketing agencies'), file='best-plastic-surgery-website-design-companies.html', url='/best-plastic-surgery-website-design-companies/', nav='Plastic surgery websites',
        title='Best Plastic Surgery Website Design Companies', h1='Best plastic surgery website design companies <span>for 2027</span>',
        noun='plastic surgery website designer', plural='plastic surgery website design companies', short='website designers',
        sub='We compared {n} companies that build plastic surgery websites on price, platform, who owns the site and how long the build takes.',
        meta='Compare {n} plastic surgery website design companies: build price, platform, ownership and launch time, plus what to ask before you sign.',
        logos={}),
}
AGLOGO = {a['slug']: a.get('logo') for a in json.load(open('data/agencies.json'))['agencies']}
import datetime, zoneinfo
TODAY = os.environ.get('AS_OF') or datetime.datetime.now(zoneinfo.ZoneInfo('America/Chicago')).strftime('%Y-%m-%d')  # AS_OF=YYYY-MM-DD: build the pages as they will look on that day (export_live.py uses it)
SCHED = json.load(open('data/schedule.json'))
PREVIEW = os.environ.get('PREVIEW') == '1'   # PREVIEW=1 builds pages before their liveOn date (local review only)
# a page with a liveOn date (drip schedule) is only built, linked and exported from that day on
DATA = {c: json.load(open(f'data/partner-{c}.json')) for c in PAGES
        if os.path.exists(f'data/partner-{c}.json') and (PREVIEW or SCHED.get(PAGES[c]['file'], {}).get('liveOn', '') <= TODAY)}

STYLE = '''<style>
.lg.ini{display:grid;place-items:center;background:var(--accent-soft);color:var(--accent);font-weight:700;font-size:18px;font-family:var(--sans)}
.pt-model{font-size:15.5px;color:var(--ink)}
.pt-facts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:16px}
.pt-facts div{background:#F7EFF1;border-radius:14px;padding:10px 12px}
.pt-facts dt{font-size:12px;font-weight:700;color:var(--soft);text-transform:uppercase;letter-spacing:.04em}
.pt-facts dd{font-size:14.5px;font-weight:600;margin-top:2px}
.pt-claim{font-size:14px;color:var(--soft);margin-top:12px}
.pt-claim b{color:var(--ink)}
.tips{list-style:none;display:flex;flex-direction:column;gap:12px;counter-reset:t}
.tips li{display:flex;gap:14px;font-size:16px;background:var(--card);border-radius:18px;padding:16px 18px;box-shadow:0 20px 34px -32px rgba(61,24,56,.55)}
.tips li::before{counter-increment:t;content:counter(t);font-family:var(--serif);font-size:22px;color:var(--accent);min-width:24px}
.hub{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
.hub a{display:block;background:var(--card);border-radius:26px;padding:26px;box-shadow:0 24px 40px -36px rgba(61,24,56,.55)}
.hub a:hover h2{color:var(--accent)}
.hub h2{font-size:26px}
.hub p{color:var(--soft);margin-top:8px;font-size:15.5px}
.hub span{display:inline-block;margin-top:14px;font-weight:700;color:var(--accent);font-size:14.5px}
@media (max-width:760px){.pt-facts{grid-template-columns:1fr}.hub{grid-template-columns:1fr}}
</style>
'''


def head(title, desc, ld=''):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Young+Serif&family=DM+Serif+Display&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
<link rel="stylesheet" href="list.css">
{STYLE}{f'<script type="application/ld+json">{ld}</script>' if ld else ''}
<link rel="stylesheet" href="theme-v5.css">
</head>
<body>
{H}'''


def logo(cfg, c):
    f = cfg['logos'].get(c['slug']) or AGLOGO.get(c['slug'])
    if f and os.path.exists(f'logos/{f}'):
        return f'<span class="lg"><img src="logos/{f}" alt="{esc(c["name"])} logo"></span>'
    ini = ''.join(w[0] for w in c['name'].replace('&', ' ').split() if w[:1].isalnum())[:2].upper()
    return f'<span class="lg ini" aria-hidden="true">{esc(ini)}</span>'


NEED = {'med-spa-medical-director.html': 'Medical director', 'best-med-spa-website-design-companies.html': 'New website'}


def card(cfg, c):
    facts = [('Price', c.get('price') or 'Quote'), ('Contract', c.get('contract') or 'Not stated'), ('Coverage', c.get('coverage') or 'Not stated')]
    facts = [(k, v) for k, v in facts if not (k == 'Contract' and v == 'Not stated')]
    if facts[0][1] == 'Quote': facts = facts[1:] + [('Price', 'By quote')]
    facts_html = ''.join(f'<div{" class=\"big\"" if k == "Price" and v != "By quote" else ""}><dt>{k}</dt><dd>{esc(v)}</dd></div>' for k, v in facts)
    hi = c.get('highlights') or []
    asks = [c['watchOut']] if c.get('watchOut') else []
    claims = ''.join(f'<p class="pt-claim"><b>They say:</b> {esc(x)}</p>' for x in (c.get('claims') or [])[:2])
    return f'''<article class="ag2" id="p-{esc(c["slug"])}">
  <div class="p-top" style="grid-template-columns:auto minmax(0,1fr)">{logo(cfg, c)}
    <div><div class="p-name"><b>{esc(c["name"])}</b></div><p class="p-sub">{esc(c.get("bestFor") or "")}</p></div></div>
  <div style="margin-top:16px">
    <p class="pt-model"><b>How it works:</b> {esc(c.get("model") or "")}</p>
    <dl class="pt-facts">{facts_html}</dl>
    <div class="pc2"><div class="pros"><h4>What stands out</h4><ul>{"".join(f"<li>{CK}{esc(x)}</li>" for x in hi)}</ul></div>
    <div class="cons"><h4>Ask about</h4><ul>{"".join(f"<li>{XX}{esc(x)}</li>" for x in asks)}</ul></div></div>
    {claims}
  </div>
  <div class="p-act"><a class="btn" href="index.html#match" data-need="{NEED.get(cfg["file"], cfg["noun"][:1].upper() + cfg["noun"][1:])}" data-vendor="{esc(c["name"])}">Request an intro</a>{f'<a class="btn-o" href="{c["slug"]}-review.html">Read our review</a>' if os.path.exists(f'{c["slug"]}-review.html') else ''}<a class="btn-o" href="{esc(c["url"])}" target="_blank" rel="nofollow noopener">Visit website ↗</a></div>
</article>'''


def build(cat, cfg, d):
    cos = d['companies']
    # nationwide before regional; within each, published price first (cheapest first), then quote-only in research order
    regional = lambda c: 'regional' in (c.get('coverage') or '').lower() or 'regional' in (c.get('bestFor') or '').lower()
    cos = sorted(cos, key=lambda c: (regional(c), c.get('priceNum') is None, c.get('priceNum') or 0))
    if cfg.get('sort') == 'baa':
        cos = sorted(cos, key=lambda c: bool(c.get('noBaa')))   # stable: keeps the price order inside each group
    if cfg.get('sort') == 'units':
        cos = sorted(d['companies'], key=lambda c: -((c.get('fdd') or {}).get('unitsOpen') or 0))
    n = len(cos)
    rows = ''
    for i, c in enumerate(cos, 1):
        rows += card(cfg, c)
        if i == 4:
            rows += f'''<div class="mid-cta"><div><b>Not sure which one fits?</b><p>Tell us your state and what you need, and we'll introduce 3 {esc(cfg["plural"])} that fit, free.</p></div><a class="btn btn-pink" href="index.html#match" data-need="{NEED.get(cfg["file"], cfg["noun"][:1].upper() + cfg["noun"][1:])}">Get matched free</a></div>'''
    priced = [c for c in cos if c.get('price')]
    price_rows = ''.join(f'<tr><th>{esc(c["name"])}</th><td>{esc(c["price"])}</td><td>{esc(c.get("contract") or "Not stated")}</td></tr>' for c in priced)
    cost = ''
    if priced:
        cost = f'''<section class="sec" id="cost" style="padding-top:90px">
  <div class="wrap">
    <div class="sec-h"><h2>What {esc(cfg["plural"])} cost</h2><p>{esc(d.get("costIntro") or "")}</p></div>
    <div class="tbl-wrap"><table class="ptbl"><thead><tr><th>Company</th><th>{'Initial investment' if cfg.get('sort') == 'units' else 'Published price'}</th><th>{'Fees and term' if cfg.get('sort') == 'units' else 'Contract'}</th></tr></thead><tbody>{price_rows}</tbody></table></div>
    <p class="sec-note">Only companies that publish a price are in the table. {n - len(priced)} of {n} quote after a call.</p>
  </div>
</section>'''
    tips = lambda xs: '<ol class="tips">' + ''.join(f'<li>{esc(x)}</li>' for x in xs) + '</ol>'
    flags = ''.join(f'<li>{XX}<span>{esc(x)}</span></li>' for x in d.get('redFlags', []))
    faq = ''.join(f'<details><summary>{esc(f["q"])}</summary><p>{esc(f["a"])}</p></details>' for f in d.get('faq', []))
    ld = json.dumps([{"@context": "https://schema.org", "@type": "ItemList", "name": cfg['title'], "itemListElement": [
        {"@type": "ListItem", "position": i, "name": c['name'], "url": c['url']} for i, c in enumerate(cos, 1)]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": f['q'], "acceptedAnswer": {"@type": "Answer", "text": f['a']}} for f in d.get('faq', [])]}])
    others = ''.join(f'<a href="{PAGES[k]["file"]}">{PAGES[k]["nav"]}</a>' for k in PAGES if k != cat and k in DATA and PAGES[k].get('hub', True) == cfg.get('hub', True))
    par = cfg.get('parent', ('partners.html', 'Partners'))
    page = head(cfg['title'], cfg['meta'].replace('{n}', str(n)), ld)
    if cfg.get('parent'):
        top = {'agencies.html': 'Agencies', 'software.html': 'Software'}[cfg['parent'][0]]
        page = page.replace('href="partners.html" style="color:var(--accent)"', 'href="partners.html"').replace(f'<a href="{cfg["parent"][0]}">{top}</a>', f'<a href="{cfg["parent"][0]}" style="color:var(--accent)">{top}</a>', 1)
    page += f'''
<div class="wrap crumbs"><a href="index.html">Home</a><span>›</span><a href="{par[0]}">{par[1]}</a><span>›</span>{esc(cfg["nav"])}</div>

<section class="ph desk">
  <div class="wrap">
    <div class="ph-box">
      <div class="ph-in">
        <div>
          <h1>{cfg["h1"]}</h1>
          <p class="ph-sub">{esc(cfg["sub"].replace("{n}", str(n)))}</p>
          <div class="by"><img src="gabe.webp" alt="Gabe Meierotto" width="44" height="44"><span>Reviewed by <b>Gabe Meierotto</b>, former Director of CRO at LaserAway</span></div>
        </div>
        <div class="ph-side">
          <b>On this page</b>
          <ol>
            <li><a href="#list">All {esc(cfg["plural"])}</a></li>
            {'<li><a href="#cost">What they cost</a></li>' if priced else ''}
            <li><a href="#choose">How to choose</a></li>
            <li><a href="#questions">Questions to ask</a></li>
            <li><a href="#flags">Red flags</a></li>
          </ol>
        </div>
      </div>
      <div class="subcats"><a href="{par[0]}">All {par[1].lower()}</a>{others}</div>
    </div>
  </div>
</section>

<section class="sec" id="list" style="padding-top:64px">
  <div class="wrap">
    <div class="sec-h"><h2>All {esc(cfg["plural"])}</h2><p>{esc(cfg.get('sortNote', 'Nationwide companies first. Within each group, the ones that publish a price come first, cheapest first.'))}</p></div>
    <p class="sec-note">{esc(cfg.get('note') or f"Prices, terms and coverage come from each company's own website, checked December 2026. These {cfg['short']} are listed, not ranked.")}</p>
    <div class="prods">{rows}</div>
  </div>
</section>

{cost}

<section class="sec" id="choose" style="padding-top:90px">
  <div class="wrap guide">
    <h2>How to choose a {esc(cfg["noun"])}</h2>
    {tips(d.get("howToChoose", []))}
  </div>
</section>

<section class="sec" id="questions" style="padding-top:90px">
  <div class="wrap guide">
    <h2>Questions to ask before you sign</h2>
    {tips(d.get("questions", []))}
  </div>
</section>

<section class="sec" id="flags" style="padding-top:90px">
  <div class="wrap guide">
    <h2>Red flags</h2>
    <ul class="flags">{flags}</ul>
  </div>
</section>

<section class="sec" id="method" style="padding-top:90px">
  <div class="wrap guide">
    <h2>How we pick</h2>
    <p style="color:var(--soft);font-size:16.5px;margin-top:14px">We list companies that sell this service to med spas or aesthetic practices in the US.</p>
    <p style="color:var(--soft);font-size:16.5px;margin-top:12px">Every fact comes from the company's own website, and we say so when something isn't published.</p>
    <p style="color:var(--soft);font-size:16.5px;margin-top:12px">Companies can pay to be introduced to owners who ask, but paying never changes where they appear. <a href="about.html#how-we-review" style="color:var(--accent);font-weight:600">How we review</a></p>
  </div>
</section>

<section class="sec" style="padding-top:90px">
  <div class="wrap">
    <div class="sec-h"><h2>Questions owners ask</h2></div>
    <div class="faq">{faq}</div>
  </div>
</section>

{F}
</body>
</html>
'''
    open(cfg['file'], 'w').write(page)
    print('built', cfg['file'], n, 'companies')


for cat, d in DATA.items():
    build(cat, PAGES[cat], d)

# partners hub
BLURB = {
    'medical-directors': 'Companies that find or supply a supervising physician for your spa, and what they cost.',
    'good-faith-exams': 'Telehealth exams that clear new clients before treatment, priced per exam.',
    'consultants': 'Business help with opening a med spa, or fixing operations and growth.',
    'insurance': 'Malpractice, liability and business coverage for owners and providers.',
    'supplies': 'Injectable accounts, medical distributors and backbar skincare.',
    'franchises': 'Startup cost, fees and royalties for med spa franchise brands.',
    'website-design': 'Website builders for med spas, compared on price, platform and ownership.',
}
cards = ''.join(f'<a href="{PAGES[k]["file"]}"><h2>{PAGES[k]["nav"]}</h2><p>{BLURB[k]}</p><span>Compare {len(DATA[k]["companies"])} options →</span></a>' for k in PAGES if k in DATA and PAGES[k].get('hub', True))
hub = head('Med Spa Partners: Medical Directors, Good Faith Exams, Consultants and Insurance',
           'Compare the partners med spa owners hire to run the practice: medical director services, good faith exam services, consultants and insurance.') + f'''
<div class="wrap crumbs"><a href="index.html">Home</a><span>›</span>Partners</div>
<section class="ph desk">
  <div class="wrap">
    <div class="ph-box">
      <div class="ph-in" style="grid-template-columns:1fr">
        <div>
          <h1>Partners for running <span>your med spa</span></h1>
          <p class="ph-sub">The services most spas need besides software and marketing, compared on price, coverage and terms.</p>
        </div>
      </div>
    </div>
  </div>
</section>
<section class="sec" style="padding-top:40px">
  <div class="wrap">
    <div class="hub">{cards}</div>
    <div class="mid-cta" style="margin-top:72px"><div><b>Not sure where to start?</b><p>Tell us your state and what you need, and we'll introduce 3 options that fit, free.</p></div><a class="btn btn-pink" href="index.html#match">Get matched free</a></div>
  </div>
</section>
{F}
</body>
</html>
'''
if DATA:
    open('partners.html', 'w').write(hub)
    print('built partners.html')
