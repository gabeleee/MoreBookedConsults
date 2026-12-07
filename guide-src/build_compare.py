#!/usr/bin/env python3
"""Build "X vs Y" pages + the compare hub from data/compare.json and the two products' review JSONs.
Usage: python3 build_compare.py      -> writes <a>-vs-<b>.html for every pair, plus compare.html
Styles: site.css + review.css + compare.css. Header/footer from _header.html/_footer.html.
"""
import json, os, html
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from build_reviews import L, CK, XX, SAMPLE, lg, esc, HEADER, FOOTER

CFG = json.load(open('data/compare.json'))
PAIRS = CFG['pairs']


def slug(p):
    return f"{p['a']}-vs-{p['b']}"


def vs_href(a, b):
    """Compare page for a pair in either order, or None."""
    for p in PAIRS:
        if {p['a'], p['b']} == {a, b}:
            return slug(p) + '.html'
    return None


# fit rows that mean the same thing under different names
ALIAS = {
    'Memberships and auto-billing': 'Memberships and packages', 'Memberships and payment plans': 'Memberships and packages',
    'Memberships': 'Memberships and packages', 'Packages and banked credits': None,
    'Intake forms and charting': 'Charting', 'Charting and SOAP notes': 'Charting', 'Charting and sign-off': 'Charting',
    'Charting and AI Scribe': 'Charting', 'Deposits': 'Deposits and no-show fees',
    'Prequalify without hurting credit': 'Soft credit check', 'Soft credit check first': 'Soft credit check',
    '0% options': '0% APR options', 'True 0% APR option': '0% APR options', '0% or deferred interest': '0% APR options',
    'Risk if patient misses': 'Risk if patient defaults', 'Deferred-interest style plan': 'Deferred interest',
    'Sign up fee': 'Monthly fee', 'Provider fee': 'Monthly fee',
}


def fitmap(d):
    out = {}
    for name, cls, txt in d['fit']:
        k = ALIAS.get(name, name)
        if k and k not in out:
            out[k] = (cls, txt)
    return out


def first_fact(d, *labels):
    f = dict(d['facts'])
    for l in labels:
        if l in f:
            return f[l]
    return d['facts'][0][1]


def head(title, desc, extra=''):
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
<link rel="stylesheet" href="review.css">
<link rel="stylesheet" href="compare.css">
{extra}</head>
<body>
{HEADER}'''


def side(p):
    others = [q for q in PAIRS if q is not p][:6]
    links = ''.join(f'<a href="{slug(q)}.html"><span class="duo">{lg(q["a"])}{lg(q["b"])}</span>{L[q["a"]][0]} vs {L[q["b"]][0]}</a>' for q in others)
    return f'''<aside class="side">
    <div class="s-match">
      <b>Still not sure?</b>
      <p>Answer 5 quick questions and we'll introduce 3 options that fit your spa, free.</p>
      <a class="btn btn-pink" href="index.html#match">Get matched free</a>
    </div>
    <div class="s-vs"><b>More comparisons</b>{links}<a href="compare.html" style="color:var(--accent)">See all comparisons →</a></div>
  </aside>'''


def page(p):
    a, b = (json.load(open(f'data/{k}.json')) for k in (p['a'], p['b']))
    ka, kb = p['a'], p['b']
    na, nb = a['name'], b['name']
    fin = a['cat'] == 'Patient financing'
    cat_href = 'financing.html' if fin else ('emr.html' if a['cat'].startswith('EMR') and b['cat'].startswith('EMR') else 'software.html')
    cat_name = 'Patient financing' if fin else ('EMR and charting' if cat_href == 'emr.html' else 'Booking software')
    price_lbl = 'Merchant fee' if fin else 'Starting price'

    def hero_col(d, k):
        price = first_fact(d, 'Merchant fee', 'Monthly fee') if fin else first_fact(d, 'Starting price')
        best = dict(d['facts']).get('Best for') or d['take'].rstrip('.')
        badge = f'<span class="badge">{d["badge"]}</span>' if d.get('badge') else ''
        return f'''<div class="vs-col">
          <div class="vs-id">{lg(k)}<div><b>{d['name']}</b><span class="score"><i>{d['score']:.1f}</i>Editor score</span></div></div>
          {badge}
          <dl class="vs-dl"><div><dt>{price_lbl}</dt><dd>{price}</dd></div><div><dt>{'In short' if fin else 'Best for'}</dt><dd>{best}</dd></div></dl>
          <div class="vs-btns"><a class="btn" href="{d['url']}" rel="nofollow sponsored noopener" target="_blank">Visit website ↗</a><a class="btn-o" href="{k}.html">Read review</a></div>
        </div>'''

    choose = lambda d, items: f'''<div class="ch"><h3>Choose {d['name']} if…</h3><ul>{''.join(f'<li>{CK}{x}</li>' for x in items)}</ul><a class="lnk" href="{d['url']}" rel="nofollow sponsored noopener" target="_blank">Visit {d['name']} ↗</a></div>'''

    glance = ''.join(f'<tr><th>{r}</th><td>{x}</td><td>{y}</td></tr>' for r, x, y in p['glance'])

    fa, fb = fitmap(a), fitmap(b)
    rows = list(fa) + [k for k in fb if k not in fa]
    cell = lambda m, k: (f'<td class="{m[k][0]}">{m[k][1]}</td>' if k in m else '<td class="nl">Not listed</td>')
    feat = ''.join(f'<tr><th>{k}</th>{cell(fa, k)}{cell(fb, k)}</tr>' for k in rows)

    def plans(d, k):
        pr = d['pricing']
        items = ''
        for pl in pr.get('plans', []):
            price = pl.get('priceTxt') or ('Custom' if pl.get('m') is None else f"${pl['m']}")
            unit = f"/mo {pl.get('unit', '')}".strip() if pl.get('m') is not None else pl.get('unitTxt', '')
            items += f'<li><span><b>{pl["n"]}</b><small>{pl.get("d", "")}</small></span><em>{price}<small>{unit}</small></em></li>'
        body = f'<ul class="vs-plans">{items}</ul>' if items else f'<div class="nopub">{pr.get("nopub") or pr["lead"]}</div>'
        return f'''<div class="vs-pr"><div class="vs-pr-h">{lg(k)}<b>{pr.get('title', d['name'] + ' pricing')}</b></div>
          <p class="lead2">{pr['lead']}</p>{body}<a class="lnk" href="{k}.html#pricing">Full {d['name']} pricing →</a></div>'''

    def pc(d, k):
        return f'''<div class="vs-pc"><div class="vs-pr-h">{lg(k)}<b>{d['name']}</b></div>
          <div class="pros"><h3>What we like</h3><ul>{''.join(f'<li>{CK}{x}</li>' for x in d['pros'][:4])}</ul></div>
          <div class="cons"><h3>Watch out for</h3><ul>{''.join(f'<li>{XX}{x}</li>' for x in d['cons'][:4])}</ul></div></div>'''

    shared = [r for r in a['ratings'] if r in b['ratings']]
    rbars = ''.join(f'''<div class="duel"><span class="dn">{r}</span>
        <div class="dl"><b>{a['ratings'][r]:.1f}</b><span class="t"><i style="width:{a['ratings'][r] / 5 * 100:.0f}%"{' class="w"' if a['ratings'][r] >= b['ratings'][r] else ''}></i></span></div>
        <div class="dl"><b>{b['ratings'][r]:.1f}</b><span class="t"><i style="width:{b['ratings'][r] / 5 * 100:.0f}%"{' class="w"' if b['ratings'][r] >= a['ratings'][r] else ''}></i></span></div></div>''' for r in shared)

    faq = ''.join(f'<details><summary>{q}</summary><p>{x}</p></details>' for q, x in p['faq'])
    # optional in-depth sections (e.g. merged from an older long-form blog post): [{"id","h2","html"}]
    deep = ''.join(f'<section class="blk deep" id="{d["id"]}"><h2>{d["h2"]}</h2>{d["html"]}</section>' for d in p.get('deep', []))
    ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in p['faq']]})

    title = f'{na} vs {nb} for Med Spas'
    return head(title, p['meta'], f'<script type="application/ld+json">{ld}</script>\n') + f'''
<div class="wrap crumbs"><a href="index.html">Home</a><span>›</span><a href="compare.html">Compare</a><span>›</span><a href="{cat_href}">{cat_name}</a><span>›</span>{na} vs {nb}</div>

<section class="pp">
  <div class="wrap">
    <div class="vs-box">
      <h1>{na} <span>vs</span> {nb}</h1>
      <p class="vs-sub">Which one fits your med spa? We compared {'fees, credit checks, interest and payouts' if fin else 'price, charting, memberships and ease of use'} side by side.</p>
      <div class="by"><img src="gabe.webp" alt="Gabe Meierotto" width="40" height="40"><span>Reviewed by <b>Gabe Meierotto</b>, former Director of CRO at LaserAway · Updated December 2026</span></div>
      <div class="vs-cols">
        {hero_col(a, ka)}
        <div class="vs-mid">vs</div>
        {hero_col(b, kb)}
      </div>
      <div class="verdict-box">
        <img src="gabe.webp" alt="Gabe Meierotto">
        <div><b>The short answer</b><p>{p['verdict']}</p><small>Editor scores are {SAMPLE} until our full testing is done.</small></div>
      </div>
    </div>
  </div>
</section>

<nav class="ptabs" id="ptabs">
  <div class="wrap">
    <a href="#choose" class="on">Which to choose</a><a href="#glance">At a glance</a><a href="#features">Features</a><a href="#pricing">{'Costs' if fin else 'Pricing'}</a><a href="#pros">Pros and cons</a><a href="#ratings">Ratings</a>{'<a href="#' + p["deep"][0]["id"] + '">In depth</a>' if p.get("deep") else ""}<a href="#faq">FAQ</a>
  </div>
</nav>

<div class="wrap pl">
  <main>
    <section class="blk" id="choose">
      <h2>Which one should you choose?</h2>
      <p class="lead">The quick way to decide, based on how your spa runs.</p>
      <div class="chs">{choose(a, p['chooseA'])}{choose(b, p['chooseB'])}</div>
    </section>

    <section class="blk" id="glance">
      <h2>{na} vs {nb} at a glance</h2>
      <p class="lead">The differences that matter most, from each company's website, checked December 2026.</p>
      <div class="vs-tw"><table class="vs-t"><thead><tr><th></th><th>{lg(ka)}{na}</th><th>{lg(kb)}{nb}</th></tr></thead><tbody>{glance}</tbody></table></div>
    </section>

    <section class="blk" id="features">
      <h2>{'How they handle the details' if fin else 'Med spa features'}</h2>
      <p class="lead">The same checklist we use in every review. Green means yes, amber means check with the vendor.</p>
      <div class="vs-tw"><table class="vs-t vs-f"><thead><tr><th></th><th>{lg(ka)}{na}</th><th>{lg(kb)}{nb}</th></tr></thead><tbody>{feat}</tbody></table></div>
    </section>

    <section class="blk" id="pricing">
      <h2>{'What each costs your spa' if fin else 'Pricing compared'}</h2>
      <p class="lead">Published prices, checked December 2026. Confirm with each vendor before you buy.</p>
      <div class="vs-2">{plans(a, ka)}{plans(b, kb)}</div>
    </section>

    <section class="blk" id="pros">
      <h2>Pros and cons</h2>
      <p class="lead">What stood out, good and bad. {SAMPLE}</p>
      <div class="vs-2">{pc(a, ka)}{pc(b, kb)}</div>
    </section>

    <section class="blk" id="ratings">
      <h2>Ratings head to head</h2>
      <p class="lead">How each scored on our checklist. <span class="sample">Sample scores</span></p>
      <div class="duel-h"><span></span><span>{lg(ka)}{na}</span><span>{lg(kb)}{nb}</span></div>
      <div class="duels">{rbars}</div>
    </section>

    {deep}
    <section class="blk faq2" id="faq">
      <h2>{na} vs {nb} FAQ</h2>
      {faq}
    </section>
  </main>

  {side(p)}
</div>

{FOOTER}
<script>
const secs=[...document.querySelectorAll('main section[id]')], tabs=[...document.querySelectorAll('#ptabs a')];
addEventListener('scroll',()=>{{let cur=secs[0].id;for(const s of secs){{if(s.getBoundingClientRect().top<180)cur=s.id;}}tabs.forEach(t=>t.classList.toggle('on',t.getAttribute('href')==='#'+cur));}},{{passive:true}});
</script>
</body>
</html>
'''


def blurb(v):
    parts = v.split('. ')
    out = parts[0]
    if len(out) < 60 and len(parts) > 1:
        out += '. ' + parts[1]
    return out.rstrip('.') + '.'


def hub():
    groups = {'Booking software': [], 'Patient financing': []}
    for p in PAIRS:
        a = json.load(open(f"data/{p['a']}.json"))
        groups.setdefault('Patient financing' if a['cat'] == 'Patient financing' else 'Booking software', []).append(p)
    secs = ''
    for g, ps in groups.items():
        cards = ''
        for p in ps:
            cards += f'''<a class="hub-card" href="{slug(p)}.html"><span class="duo big2">{lg(p['a'])}{lg(p['b'])}</span>
              <b>{L[p['a']][0]} vs {L[p['b']][0]}</b><p>{blurb(p['verdict'])}</p><span class="lnk">Read comparison →</span></a>'''
        if not ps:
            continue
        secs += f'<h2 class="hub-h">{g}</h2><div class="hub">{cards}</div>'
    return head('Compare Med Spa Software', 'Head-to-head comparisons of the software and patient financing med spas use most.').replace(' style="color:var(--accent)"', '').replace('<a href="compare.html">Compare</a>', '<a href="compare.html" style="color:var(--accent)">Compare</a>', 1) + f'''
<div class="wrap crumbs"><a href="index.html">Home</a><span>›</span>Compare</div>
<section class="pp"><div class="wrap"><div class="vs-box">
  <h1>Compare med spa software, <span>head to head</span></h1>
  <p class="vs-sub">Choosing between two? Each comparison puts prices, features and fit side by side, so you can decide in a few minutes.</p>
  <div class="by"><img src="gabe.webp" alt="Gabe Meierotto" width="40" height="40"><span>Reviewed by <b>Gabe Meierotto</b>, former Director of CRO at LaserAway</span></div>
</div></div></section>
<div class="wrap hub-wrap">{secs}
  <div class="mid-cta2"><div><b>Not sure which two to compare?</b><p>Answer 5 quick questions and we'll introduce 3 options that fit your spa, free.</p></div><a class="btn btn-pink" href="index.html#match">Get matched free</a></div>
</div>
{FOOTER}
</body>
</html>
'''


if __name__ == '__main__':
    for p in PAIRS:
        open(slug(p) + '.html', 'w').write(page(p))
        print('built', slug(p))
    open('compare.html', 'w').write(hub())
    print('built compare')
