#!/usr/bin/env python3
"""Build best-med-spa-seo-companies.html (SEO list page).
Data: data/seo-list.json (order, SEO scores, badges, verdicts, page copy)
      + data/seo-facts-1.json / seo-facts-2.json (SEO facts for agencies on our main list)
      + data/agency-<slug>.research.json ("seo" + "listEntry" for SEO specialists not on the main list)
      + data/agencies.json (base agency info).
Usage: python3 build_seo.py
"""
import json, os, html, glob
os.chdir(os.path.dirname(os.path.abspath(__file__)))
H = open('_header.html').read().replace('style="color:var(--accent)"', '')
H = H.replace('href="agencies.html"', 'href="agencies.html" style="color:var(--accent)"', 1)
F = open('_footer.html').read()
C = json.load(open('data/seo-list.json'))
BASE = {a['slug']: a for a in json.load(open('data/agencies.json'))['agencies']}
FACTS = {}
for f in sorted(glob.glob('data/seo-facts-*.json')):
    FACTS.update(json.load(open(f)))
esc = lambda s: html.escape(str(s), quote=True)
CK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>'
XX = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round"><path d="M18 6 6 18M6 6l12 12"/></svg>'
INC = [('localSeo', 'Local SEO'), ('googleBusinessProfile', 'Google Business Profile'), ('treatmentPages', 'Treatment pages'),
       ('blogContent', 'Blog content'), ('technicalSeo', 'Technical SEO'), ('linkBuilding', 'Link building'),
       ('aiSearch', 'AI search'), ('citations', 'Citations')]


def load(slug):
    """Return (agency, seo facts, has review page)."""
    r = f'data/agency-{slug}.research.json'
    res = json.load(open(r)) if os.path.exists(r) else {}
    a = BASE.get(slug) or res.get('listEntry')
    s = FACTS.get(slug) or res.get('seo') or {}
    return a, s, os.path.exists(f'{slug}-review.html')


def lg(a):
    return f'<span class="lg{" full" if a.get("full") else ""}"><img src="logos/{a["logo"]}" alt="{esc(a["name"])} logo"></span>'


def inc_state(v):
    if v is True or (isinstance(v, str) and v.strip().lower() not in ('', 'false', 'no', 'null')):
        return 1
    return 0 if v is False else 2


ROWS = []
for i, o in enumerate(C['order'], 1):
    a, s, has_review = load(o['slug'])
    inc = s.get('includes') or {}
    s = dict(s, price=o.get('price') or s.get('price'), minTerm=o.get('term') or s.get('minTerm'))
    ROWS.append(dict(o=o, a=a, s=s, i=i, review=has_review, st={k: inc_state(inc.get(k)) for k, _ in INC}))

picks = ''
for p in C['picks']:
    r = next(x for x in ROWS if x['a']['slug'] == p['slug'])
    a, s = r['a'], r['s']
    picks += f'''<div class="pick"><span class="badge">{p["badge"]}</span>
  <div class="pick-top">{lg(a)}<div><b>{esc(a["name"])}</b></div></div>
  <div class="pick-meta"><span>SEO price: <b>{esc(s.get("price") or "Quote")}</b></span><span>{esc(s.get("minTerm") or "Minimum term not stated")}</span></div>
  <p>{p["why"]}</p>
  <div class="pick-a"><a class="btn" href="index.html#match" data-need="Marketing agency" data-vendor="{esc(a["name"])}">Request an intro</a><a class="lnk" href="#s-{a["slug"]}">See details</a></div></div>'''

rows = ''
for r in ROWS:
    a, s, o, i = r['a'], r['s'], r['o'], r['i']
    inc = s.get('includes') or {}
    chips = ''.join(f'<span class="y">{CK}{n}{(": " + esc(inc[k])) if k == "blogContent" and isinstance(inc.get(k), str) else ""}</span>' for k, n in INC if r["st"][k] == 1)
    unk = ', '.join(n for k, n in INC if r['st'][k] == 2)
    unk = f'<p class="unk">Not stated: {unk}</p>' if unk else ''
    res = s.get('result') or {}
    claim = f'<p class="claim"><b>They say:</b> {esc(res["claim"])}</p>' if res.get('claim') else ''
    likes = o.get('likes') or [n for k, n in INC if r['st'][k] == 1][:4]
    asks = o.get('asks') or ([s['watchOut']] if s.get('watchOut') else [])
    facts = [('Minimum term', s.get('minTerm') or 'Not stated'),
             ('Buy SEO alone?', 'Yes' if s.get('seoOnly') else 'Part of a bundle'), ('Focus', a['focus'])]
    facts_html = ''.join(f'<div><dt>{k}</dt><dd>{esc(v)}</dd></div>' for k, v in facts)
    review = f'<a class="btn-o" href="{a["slug"]}-review.html">Read full review</a>' if r['review'] else ''
    rows += f'''<article class="ag2" id="s-{a["slug"]}" data-inc="{"|".join(k for k, _ in INC if r["st"][k] == 1)}" data-alone="{1 if s.get("seoOnly") else 0}" data-pub="{1 if s.get("priceNum") else 0}" data-rank="{i}" data-price="{s.get("priceNum") or 999999}">
  <div class="p-top">{lg(a)}
    <div><div class="p-name"><b>{esc(a["name"])}</b>{f'<span class="badge">{o["badge"]}</span>' if o.get("badge") else ''}</div><p class="p-sub">{esc(a["oneLiner"])}</p></div>
    <div class="p-price"><b>{esc((s.get("price") or "Quote").split(" (")[0])}</b><span>SEO price</span></div></div>
  {f'<a class="lead-shot" href="{a["slug"]}-review.html"><img src="img/agencies/{a["slug"]}/home-d.webp" alt="{esc(a["name"])} website homepage" width="1200" height="750"></a>' if i == 1 and r["review"] else ""}
  <div class="ag-body">
    <div>
      <p class="verdict"><b>Our take:</b> {o["verdict"]}</p>
      {claim}
      <div class="pc2 one"><div class="cons"><h4>Ask about</h4><ul>{"".join(f"<li>{XX}{esc(x)}</li>" for x in asks)}</ul></div></div>
    </div>
    <dl class="ag-facts2">{facts_html}</dl>
  </div>
  <div class="feats">{chips}</div>{unk}
  <div class="p-act"><a class="btn" href="index.html#match" data-need="Marketing agency" data-vendor="{esc(a["name"])}">Request an intro</a>{review}<a class="btn-o" href="{esc(a["url"])}" target="_blank" rel="nofollow noopener">Visit website ↗</a></div>
  <button class="more-b" type="button" aria-expanded="false" data-t="What the SEO includes">What the SEO includes</button>
</article>'''
    if i == 4:
        rows += '''<div class="mid-cta"><div><b>Not sure which SEO company fits?</b><p>Tell us your city, treatments and budget and we'll introduce 3 SEO teams that work with spas like yours, free.</p></div><a class="btn btn-pink" href="index.html#match" data-need="Marketing agency">Get matched free</a></div>'''

priced = sorted([r for r in ROWS if r['s'].get('priceNum')], key=lambda r: r['s']['priceNum'])
price_rows = ''.join(f'<tr><th><div class="pn2"><span class="lg sm"><img src="logos/{r["a"]["logo"]}" alt=""></span><span>{esc(r["a"]["name"])}</span></div></th><td>{esc(r["s"]["price"])}</td><td>{esc(r["s"].get("minTerm") or "Not stated")}</td></tr>' for r in priced)
inc_filters = ''.join(f'<label><input type="checkbox" name="inc" value="{k}">{n}</label>' for k, n in INC)
g = lambda items: ''.join(f'<div class="g-item"><i>{i}</i><div><b>{t}</b><p>{w}</p></div></div>' for i, (t, w) in enumerate(items, 1))
flags = ''.join(f'<li>{XX}<span><b>{t}</b> {w}</span></li>' for t, w in C['redFlags'])
faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in C['faq'])
vs = C['specialistVsFull']
ld = json.dumps([{"@context": "https://schema.org", "@type": "ItemList", "name": "Best med spa SEO companies", "itemListElement": [
    {"@type": "ListItem", "position": r['i'], "name": r['a']['name'], "url": r['a']['url']} for r in ROWS]},
    {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in C['faq']]}])

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Best Med Spa SEO Companies</title>
<meta name="description" content="{esc(C['metaDesc'].replace('{n}', str(len(ROWS))))}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Young+Serif&family=DM+Serif+Display&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
<link rel="stylesheet" href="list.css">
<style>
.feats .q{{background:#FBF3E4;color:#9A6F22}}
.feats-h{{font-size:12.5px;font-weight:700;color:var(--soft);margin-right:4px;align-self:center}}
.vs2{{display:grid;grid-template-columns:1fr 1fr;gap:18px}}
.vs2 > div{{background:var(--card);border-radius:24px;padding:26px;box-shadow:0 24px 40px -38px rgba(61,24,56,.55)}}
.vs2 h3{{font-size:22px;margin-bottom:6px}}
.vs2 p{{color:var(--soft);font-size:15.5px;margin-bottom:12px}}
.vs2 ul{{list-style:none;display:flex;flex-direction:column;gap:8px}}
.vs2 li{{display:flex;gap:9px;font-size:15px}}
.vs2 li svg{{width:16px;height:16px;color:var(--accent);flex:none;margin-top:3px}}
@media (max-width:760px){{.vs2{{grid-template-columns:1fr}}}}
</style>
<script type="application/ld+json">{ld}</script>
<link rel="stylesheet" href="theme-v5.css">
</head>
<body>
{H}
<div class="wrap crumbs"><a href="index.html">Home</a><span>›</span><a href="agencies.html">Marketing agencies</a><span>›</span>SEO companies</div>

<section class="ph desk">
  <div class="wrap">
    <div class="ph-box">
      <div class="ph-in">
        <div>
          <h1>Best med spa SEO companies <span>for 2026</span></h1>
          <p class="ph-sub">{C['sub'].replace('{n}', str(len(ROWS)))}</p>
          <div class="by"><img src="gabe.webp" alt="Gabe Meierotto" width="44" height="44"><span>Reviewed by <b>Gabe Meierotto</b>, former Director of CRO at LaserAway</span></div>
        </div>
        <div class="ph-side">
          <b>On this page</b>
          <ol>
            <li><a href="#picks">Our top picks</a></li>
            <li><a href="#list">All med spa SEO companies, compared</a></li>
            <li><a href="#type">Specialist or full-service agency?</a></li>
            <li><a href="#good">What good med spa SEO looks like</a></li>
            <li><a href="#cost">What med spa SEO costs</a></li>
          </ol>
        </div>
      </div>
      <div class="subcats">
        <a href="agencies.html">All agencies</a><a class="on" href="#list">SEO</a>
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
    <div class="sec-h"><h2>All med spa SEO companies, compared</h2><p>Filter by what the SEO includes, whether you can buy it on its own and whether the price is published.</p></div>
    <div class="lay">
      <aside class="filters" id="filters">
        <h3>Filter</h3>
        <div class="f-group"><b>SEO must include</b>{inc_filters}</div>
        <div class="f-group"><b>How it's sold</b>
          <label><input type="checkbox" name="alone" value="1">SEO on its own</label>
          <label><input type="checkbox" name="pub" value="1">Published SEO price</label>
        </div>
        <button class="f-clear" id="fclear">Clear filters</button>
      </aside>
      <div>
        <div class="l-head">
          <p id="count"></p>
          <div style="display:flex;gap:10px">
            <button class="btn-o mfilter" id="mfilter" style="padding:8px 16px;font-size:14px">Filters</button>
            <select id="sort"><option value="rank">Sort: Our picks first</option><option value="price">Sort: Lowest SEO price</option></select>
          </div>
        </div>
        <p class="sec-note" style="text-align:left">SEO prices, terms and what's included come from each company's website, checked December 2026. Ask about anything listed as not stated.</p>
        <div class="prods" id="prods">{rows}</div>
        <div class="empty" id="empty" hidden>No companies match those filters. <button class="f-clear" onclick="document.getElementById('fclear').click()">Clear filters</button></div>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="type" style="padding-top:90px">
  <div class="wrap">
    <div class="sec-h"><h2>SEO specialist or full-service agency?</h2><p>{vs['intro']}</p></div>
    <div class="vs2">
      <div><h3>{vs['a']['title']}</h3><p>{vs['a']['lead']}</p><ul>{"".join(f"<li>{CK}{x}</li>" for x in vs['a']['points'])}</ul></div>
      <div><h3>{vs['b']['title']}</h3><p>{vs['b']['lead']}</p><ul>{"".join(f"<li>{CK}{x}</li>" for x in vs['b']['points'])}</ul></div>
    </div>
  </div>
</section>

<section class="sec" id="good" style="padding-top:90px">
  <div class="wrap guide">
    <h2>What good med spa SEO looks like</h2>
    {g(C['goodSeo'])}
  </div>
</section>

<section class="sec" id="cost" style="padding-top:90px">
  <div class="wrap">
    <div class="sec-h"><h2>What med spa SEO costs</h2><p>{C['costIntro']}</p></div>
    <div class="cost2">
      <div class="tbl-wrap"><table class="ptbl"><thead><tr><th>Company</th><th>Published SEO price</th><th>Minimum term</th></tr></thead><tbody>{price_rows}</tbody></table></div>
      <div class="cost-notes">{"".join(f'<div class="cn"><b>{t}</b><p>{w}</p></div>' for t, w in C['costNotes'])}</div>
    </div>
    <p class="sec-note">Only companies that publish an SEO price are in the table. {len(ROWS) - len(priced)} of {len(ROWS)} quote after a call.</p>
  </div>
</section>

<section class="sec" id="questions" style="padding-top:90px">
  <div class="wrap guide">
    <h2>Questions to ask an SEO company before you sign</h2>
    {g(C['questions'])}
  </div>
</section>

<section class="sec" id="flags" style="padding-top:90px">
  <div class="wrap guide">
    <h2>SEO red flags</h2>
    <ul class="flags">{flags}</ul>
  </div>
</section>

<section class="sec" id="method" style="padding-top:90px">
  <div class="wrap method">
    <div>
      <h2>How we pick</h2>
      <p>We only list companies that focus on med spas or aesthetic practices.</p>
      <p>Every company gets the same checklist, and the facts come from its own website and terms.</p>
      <p>Companies can pay to be introduced to owners who ask, but paying never changes a review or where a company appears.</p>
    </div>
    <div class="weights">{"".join(f'<div class="w"><div><strong>{t}</strong><span>{d}</span></div></div>' for w, t, d in C['weights'])}</div>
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
  const inc=$$('input[name=inc]:checked').map(i=>i.value), alone=$('input[name=alone]').checked, pub=$('input[name=pub]').checked;
  let n=0; const cards=$$('.ag2');
  cards.forEach(c=>{{const s=c.dataset.inc.split('|');const ok=inc.every(x=>s.includes(x))&&(!alone||c.dataset.alone==='1')&&(!pub||c.dataset.pub==='1');c.hidden=!ok;if(ok)n++;}});
  const key=$('#sort').value, box=$('#prods'), mid=box.querySelector('.mid-cta');
  cards.sort((a,b)=>key==='price'?a.dataset.price-b.dataset.price:a.dataset.rank-b.dataset.rank).forEach(c=>box.appendChild(c));
  const vis=cards.filter(c=>!c.hidden); if(mid){{ if(vis.length>4) vis[3].after(mid); else box.appendChild(mid); }}
  $('#count').innerHTML=`Showing <b>${{n}}</b> of ${{cards.length}} companies`; $('#empty').hidden=n>0;
}}
$$('#filters input').forEach(i=>i.onchange=apply); $('#sort').onchange=apply;
$('#fclear').onclick=()=>{{$$('#filters input').forEach(i=>i.checked=false);apply();}};
$('#mfilter').onclick=()=>$('#filters').classList.toggle('open');
apply();
</script>
</body>
</html>
'''
open('best-med-spa-seo-companies.html', 'w').write(page)
print('built best-med-spa-seo-companies.html,', len(ROWS), 'companies')
