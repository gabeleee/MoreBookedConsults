#!/usr/bin/env python3
"""Build product review pages from data/<slug>.json using the Boulevard layout.
Usage: python3 build_reviews.py [slug ...]   (no args = every data/*.json that isn't *.research.json)
"""
import json, sys, glob, os, html
os.chdir(os.path.dirname(os.path.abspath(__file__)))

src = open('boulevard.html').read() if os.path.exists('_header.html') is False else ''
if not os.path.exists('_header.html'):
    lines = src.split('\n')
    b = next(i for i, l in enumerate(lines) if l.strip() == '<body>')
    c = next(i for i, l in enumerate(lines) if 'class="wrap crumbs"' in l)
    f1 = next(i for i, l in enumerate(lines) if l.startswith('<footer'))
    f2 = next(i for i, l in enumerate(lines) if l.startswith('</footer>'))
    open('_header.html', 'w').write('\n'.join(lines[b + 1:c]).strip() + '\n')
    open('_footer.html', 'w').write('\n'.join(lines[f1:f2 + 1]) + '\n')
HEADER = open('_header.html').read()
FOOTER = open('_footer.html').read()

L = {
    'boulevard': ("Boulevard", "boulevard.png", 1), 'mangomint': ("Mangomint", "mangomint.png", 0),
    'zenoti': ("Zenoti", "zenoti.png", 0), 'vagaro': ("Vagaro", "vagaro.png", 0),
    'glossgenius': ("GlossGenius", "glossgenius.jpg", 1), 'moxie': ("Moxie", "moxie.png", 0),
    'aesthetic-record': ("Aesthetic Record", "aestheticrecord.png", 1), 'patientnow': ("PatientNow", "patientnow.png", 1),
    'nextech': ("Nextech", "nextech.png", 0), 'symplast': ("Symplast", "symplast.png", 0),
    'cherry': ("Cherry", "cherry.png", 1), 'carecredit': ("CareCredit", "carecredit.svg", 0),
    'patientfi': ("PatientFi", "patientfi.png", 1),
    'aestheticspro': ("AestheticsPro", "aestheticspro.png", 1), 'optimantra': ("OptiMantra", "optimantra.png", 1),
    'pabau': ("Pabau", "pabau.png", 1),
    'jane': ("Jane", "jane.jpg", 1), 'square-appointments': ("Square Appointments", "square-appointments.jpg", 1),
    'acuity': ("Acuity", "acuity.jpg", 1), 'mindbody': ("Mindbody", "mindbody.jpg", 1),
    'sunbit': ("Sunbit", "sunbit.png", 0), 'alphaeon': ("Alphaeon Credit", "alphaeon.png", 0),
    'united-credit': ("United Credit", "united-credit.png", 1), 'prosper-healthcare': ("Prosper Healthcare Lending", "prosper-healthcare.svg", 0),
}
CK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>'
XX = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round"><path d="M18 6 6 18M6 6l12 12"/></svg>'
SAMPLE = '<span class="sample">Sample</span>'


def lg(k, cls=''):
    n, f, full = L[k]
    return f'<span class="lg{" full" if full else ""}{cls}"><img src="logos/{f}" alt="{n} logo"></span>'


def vs_href(a, b):
    try:
        for p in json.load(open('data/compare.json'))['pairs']:
            if {p['a'], p['b']} == {a, b}:
                return f"{p['a']}-vs-{p['b']}.html"
    except FileNotFoundError:
        pass
    return None


def esc(s):
    return html.escape(s, quote=True)


def page(d):
    k, n = d['slug'], d['name']
    url = d.get('url', '#')
    ul = lambda items, icon=CK: ''.join(f'<li>{icon}{x}</li>' for x in items)

    facts = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in d['facts'])
    tags = f'<span class="badge">{d["badge"]}</span>' if d.get('badge') else ''
    tags += ''.join(f'<span class="chip2">{t}</span>' for t in d['tags'])

    # screenshots
    shots = d.get('shots', [])
    if shots:
        first = shots[0]
        thumbs = ''.join(
            f'<button class="{"on" if i == 0 else ""}" data-src="{s["src"]}" data-cap="{esc(s["cap"])}"><img src="{s["src"]}" alt="" loading="lazy"></button>'
            for i, s in enumerate(shots))
        gallery = f'''<div class="shots">
        <div class="shot-main"><img id="shotImg" src="{first["src"]}" alt="{esc(n + ": " + first["cap"])}"></div>
        <div class="shot-thumbs" id="shotThumbs">{thumbs if len(shots) > 1 else ""}</div>
      </div>
      <p class="cap" id="shotCap">{esc(first["cap"])} · Image: {esc(d.get("shotCredit", n))}</p>'''
    else:
        gallery = ''

    ov = ''.join(f'<p class="body">{p}</p>' for p in d['overview'])
    who = ''.join(f'<p class="body">{p}</p>' for p in d['whoFor'])
    bars = ''.join(
        f'<div class="met{" top" if v >= 4.6 else ""}"><span>{a}</span><b>{v:.1f}</b><span class="t"><i style="width:{v / 5 * 100:.0f}%"></i></span></div>'
        for a, v in d['ratings'].items())
    rank = f'<br><span class="badge">{d["rank"]}</span>' if d.get('rank') else ''

    # pricing
    pr = d['pricing']
    toggle = ''
    if pr.get('annual'):
        tl = pr.get('toggle', ['Monthly', pr.get('annualLabel', 'Annually')])
        toggle = f'<div class="bill" id="bill"><button class="on" data-b="m">{tl[0]}</button><button data-b="a">{tl[1]}</button></div>'
    plans_json = json.dumps(pr.get('plans', []))
    cols = min(max(len(pr.get('plans', [])), 1), 4)
    nopub = f'<div class="nopub">{pr["nopub"]}</div>' if pr.get('nopub') else ''

    fg = ''.join(f'<div class="fg"><h3>{g}</h3><ul>{ul(items)}</ul></div>' for g, items in d['features'].items())
    fit = ''.join(f'<tr><td>{a}</td><td class="{c}">{t}</td></tr>' for a, c, t in d['fit'])

    def review_link(ak):
        return f'{ak}.html'
    def vsbtn(ak):
        h = vs_href(k, ak)
        return f'<a class="btn-o" href="{h}">{n} vs {L[ak][0]}</a>' if h else ''
    alts = ''.join(f'''<div class="alt"><div class="alt-top">{lg(ak)}<div><b>{L[ak][0]}</b><span class="score"><i>{s:.1f}</i>from {p}</span></div></div><p>{desc}</p><div class="row2"><a class="btn-o" href="{review_link(ak)}">Read review</a>{vsbtn(ak)}</div></div>'''
                   for ak, s, p, desc in d['alts'])
    svs = ''.join(f'<a href="{vs_href(k, ak)}">{lg(ak)}{n} vs {L[ak][0]}</a>' for ak, *_ in d['alts'] if vs_href(k, ak))
    svs += '<a href="compare.html" style="color:var(--accent)">See all comparisons →</a>'
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in d['faq'])

    crumb_cat = f'<a href="{d["catHref"]}">{d["cat"]}</a>'
    visit = f'<a class="btn" href="{url}" rel="nofollow sponsored noopener" target="_blank">Visit website ↗</a>'
    ptitle = pr.get('title', f'{n} pricing')

    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{n} Review</title>
<meta name="description" content="{esc(d['metaDesc'])}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Young+Serif&family=DM+Serif+Display&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
<link rel="stylesheet" href="review.css">
<style>.plans{{grid-template-columns:repeat({cols},minmax(0,1fr))}}@media (max-width:1050px){{.plans{{grid-template-columns:repeat({min(cols, 2)},minmax(0,1fr))}}}}@media (max-width:640px){{.plans{{grid-template-columns:minmax(0,1fr)}}}}</style>
</head>
<body>
{HEADER}
<div class="wrap crumbs"><a href="index.html">Home</a><span>›</span>{crumb_cat}<span>›</span>{n}</div>

<section class="pp">
  <div class="wrap">
    <div class="pp-box">
      <div>
        <div class="pp-id">
          {lg(k)}
          <div>
            <h1>{n} review</h1>
            <p class="pp-by">{d['by']} <a href="{url}" rel="nofollow noopener" target="_blank">{n}</a></p>
            <div class="pp-tags">{tags}</div>
          </div>
        </div>
        <div class="pp-score">
          <div class="big"><b>{d['score']:.1f}</b><span>Editor score</span></div>
          <p><b>{d['take']}</b> {d['takeRest']} {SAMPLE}</p>
        </div>
        <div class="pp-btns">
          {visit}
          <a class="btn-o" href="#pricing">See pricing</a>
          <a class="btn-o" href="{d.get('compareHref', 'software.html#table')}">Compare</a>
        </div>
      </div>
      <aside class="facts">
        <h3>{n} at a glance</h3>
        <dl>{facts}</dl>
        <p class="note2">{d['factsNote']}</p>
      </aside>
    </div>
  </div>
</section>

<nav class="ptabs" id="ptabs">
  <div class="wrap">
    <a href="#overview" class="on">Overview</a><a href="#ratings">Ratings</a><a href="#pros">Pros and cons</a><a href="#pricing">Pricing</a><a href="#features">Features</a><a href="#alternatives">Alternatives</a><a href="#reviews">Reviews</a><a href="#faq">FAQ</a>
  </div>
</nav>

<div class="wrap pl">
  <main>
    <section class="blk" id="overview">
      <h2>What is {n}?</h2>
      {ov}
      {gallery}
      <h3>Who is {n} for?</h3>
      {who}
      <div class="verdict-box">
        <img src="gabe.webp" alt="Gabe Meierotto">
        <div>
          <b>Our verdict</b>
          <p>{d['verdict']}</p>
          <small>Gabe Meierotto, former Director of CRO at LaserAway · {SAMPLE}</small>
        </div>
      </div>
    </section>

    <section class="blk" id="ratings">
      <h2>Ratings breakdown</h2>
      <p class="lead">How {n} scored on our med spa checklist. <span class="sample">Sample scores</span></p>
      <div class="ratings">
        <div class="r-big"><b>{d['score']:.1f}</b><span>out of 5 · Editor score</span>{rank}</div>
        <div class="r-bars">{bars}</div>
      </div>
    </section>

    <section class="blk" id="pros">
      <h2>Pros and cons</h2>
      <p class="lead">What stood out, good and bad. {SAMPLE}</p>
      <div class="pcx">
        <div class="pros"><h3>What we like</h3><ul>{ul(d['pros'])}</ul></div>
        <div class="cons"><h3>Watch out for</h3><ul>{ul(d['cons'], XX)}</ul></div>
      </div>
    </section>

    <section class="blk" id="pricing">
      <h2>{ptitle}</h2>
      <p class="lead">{pr['lead']}</p>
      {toggle}
      {nopub}
      <div class="plans" id="plans"></div>
      <p class="src">{pr['src']}</p>
    </section>

    <section class="blk" id="features">
      <h2>{n} features</h2>
      <p class="lead">{d.get('featuresLead', f'Features {n} lists on its website, grouped by what they help you do.')}</p>
      <div class="fgroups">{fg}</div>
      <h3>{d.get('fitTitle', 'How it handles med spa work')}</h3>
      <table class="fit">{fit}</table>
    </section>

    <section class="blk" id="alternatives">
      <h2>{n} alternatives</h2>
      <p class="lead">Other options worth a look, depending on your size and budget. <span class="sample">Sample scores</span></p>
      <div class="alts">{alts}</div>
    </section>

    <section class="blk" id="reviews">
      <h2>Owner reviews</h2>
      <p class="lead">Reviews from med spa owners who use {n}.</p>
      <div class="rev-empty">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 9h8M8 13h5"/></svg>
        <div><b>No owner reviews yet</b><p>We only publish reviews from verified med spa owners and managers. Using {n} at your spa? Tell other owners what it's really like.</p></div>
        <a class="btn" href="mailto:hello@morebookedconsults.com?subject={__import__('urllib.parse').parse.quote('Owner review: '+n)}">Write a review</a>
      </div>
    </section>

    <section class="blk faq2" id="faq">
      <h2>{n} FAQ</h2>
      {faq}
    </section>
  </main>

  <aside class="side">
    <div class="s-card">
      <div class="row">{lg(k)}<div><b>{n}</b><span class="score"><i>{d['score']:.1f}</i>Editor score</span></div></div>
      {visit}
      <a class="btn-o" href="#pricing">See pricing</a>
    </div>
    <div class="s-match">
      <b>Not sure {n} is right for you?</b>
      <p>Answer 5 quick questions and we'll introduce 3 options that fit your spa, free.</p>
      <a class="btn btn-pink" href="index.html#match">Get matched free</a>
    </div>
    <div class="s-vs"><b>Popular comparisons</b>{svs}</div>
  </aside>
</div>

{FOOTER}
<script>
const ck='{CK}';
const PLANS={plans_json}, ANNUAL={json.dumps(pr.get('annual'))}, NAME={json.dumps(n)}, URL={json.dumps(url)};
let bill='m';
function renderPlans(){{
  document.querySelectorAll('#bill button').forEach(b=>b.classList.toggle('on',b.dataset.b===bill));
  document.getElementById('plans').innerHTML = PLANS.map(p=>{{
    let price = p.priceTxt || (p.m==null ? 'Custom' : '$'+(bill==='a'&&p.alt!=null ? p.alt : bill==='a'&&ANNUAL ? Math.round(p.m*ANNUAL) : p.m));
    const unit = p.m!=null ? `<small>/mo ${{bill==='a'&&p.unitAlt?p.unitAlt:(p.unit||'')}}</small>` : (p.unitTxt?`<small>${{p.unitTxt}}</small>`:'');
    return `<div class="plan${{p.pop?' pop':''}}">${{p.pop?'<span class="pop-tag">'+(p.popTxt||'Most popular')+'</span>':''}}
      <b class="pn">${{p.n}}</b><p class="pd">${{p.d||''}}</p>
      <div class="pp2"${{String(price).length>8?' style="font-size:24px"':''}}>${{price}}${{unit}}</div>
      <s>${{p.was?'Normally $'+p.was+'/mo':''}}</s>
      <ul>${{(p.inc||[]).map(x=>`<li>${{ck}}${{x}}</li>`).join('')}}</ul>
      <a class="${{p.pop?'btn':'btn-o'}}" href="${{URL}}" rel="nofollow sponsored noopener" target="_blank">${{p.cta||(p.m==null?'Contact '+NAME:'Get this plan ↗')}}</a>
    </div>`;}}).join('');
}}
document.querySelectorAll('#bill button').forEach(b=>b.onclick=()=>{{bill=b.dataset.b;renderPlans();}});
renderPlans();
const th=document.getElementById('shotThumbs');
if(th) th.addEventListener('click',e=>{{const b=e.target.closest('button');if(!b)return;th.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));document.getElementById('shotImg').src=b.dataset.src;document.getElementById('shotCap').textContent=b.dataset.cap+' · Image: {esc(d.get("shotCredit", n))}';}});
const secs=[...document.querySelectorAll('main section[id]')], tabs=[...document.querySelectorAll('#ptabs a')];
addEventListener('scroll',()=>{{let cur=secs[0].id;for(const s of secs){{if(s.getBoundingClientRect().top<180)cur=s.id;}}tabs.forEach(t=>t.classList.toggle('on',t.getAttribute('href')==='#'+cur));}},{{passive:true}});
</script>
</body>
</html>
'''


if __name__ == '__main__':
    slugs = sys.argv[1:] or [os.path.basename(p)[:-5] for p in glob.glob('data/*.json') if not p.endswith('.research.json') and '"pricing"' in open(p).read() and '"verdict"' in open(p).read()]
    for s in slugs:
        d = json.load(open(f'data/{s}.json'))
        d['slug'] = s
        open(f'{s}.html', 'w').write(page(d))
        print('built', s)
