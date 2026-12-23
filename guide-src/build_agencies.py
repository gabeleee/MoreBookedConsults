#!/usr/bin/env python3
"""Build agencies.html from data/agencies.json (curated) using the software-page look."""
import json, os, html, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
H = open('_header.html').read().replace('style="color:var(--accent)"', '')
H = H.replace('href="agencies.html"', 'href="agencies.html" style="color:var(--accent)"', 1)
F = open('_footer.html').read()
D = json.load(open('data/agencies.json'))
A = D['agencies']
esc = lambda s: html.escape(str(s), quote=True)
CK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>'
XX = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round"><path d="M18 6 6 18M6 6l12 12"/></svg>'
SERV = D['services']  # canonical service list


def lg(a, cls=''):
    return f'<span class="lg{" full" if a.get("full") else ""}{cls}"><img src="logos/{a["logo"]}" alt="{esc(a["name"])} logo"></span>'


def budget_bucket(a):
    p = a.get('priceNum')
    if p is None: return 'quote'
    return 'u2' if p < 2000 else ('u5' if p <= 5000 else 'o5')


picks = ''.join(f'''<div class="pick"><span class="badge">{p["badge"]}</span>
  <div class="pick-top">{lg(a)}<div><b>{esc(a["name"])}</b></div></div>
  <div class="pick-meta"><span>{"Price by <b>quote</b>" if a["price"] == "Quote" else "From <b>" + esc(a["price"]) + "</b>"}</span><span>Contract: {esc(a["contract"].lower() if a["contract"]!="Not stated" else "not stated")}</span></div>
  <p>{p["why"]}</p>
  <div class="pick-a"><a class="btn" href="index.html#match" data-need="Marketing agency" data-vendor="{esc(a["name"])}">Request an intro</a><a class="lnk" href="{a["slug"]}-review.html">Read review</a></div></div>''' for p in D['picks'] for a in [next(x for x in A if x['slug'] == p['slug'])])

rows = ''
for i, a in enumerate(A, 1):
    serv = ''.join(f'<span class="{"y" if s in a["services"] else "n"}">{CK if s in a["services"] else ""}{s}</span>' for s in SERV)
    facts = ''.join(f'<div><dt>{k}</dt><dd>{esc(v)}</dd></div>' for k, v in [
        ('Contract', a['contract']), ('Focus', a['focus']), ('Based in', a.get('hq') or 'Not stated')])
    claim = f'<p class="claim"><b>They say:</b> {a["claim"]}</p>' if a.get('claim') else ''
    rows += f'''<article class="ag2" id="a-{a["slug"]}" data-serv="{"|".join(a["services"])}" data-budget="{budget_bucket(a)}" data-mtm="{1 if a.get("mtm") else 0}" data-rank="{i}" data-price="{a.get("priceNum") if a.get("priceNum") is not None else 999999}">
  <div class="p-top">{lg(a)}
    <div><div class="p-name"><b>{esc(a["name"])}</b>{f'<span class="badge">{a["badge"]}</span>' if a.get("badge") else ''}</div><p class="p-sub">{a["oneLiner"]}</p></div>
    <div class="p-price"><b>{esc(a["price"])}</b><span>{"published start" if a.get("priceNum") is not None else "not published"}</span></div></div>
  {f'<a class="lead-shot" href="{a["slug"]}-review.html"><img src="img/agencies/{a["slug"]}/home-d.webp" alt="{esc(a["name"])} website homepage" width="1200" height="750"></a>' if i == 1 else ""}
  <div class="ag-body">
    <div>
      <p class="verdict"><b>Best for:</b> {a["bestFor"]}</p>
      {claim}
      <div class="pc2"><div class="pros"><h4>What stands out</h4><ul>{"".join(f"<li>{CK}{x}</li>" for x in a["pros"])}</ul></div>
      <div class="cons"><h4>Ask about</h4><ul>{"".join(f"<li>{XX}{x}</li>" for x in a["cons"])}</ul></div></div>
    </div>
    <dl class="ag-facts2">{facts}</dl>
  </div>
  <div class="feats">{serv}</div>
  <div class="p-act"><a class="btn" href="index.html#match" data-need="Marketing agency" data-vendor="{esc(a["name"])}">Request an intro</a><a class="btn-o" href="{a["slug"]}-review.html">Read review</a><a class="btn-o" href="{esc(a["url"])}" target="_blank" rel="nofollow noopener">Visit website ↗</a></div>
  <button class="more-b" type="button" aria-expanded="false" data-t="Services and terms">Services and terms</button>
</article>'''
    if i == 4:
        rows += '''<div class="mid-cta"><div><b>Not sure which agency fits?</b><p>Tell us your budget and goals and we'll introduce 3 agencies that work with spas like yours, free.</p></div><a class="btn btn-pink" href="index.html#match" data-need="Marketing agency">Get matched free</a></div>'''

price_rows = ''.join(f'<tr><th><div class="pn2">{lg(a, " sm")}<span>{esc(a["name"])}</span></div></th><td>{esc(a["price"])}</td><td>{esc(a.get("priceNote", ""))}</td></tr>' for a in A if a.get('priceNum') is not None)
qs = ''.join(f'<div class="g-item"><i>{i}</i><div><b>{q}</b><p>{w}</p></div></div>' for i, (q, w) in enumerate(D['questions'], 1))
flags = ''.join(f'<li>{XX}<span><b>{t}</b> {w}</span></li>' for t, w in D['redFlags'])
faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in D['faq'])
serv_filters = ''.join(f'<label><input type="checkbox" name="serv" value="{s}">{s}</label>' for s in SERV)
schema = json.dumps({"@context": "https://schema.org", "@type": "ItemList", "name": "Best med spa marketing agencies", "itemListElement": [{"@type": "ListItem", "position": i, "name": a["name"], "url": a["url"]} for i, a in enumerate(A, 1)]})
published = [a['priceNum'] for a in A if a.get('priceNum') is not None]

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Best Med Spa Marketing Agencies</title>
<meta name="description" content="We compared {len(A)} marketing agencies that specialize in med spas on services, pricing, contracts and fit. Plus what agencies cost and what to ask before you sign.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Young+Serif&family=DM+Serif+Display&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
<link rel="stylesheet" href="list.css">
<script type="application/ld+json">{schema}</script>
<link rel="stylesheet" href="theme-v5.css">
</head>
<body>
{H}
<div class="wrap crumbs"><a href="index.html">Home</a><span>›</span>Marketing agencies</div>

<section class="ph desk">
  <div class="wrap">
    <div class="ph-box">
      <div class="ph-in">
        <div>
          <h1>Best med spa marketing agencies <span>for 2026</span></h1>
          <p class="ph-sub">We compared {len(A)} agencies that specialize in med spas on what they do, what they cost, how long they lock you in and who they fit best.</p>
          <div class="by"><img src="gabe.webp" alt="Gabe Meierotto" width="44" height="44"><span>Reviewed by <b>Gabe Meierotto</b>, former Director of CRO at LaserAway</span></div>
        </div>
        <div class="ph-side">
          <b>On this page</b>
          <ol>
            <li><a href="#picks">Our top picks</a></li>
            <li><a href="#list">All med spa agencies, compared</a></li>
            <li><a href="#cost">What an agency costs</a></li>
            <li><a href="#questions">Questions to ask before you sign</a></li>
            <li><a href="#flags">Red flags</a></li>
          </ol>
        </div>
      </div>
      <div class="subcats">
        <a class="on" href="#list">All agencies</a>{"".join(f'<a href="best-med-spa-seo-companies.html">{s}</a>' if s == 'SEO' else f'<a href="#list" data-quick="{s}">{s}</a>' for s in D['quick'])}
      </div>
    </div>
  </div>
</section>

<section class="sec" id="picks" style="padding-top:64px">
  <div class="wrap">
    <div class="sec-h"><h2>Our top picks</h2><p>The short answer, if you only have a minute.</p></div>
    <div class="picks">{picks}</div>
  </div>
</section>

<section class="sec" id="list" style="padding-top:80px">
  <div class="wrap">
    <div class="sec-h"><h2>All med spa agencies, compared</h2><p>Filter by the services you need, your budget and how long you're willing to commit.</p></div>
    <div class="lay">
      <aside class="filters" id="filters">
        <h3>Filter</h3>
        <div class="f-group"><b>Services</b>{serv_filters}</div>
        <div class="f-group"><b>Published starting price</b>
          <label><input type="radio" name="budget" value="any" checked>Any</label>
          <label><input type="radio" name="budget" value="u2">Under $2,000/mo</label>
          <label><input type="radio" name="budget" value="u5">$2,000 to $5,000/mo</label>
          <label><input type="radio" name="budget" value="quote">Quote only</label>
        </div>
        <div class="f-group"><b>Contract</b>
          <label><input type="checkbox" name="mtm" value="1">Month to month</label>
        </div>
        <button class="f-clear" id="fclear">Clear filters</button>
      </aside>
      <div>
        <div class="l-head">
          <p id="count"></p>
          <div style="display:flex;gap:10px">
            <button class="btn-o mfilter" id="mfilter" style="padding:8px 16px;font-size:14px">Filters</button>
            <select id="sort"><option value="rank">Sort: Our picks first</option><option value="price">Sort: Lowest published price</option></select>
          </div>
        </div>
        <p class="sec-note" style="text-align:left">Prices, contracts and services come from each agency's website, checked December 2026.</p>
        <div class="prods" id="prods">{rows}</div>
        <div class="empty" id="empty" hidden>No agencies match those filters. <button class="f-clear" onclick="document.getElementById('fclear').click()">Clear filters</button></div>
        <div class="vend-cta"><div><b>Run a med spa agency?</b><p>Get listed for free, or ask about a labeled Featured spot.</p></div><a class="btn-o" href="about.html#vendors">For agencies</a></div>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="cost" style="padding-top:90px">
  <div class="wrap">
    <div class="sec-h"><h2>What a med spa marketing agency costs</h2><p>{D['costIntro']}</p></div>
    <div class="cost2">
      <div class="tbl-wrap"><table class="ptbl"><thead><tr><th>Agency</th><th>Published starting price</th><th>What it covers</th></tr></thead><tbody>{price_rows}</tbody></table></div>
      <div class="cost-notes">{"".join(f'<div class="cn"><b>{t}</b><p>{w}</p></div>' for t, w in D['costNotes'])}</div>
    </div>
    <p class="sec-note">Only agencies that publish a price are in the table. {len(A) - len(published)} of {len(A)} agencies quote after a call.</p>
  </div>
</section>

<section class="sec" id="questions" style="padding-top:90px">
  <div class="wrap guide">
    <h2>Questions to ask before you sign</h2>
    {qs}
  </div>
</section>

<section class="sec" id="flags" style="padding-top:90px">
  <div class="wrap guide">
    <h2>Red flags</h2>
    <ul class="flags">{flags}</ul>
  </div>
</section>

<section class="sec" id="method" style="padding-top:90px">
  <div class="wrap method">
    <div>
      <h2>How we pick</h2>
      <p>We only list agencies that focus on med spas or aesthetic practices.</p>
      <p>Every company gets the same checklist, and the facts come from its own website and terms.</p>
      <p>Agencies can pay to be introduced to owners who ask, but paying never changes a review or where a company appears.</p>
    </div>
    <div class="weights">{"".join(f'<div class="w"><div><strong>{t}</strong><span>{d}</span></div></div>' for w, t, d in D['weights'])}</div>
  </div>
</section>

<section class="sec" style="padding-top:90px">
  <div class="wrap">
    <div class="sec-h"><h2>Questions owners ask</h2></div>
    <div class="faq">{faq}</div>
  </div>
</section>

{F}
<script>
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
function apply(){{
  const serv=$$('input[name=serv]:checked').map(i=>i.value), budget=$('input[name=budget]:checked').value, mtm=$('input[name=mtm]').checked;
  let n=0; const cards=$$('.ag2');
  cards.forEach(c=>{{const s=c.dataset.serv.split('|');const ok=serv.every(x=>s.includes(x))&&(budget==='any'||c.dataset.budget===budget)&&(!mtm||c.dataset.mtm==='1');c.hidden=!ok;if(ok)n++;}});
  const key=$('#sort').value, box=$('#prods'), mid=box.querySelector('.mid-cta');
  cards.sort((a,b)=>key==='price'?a.dataset.price-b.dataset.price:a.dataset.rank-b.dataset.rank).forEach(c=>box.appendChild(c));
  const vis=cards.filter(c=>!c.hidden); if(mid){{ if(vis.length>4) vis[3].after(mid); else box.appendChild(mid); }}
  $('#count').innerHTML=`Showing <b>${{n}}</b> of ${{cards.length}} agencies`; $('#empty').hidden=n>0;
}}
$$('#filters input').forEach(i=>i.onchange=apply); $('#sort').onchange=apply;
$('#fclear').onclick=()=>{{$$('input[name=serv],input[name=mtm]').forEach(i=>i.checked=false);$('input[name=budget][value=any]').checked=true;apply();}};
$('#mfilter').onclick=()=>$('#filters').classList.toggle('open');
$$('.subcats a').forEach(a=>a.onclick=()=>{{$$('.subcats a').forEach(x=>x.classList.toggle('on',x===a));$$('input[name=serv]').forEach(i=>i.checked=a.dataset.quick===i.value);apply();}});
apply();
</script>
</body>
</html>
'''
open('agencies.html', 'w').write(page)
print('built agencies.html,', len(A), 'agencies')
