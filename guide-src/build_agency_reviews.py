#!/usr/bin/env python3
"""Build one review page per agency: <slug>-review.html
Reads data/agencies.json (curated list: score, pros, cons, bestFor, verdict, take) + data/agency-<slug>.research.json (deep research).
Screenshots: img/agencies/<slug>/home-d.webp / home-m.webp (their homepage, Dec 2026).
Usage: python3 build_agency_reviews.py [slug ...]
"""
import json, os, sys, html
os.chdir(os.path.dirname(os.path.abspath(__file__)))

HEADER = open('_header.html').read().replace('style="color:var(--accent)"', '')
HEADER = HEADER.replace('href="agencies.html"', 'href="agencies.html" style="color:var(--accent)"', 1)
FOOTER = open('_footer.html').read()
D = json.load(open('data/agencies.json'))
A = D['agencies']
BY = {a['slug']: a for a in A}
SERV = D['services']
esc = lambda s: html.escape(str(s), quote=True)
CK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>'
XX = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round"><path d="M18 6 6 18M6 6l12 12"/></svg>'
QQ = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3M12 17h.01"/></svg>'
SAMPLE = '<span class="sample">Sample</span>'
# map research service names onto the canonical list
SMAP = {'Email/SMS': 'Email and text', 'Email and SMS': 'Email and text', 'Lead follow-up/CRM': 'Lead follow-up', 'Reputation': 'Reviews',
        'Reputation management': 'Reviews', 'Paid social': 'Meta ads', 'Facebook ads': 'Meta ads', 'PPC': 'Google Ads', 'Web design': 'Websites'}


def lg(a, cls=''):
    return f'<span class="lg{" full" if a.get("full") else ""}{cls}"><img src="logos/{a["logo"]}" alt="{esc(a["name"])} logo"></span>'


def clip(v):
    if not v:
        return None
    for cut in ('. ', ' (', ', per', ' named', ' listed', ';'):
        v = v.split(cut)[0]
    return v.strip().rstrip('.')


def year(v):
    import re
    m = re.search(r'(19|20)\d\d', v or '')
    return m.group(0) if m else 'Not stated'


def team(v):
    import re
    if not v:
        return 'Not stated'
    m = re.search(r"(about |)\d[\d,+\-]*\+?( to \d+)?\s*(people|employees|specialists|experts|staff)?", v, re.I)
    if not m:
        return 'Not stated'
    t = m.group(0).strip()
    return t.lower() if any(w in t.lower() for w in ('people', 'employees', 'specialists', 'experts', 'staff')) else t + ' people'


def rpath(slug):
    return f'{slug}-review.html'


def nz(v):
    return v not in (None, '', [], 'null')


def page(a, r):
    n, k = a['name'], a['slug']
    rs = r.get('services') or []
    have = {SMAP.get(s['name'], s['name']) for s in rs} | set(a['services'])
    svc_cards = ''.join(f'<div class="sv"><b>{CK}{esc(SMAP.get(s["name"], s["name"]))}</b><p>{s.get("detail") or ""}</p></div>' for s in rs) or \
        ''.join(f'<div class="sv"><b>{CK}{s}</b></div>' for s in a['services'])
    missing = [s for s in SERV if s not in have]
    miss = f'<p class="miss"><b>Not listed on their site:</b> {", ".join(missing)}.</p>' if missing else ''

    short = lambda v, m=60: (v.split(' (')[0] if v and len(v) > m else v)
    ctr = a.get('contractShort') or (a['contract'] if a['contract'] != 'Not stated' or not r.get('contract') else 'See terms below')
    facts = [('Starting price', a['price']), ('Contract', ctr), ('Focus', a['focus']),
             ('Based in', a.get('hq') if a.get('hq') and a['hq'] != 'Not stated' else (clip(r.get('hq')) or 'Not stated')),
             ('Founded', a.get('foundedShort') or year(r.get('founded'))), ('Team size', team(r.get('teamSize'))), ('Services', f'{len(have & set(SERV))} of {len(SERV)} we track')]
    facts_html = ''.join(f'<div><dt>{x}</dt><dd>{esc(y)}</dd></div>' for x, y in facts)

    shots = [(f'img/agencies/{k}/home-{v}.webp', c) for v, c in (('d', 'Homepage on a computer'), ('m', 'Homepage on a phone')) if os.path.exists(f'img/agencies/{k}/home-{v}.webp')]
    gallery = ''
    if shots:
        thumbs = ''.join(f'<button class="{"on" if i == 0 else ""}" data-src="{s}" data-cap="{c}"><img src="{s}" alt="" loading="lazy"></button>' for i, (s, c) in enumerate(shots))
        gallery = f'''<div class="shots"><div class="shot-main"><img id="shotImg" src="{shots[0][0]}" alt="{esc(n)} website: {shots[0][1]}"></div>
        <div class="shot-thumbs" id="shotThumbs">{thumbs if len(shots) > 1 else ''}</div></div>
        <p class="cap" id="shotCap">{shots[0][1]} · Screenshot of {esc(n)}'s website, December 2026</p>'''

    ov = r.get('overview') or [a['oneLiner']]
    overview = ''.join(f'<p class="body">{p}</p>' for p in ov)

    # pricing
    pr = r.get('pricing') or {}
    plans = [p for p in pr.get('plans') or [] if p.get('price')]
    if plans:
        cols = min(len(plans), 3)
        pcards = ''.join(f'''<div class="plan"><b class="pn">{esc(p.get("name") or "Plan")}</b>
          <div class="pp2" style="margin-top:10px{";font-size:24px" if len(str(p["price"])) > 10 else ""}">{esc(p["price"])}</div>
          <s style="text-decoration:none">{("Setup: " + esc(p["setup"])) if nz(p.get("setup")) else ""}</s>
          <ul>{"".join(f"<li>{CK}{esc(x)}</li>" for x in (p.get("includes") or [])[:6])}</ul>
          {f'<p class="adsp">Ad spend: {esc(p["adSpend"])}</p>' if nz(p.get("adSpend")) else ""}</div>''' for p in plans)
        pricing = f'<p class="lead">{esc(n)} publishes its prices. Here is what it lists.</p><div class="plans" style="grid-template-columns:repeat({cols},minmax(0,1fr))">{pcards}</div>'
    else:
        pricing = f'''<div class="nopub"><b>{esc(n)} doesn't publish prices.</b> You'll get a quote after a call. Ask for the monthly fee, any setup fee, how ad spend is billed and the minimum term in writing.</div>'''
    if nz(pr.get('notes')):
        pricing += f'<p class="src">{esc(pr["notes"])}</p>'
    if nz(pr.get('source')):
        pricing += f'<p class="src">Source: {esc(n)}\'s website, checked {esc(r.get("checked", "December 2026"))}. Confirm before you sign.</p>'

    # claims
    claims = ''
    items = []
    if nz(r.get('clientsClaimed')):
        items.append(esc(r['clientsClaimed']))
    items += [esc(c['claim']) for c in (r.get('resultsClaims') or []) if c.get('claim')]
    items += [f'<b>{esc(c["client"])}:</b> {esc(c["result"])}' for c in (r.get('caseStudies') or []) if c.get('result')]
    if not items and a.get('claim'):
        items = [a['claim']]
    if items:
        claims = f'''<section class="blk" id="claims">
      <h2>What {esc(n)} says about its results</h2>
      <p class="lead">These come from {esc(n)}'s own website. We haven't verified them, so ask for proof from spas like yours.</p>
      <ul class="clist">{"".join(f"<li>{x}</li>" for x in items[:8])}</ul>
      {f'<p class="tools"><b>Tools and partners:</b> {esc(r["tools"])}</p>' if nz(r.get("tools")) else ""}
    </section>'''

    # working with them
    work_rows = [('Contract', r.get('contract')), ('Who owns your site and ad accounts', r.get('ownership')),
                 ('Reporting', r.get('reporting')), ('Guarantees', r.get('guarantees'))]
    work = ''.join(f'<tr><td>{x}</td><td class="{"" if nz(y) else "ask"}">{esc(y) if nz(y) else "Not stated, ask"}</td></tr>' for x, y in work_rows)
    steps = r.get('process') or []
    steps_html = f'<h3>How onboarding works</h3><ol class="steps">{"".join(f"<li>{esc(s)}</li>" for s in steps[:6])}</ol>' if steps else ''

    # questions to ask
    qs = (r.get('caveats') or [])[:6]
    qs_html = ''.join(f'<li>{QQ}<span>{esc(q)}</span></li>' for q in qs)

    # alternatives: closest by service overlap, then score
    others = sorted([x for x in A if x['slug'] != k], key=lambda x: (-len(set(x['services']) & set(a['services'])), -x['score']))[:4]
    alts = ''.join(f'''<div class="alt"><div class="alt-top">{lg(x)}<div><b>{esc(x["name"])}</b><span class="score"><i>{x["score"]:.1f}</i>from {esc(x["price"])}</span></div></div>
      <p>{esc(x["bestFor"])}</p><div class="row2"><a class="btn-o" href="{rpath(x["slug"])}">Read review</a></div></div>''' for x in others)
    side_others = ''.join(f'<a href="{rpath(x["slug"])}">{lg(x)}{esc(x["name"])}</a>' for x in others)

    faq_items = [(q, x) for q, x in (r.get('faq') or [])][:6]
    if not any('cost' in q.lower() for q, _ in faq_items):
        faq_items.insert(0, (f'How much does {n} cost?', f'{n} starts at {a["price"]}.' if a.get('priceNum') else f"{n} doesn't publish prices, so you'll need a quote. Ask what's included and how ad spend is billed."))
    faq = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(x)}</p></details>' for q, x in faq_items)
    ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in faq_items]})

    verdict = a.get('verdict') or f"{a['bestFor']}"
    take = a.get('take') or a['oneLiner']
    visit = f'<a class="btn-o" href="{esc(a["url"])}" rel="nofollow noopener" target="_blank">Visit website ↗</a>'
    intro = '<a class="btn" href="index.html#match">Request an intro</a>'
    tabs = [('overview', 'Overview'), ('services', 'Services'), ('pricing', 'Pricing')] + ([('claims', 'Results')] if claims else []) + \
           [('working', 'Working with them'), ('pros', 'Pros and cons'), ('ask', 'Questions to ask'), ('alternatives', 'Alternatives'), ('faq', 'FAQ')]

    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(n)} Review</title>
<meta name="description" content="{esc(n)} review for med spa owners: services, pricing, contract terms, pros and cons, and the best alternatives.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Young+Serif&family=DM+Serif+Display&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
<link rel="stylesheet" href="review.css">
<link rel="stylesheet" href="agency-review.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
{HEADER}
<div class="wrap crumbs"><a href="index.html">Home</a><span>›</span><a href="agencies.html">Marketing agencies</a><span>›</span>{esc(n)}</div>

<section class="pp">
  <div class="wrap">
    <div class="pp-box">
      <div>
        <div class="pp-id">
          {lg(a)}
          <div>
            <h1>{esc(n)} review</h1>
            <p class="pp-by">Marketing agency · <a href="{esc(a["url"])}" rel="nofollow noopener" target="_blank">{esc(a["url"].split("//")[1].strip("/").replace("www.", ""))}</a></p>
            <div class="pp-tags">{f'<span class="badge">{a["badge"]}</span>' if a.get("badge") else ""}{"".join(f'<span class="chip2">{s}</span>' for s in a["services"][:4])}</div>
          </div>
        </div>
        <div class="pp-score">
          <div class="big"><b>{a['score']:.1f}</b><span>Editor score</span></div>
          <p><b>{esc(take)}</b> {SAMPLE}</p>
        </div>
        <div class="pp-btns">{intro}{visit}<a class="btn-o" href="#pricing">See pricing</a></div>
      </div>
      <aside class="facts">
        <h3>{esc(n)} at a glance</h3>
        <dl>{facts_html}</dl>
        <p class="note2">From {esc(n)}'s website, checked {esc(r.get("checked", "December 2026"))}.</p>
      </aside>
    </div>
  </div>
</section>

<nav class="ptabs" id="ptabs"><div class="wrap">{"".join(f'<a href="#{i}"{" class=\"on\"" if j == 0 else ""}>{t}</a>' for j, (i, t) in enumerate(tabs))}</div></nav>

<div class="wrap pl">
  <main>
    <section class="blk" id="overview">
      <h2>What is {esc(n)}?</h2>
      {overview}
      {gallery}
      <h3>Who is {esc(n)} for?</h3>
      <p class="body">{esc(a["bestFor"])}</p>
      <div class="verdict-box">
        <img src="gabe.webp" alt="Gabe Meierotto">
        <div><b>Our verdict</b><p>{verdict}</p><small>Gabe Meierotto, former Director of CRO at LaserAway · {SAMPLE}</small></div>
      </div>
    </section>

    <section class="blk" id="services">
      <h2>{esc(n)} services</h2>
      <p class="lead">What {esc(n)} says it does for med spas.</p>
      <div class="svs">{svc_cards}</div>
      {miss}
    </section>

    <section class="blk" id="pricing">
      <h2>{esc(n)} pricing</h2>
      {pricing}
    </section>

    {claims}

    <section class="blk" id="working">
      <h2>Working with {esc(n)}</h2>
      <p class="lead">The terms that decide how easy it is to leave if it isn't working.</p>
      <table class="fit wk">{work}</table>
      {steps_html}
    </section>

    <section class="blk" id="pros">
      <h2>Pros and cons</h2>
      <p class="lead">What stood out, good and bad. {SAMPLE}</p>
      <div class="pcx">
        <div class="pros"><h3>What we like</h3><ul>{"".join(f"<li>{CK}{x}</li>" for x in a["pros"])}</ul></div>
        <div class="cons"><h3>Ask about</h3><ul>{"".join(f"<li>{XX}{x}</li>" for x in a["cons"])}</ul></div>
      </div>
    </section>

    {f"""<section class="blk" id="ask">
      <h2>Questions to ask {esc(n)} before you sign</h2>
      <p class="lead">Things their website leaves open.</p>
      <ul class="qlist">{qs_html}</ul>
    </section>""" if qs else ""}

    <section class="blk" id="alternatives">
      <h2>{esc(n)} alternatives</h2>
      <p class="lead">Agencies that offer a similar mix of services. <span class="sample">Sample scores</span></p>
      <div class="alts">{alts}</div>
    </section>

    <section class="blk" id="reviews">
      <h2>Owner reviews</h2>
      <p class="lead">Reviews from med spa owners who have worked with {esc(n)}.</p>
      <div class="rev-empty">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 9h8M8 13h5"/></svg>
        <div><b>No owner reviews yet</b><p>We only publish reviews from verified med spa owners and managers. Worked with {esc(n)}? Tell other owners what it was really like.</p></div>
        <a class="btn" href="mailto:hello@morebookedconsults.com?subject={__import__('urllib.parse').parse.quote('Owner review: '+n)}">Write a review</a>
      </div>
    </section>

    <section class="blk faq2" id="faq">
      <h2>{esc(n)} FAQ</h2>
      {faq}
    </section>
  </main>

  <aside class="side">
    <div class="s-card">
      <div class="row">{lg(a)}<div><b>{esc(n)}</b><span class="score"><i>{a['score']:.1f}</i>Editor score</span></div></div>
      {intro}
      {visit}
    </div>
    <div class="s-match">
      <b>Not sure {esc(n)} is right for you?</b>
      <p>Tell us your budget and goals and we'll introduce 3 agencies that work with spas like yours, free.</p>
      <a class="btn btn-pink" href="index.html#match">Get matched free</a>
    </div>
    <div class="s-vs"><b>Similar agencies</b>{side_others}<a href="agencies.html" style="color:var(--accent)">All med spa agencies →</a></div>
  </aside>
</div>

{FOOTER}
<script>
const th=document.getElementById('shotThumbs');
if(th) th.addEventListener('click',e=>{{const b=e.target.closest('button');if(!b)return;th.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));document.getElementById('shotImg').src=b.dataset.src;document.getElementById('shotCap').textContent=b.dataset.cap+" · Screenshot of {esc(n)}'s website, December 2026";}});
const secs=[...document.querySelectorAll('main section[id]')], tabs=[...document.querySelectorAll('#ptabs a')];
addEventListener('scroll',()=>{{let cur=secs[0].id;for(const s of secs){{if(s.getBoundingClientRect().top<180)cur=s.id;}}tabs.forEach(t=>t.classList.toggle('on',t.getAttribute('href')==='#'+cur));}},{{passive:true}});
</script>
</body>
</html>
'''


def research(slug):
    p = f'data/agency-{slug}.research.json'
    if os.path.exists(p):
        return json.load(open(p))
    old = next((x for x in json.load(open('data/agencies-research.json')) if x['slug'] == slug), {})
    return {'founded': old.get('founded'), 'hq': old.get('hq'), 'overview': [old['oneLiner']] if old.get('oneLiner') else None,
            'contract': old.get('contract'), 'tools': old.get('platformsOrPartners'), 'clientsClaimed': old.get('clientsClaimed'),
            'pricing': {'notes': old.get('pricingNotes')}}


if __name__ == '__main__':
    for s in sys.argv[1:] or [a['slug'] for a in A]:
        open(rpath(s), 'w').write(page(BY[s], research(s)))
        print('built', rpath(s))
