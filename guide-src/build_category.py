#!/usr/bin/env python3
"""Build category pages (EMR, financing) in the software.html layout from data/cat-<name>.json + review JSONs.
Also rebuilds software.html from _software.src.html (header/footer injected).
Usage: python3 build_category.py
CSS: the <style> block of _software.src.html is reused verbatim, so all category pages stay in sync with software.html.
"""
import json, glob, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from build_reviews import L, esc, HEADER, FOOTER
from build_compare import ALIAS, PAIRS, slug as vs_slug

SRC = open('_software.src.html').read()
STYLE = SRC[SRC.index('<style>'):SRC.index('</style>') + 8]
SUBCATS = [('software.html', 'Booking software'), ('emr.html', 'EMR and charting'), ('financing.html', 'Patient financing'),
           ('#', 'Phones and AI receptionists'), ('#', 'Memberships')]


def subcats(cur):
    return '<div class="subcats">' + ''.join(
        f'<a{" class=\"on\"" if h == cur else ""} href="{h}">{n}</a>' for h, n in SUBCATS) + '</div>'


def fitmap(d):
    out = {}
    for name, cls, txt in d['fit']:
        k = ALIAS.get(name, name)
        if k and k not in out:
            out[k] = (cls, txt)
    return out


def state(v):
    """1 = has it, 0 = clearly doesn't, 2 = not published / check with vendor."""
    if not v:
        return 2
    cls, txt = v
    if cls == 'yes':
        return 1
    return 0 if txt.split(',')[0].strip() in ('No', 'None') else 2


def fact(d, labels):
    f = dict(d['facts'])
    for l in labels:
        if l in f:
            return f[l]
    return 'Not listed'


def build(cfg):
    P = []
    for i, p in enumerate(cfg['products']):
        d = json.load(open(f"data/{p['k']}.json"))
        fm = fitmap(d)
        subs = dict(list(d['ratings'].items())[:4])
        P.append({
            'k': p['k'], 'rank': i + 1, 'badge': p.get('badge', ''), 'score': d['score'],
            'price': p.get('price') if p.get('price') is not None else 99999, 'pub': p.get('price') is not None,
            'priceTxt': p['priceTxt'], 'best': p['best'], 'tags': p.get('tags', []), 'url': d['url'],
            'verdict': f"<b>{d['take']}</b> {d['takeRest']}",
            'pros': d['pros'][:3], 'cons': d['cons'][:2], 'subs': subs,
            'feats': {f: state(fm.get(f)) for f in cfg['feats']},
            'cells': {f: list(fm[f]) if f in fm else ['nl', 'Not listed'] for f in cfg['feats'] + cfg.get('tableExtra', [])},
            'facts': {lbl: fact(d, al) for lbl, al in cfg.get('tableFacts', [])},
        })
    keys = {p['k'] for p in cfg['products']}
    vs = [p for p in PAIRS if p['a'] in keys and p['b'] in keys]
    labels = cfg.get('featLabels', {})
    flabel = lambda f: labels.get(f, f)

    fgroups = ''
    for g in cfg['filters']:
        if g['type'] == 'any':
            opts = ''.join(f'<label><input type="checkbox" name="{g["key"]}" value="{v}">{t}</label>' for v, t in g['opts'])
        else:
            opts = ''.join(f'<label><input type="radio" name="{g["key"]}" value="{v}"{" checked" if v == "any" else ""}>{t}</label>' for v, t in g['opts'])
        fgroups += f'<div class="f-group"><b>{g["name"]}</b>{opts}</div>'
    fgroups += '<div class="f-group"><b>Must have</b>' + ''.join(
        f'<label><input type="checkbox" name="feat" value="{f}">{flabel(f)}</label>' for f in cfg['mustHave']) + '</div>'

    sort_opts = '<option value="rank">Sort: Our ranking</option><option value="score">Sort: Highest score</option>' + (
        '' if cfg.get('noPrice') else '<option value="price">Sort: Lowest price</option>')
    weights = ''.join(f'<div class="w"><b>{a}</b><div><strong>{b}</strong><span>{c}</span></div></div>' for a, b, c in cfg['method']['weights'])
    guide = ''.join(f'<div class="g-item"><i>{i + 1}</i><div><b>{t}</b>{"".join(f"<p>{x}</p>" for x in ps)}</div></div>' for i, (t, ps) in enumerate(cfg['guide']))
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in cfg['faq'])
    ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in cfg['faq']]})
    vs_html = ''
    if vs:
        vs_html = f'''<section class="sec" id="vs" style="padding-top:90px"><div class="wrap">
    <div class="sec-h"><h2>Head-to-head comparisons</h2><p>Choosing between two? Start here.</p></div>
    <div class="vs-links">{"".join(f'<a href="{vs_slug(p)}.html">{L[p["a"]][0]} vs {L[p["b"]][0]} →</a>' for p in vs)}<a href="compare.html">All comparisons →</a></div>
  </div></section>'''
    Ljs = json.dumps({p['k']: {'n': L[p['k']][0], 'f': L[p['k']][1], 'full': L[p['k']][2]} for p in cfg['products']})
    price_lbl = cfg.get('priceLabel', 'Starting price')

    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(cfg['title'])}</title>
<meta name="description" content="{esc(cfg['metaDesc'])}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Young+Serif&family=DM+Serif+Display&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
{STYLE}
<style>
.vs-links{{display:flex;flex-wrap:wrap;gap:10px;justify-content:center}}
.vs-links a{{background:var(--card);border:1.5px solid var(--line);border-radius:999px;padding:10px 18px;font-weight:700;font-size:15px}}
.vs-links a:hover{{border-color:var(--accent);color:var(--accent)}}
#tbl td.yes{{color:var(--good);font-weight:600}}#tbl td.ask{{color:#B8862E;font-weight:600}}#tbl td.nl{{color:var(--faint)}}
#tbl td{{font-size:14px}}
.feats span.q{{background:#FBF3E4;color:#9A6F22}}
.feats-key{{font-size:13px;color:var(--faint);margin-top:6px}}
</style>
<script type="application/ld+json">{ld}</script>
</head>
<body>
{HEADER}
<div class="wrap crumbs"><a href="index.html">Home</a><span>›</span><a href="index.html#software">Software</a><span>›</span>{cfg['crumb']}</div>

<section class="ph">
  <div class="wrap">
    <div class="ph-box">
      <div class="ph-in">
        <div>
          <h1>{cfg['h1']} <span>{cfg['h1span']}</span></h1>
          <p class="ph-sub">{cfg['sub']}</p>
          <div class="by"><img src="gabe.webp" alt="Gabe Meierotto" width="44" height="44"><span>Reviewed by <b>Gabe Meierotto</b>, former Director of CRO at LaserAway</span></div>
        </div>
        <div class="ph-side">
          <b>On this page</b>
          <ol>
            <li><a href="#picks">Our top picks</a></li>
            <li><a href="#list">{cfg['listTitle']}</a></li>
            <li><a href="#table">Side-by-side</a></li>
            <li><a href="#method">How we pick</a></li>
            <li><a href="#guide">How to choose</a></li>
          </ol>
        </div>
      </div>
      {subcats(cfg['out'])}
    </div>
  </div>
</section>

<section class="sec" id="picks" style="padding-top:64px">
  <div class="wrap">
    <div class="sec-h"><h2>Our top picks</h2><p>The short answer, if you only have a minute.</p></div>
    <p class="sec-note"><span class="sample">Sample scores</span></p>
    <div class="picks" id="picksEl"></div>
  </div>
</section>

<section class="sec" id="list" style="padding-top:80px">
  <div class="wrap">
    <div class="sec-h"><h2>{cfg['listTitle']}</h2><p>{cfg['listSub']}</p></div>
    <div class="lay">
      <aside class="filters" id="filters">
        <h3>Filter</h3>
        {fgroups}
        <button class="f-clear" id="fclear">Clear filters</button>
      </aside>
      <div>
        <div class="l-head">
          <p id="count"></p>
          <div style="display:flex;gap:10px">
            <button class="btn-o mfilter" id="mfilter" style="padding:8px 16px;font-size:14px">Filters</button>
            <select id="sort">{sort_opts}</select>
          </div>
        </div>
        <p class="sec-note" style="text-align:left"><span class="sample">Sample scores, pros and cons</span> Prices and features are from each company's website, December 2026. A <b style="color:#9A6F22">?</b> means the company doesn't publish it, so ask.</p>
        <div class="prods" id="prods"></div>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="table" style="padding-top:90px">
  <div class="wrap">
    <div class="sec-h"><h2>Side-by-side</h2><p>Every {cfg['noun'][:-1] if cfg['noun'].endswith('s') and not cfg['noun'].endswith('ies') else 'company'} on the same checklist. Green means yes, amber means check with the vendor.</p></div>
    <div class="tbl-wrap"><table id="tbl"></table></div>
  </div>
</section>
{vs_html}
<section class="sec" id="method" style="padding-top:90px">
  <div class="wrap method">
    <div>
      <h2>How we pick</h2>
      {''.join(f'<p>{x}</p>' for x in cfg['method']['intro'])}
    </div>
    <div class="weights">{weights}</div>
  </div>
</section>

<section class="sec" id="guide" style="padding-top:90px">
  <div class="wrap guide">
    <h2>{cfg['guideTitle']}</h2>
    {guide}
  </div>
</section>

<section class="sec" style="padding-top:90px">
  <div class="wrap">
    <div class="sec-h"><h2>Questions owners ask</h2></div>
    <div class="faq">{faq}</div>
  </div>
</section>

{FOOTER}
<div class="tray" id="tray"><span class="stack" id="trayStack"></span><span id="trayTxt"></span><a class="btn btn-pink" href="#table">Compare</a></div>

<script>
const L = {Ljs};
const lg = k => `<span class="lg${{L[k].full?' full':''}}"><img src="logos/${{L[k].f}}" alt="${{L[k].n}} logo"></span>`;
const ck = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>';
const xx = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round"><path d="M18 6 6 18M6 6l12 12"/></svg>';
const FEATS = {json.dumps(cfg['feats'])};
const FL = {json.dumps(labels)};
const fl = f => FL[f]||f;
const FILTERS = {json.dumps([{'key': g['key'], 'type': g['type']} for g in cfg['filters']])};
const TFACTS = {json.dumps([l for l, _ in cfg.get('tableFacts', [])])};
const TEXTRA = {json.dumps(cfg.get('tableExtra', []))};
const PL = {json.dumps(price_lbl)};
const P = {json.dumps(P)};

document.getElementById('picksEl').innerHTML = P.slice(0,4).map(p=>`
  <div class="pick"><span class="badge">${{p.badge}}</span>
    <div class="pick-top">${{lg(p.k)}}<div><b>${{L[p.k].n}}</b><span class="score"><i>${{p.score.toFixed(1)}}</i>Editor score</span></div></div>
    <div class="pick-meta"><span>${{PL}}: <b>${{p.priceTxt}}</b></span><span>${{p.best}}</span></div>
    <p>${{p.verdict.replace(/<\\/?b>/g,'').split('. ')[0].replace(/\\.$/,'')}}.</p>
    <a class="btn-o" href="#p-${{p.k}}">Jump to review</a>
  </div>`).join('');

const chosen = new Set();
function card(p){{
  return `<article class="prod" id="p-${{p.k}}">
    <div class="p-top"><span class="rank">${{p.rank}}</span>${{lg(p.k)}}
      <div><div class="p-name"><b>${{L[p.k].n}}</b>${{p.badge?`<span class="badge">${{p.badge}}</span>`:''}}</div><p class="p-sub">Best for ${{p.best.charAt(0).toLowerCase()+p.best.slice(1)}} · ${{PL.toLowerCase()}}: ${{p.priceTxt}}</p></div>
      <div class="p-score"><b>${{p.score.toFixed(1)}}</b><span>Editor score</span></div>
    </div>
    <div class="p-body">
      <div>
        <p class="verdict">${{p.verdict}}</p>
        <div class="pc2">
          <div class="pros"><h4>What we like</h4><ul>${{p.pros.map(x=>`<li>${{ck}}${{x}}</li>`).join('')}}</ul></div>
          <div class="cons"><h4>Watch out for</h4><ul>${{p.cons.map(x=>`<li>${{xx}}${{x}}</li>`).join('')}}</ul></div>
        </div>
      </div>
      <div class="subs">
        ${{Object.entries(p.subs).map(([n,v])=>`<div class="met${{v>=4.6?' top':''}}"><span>${{n}}</span><b>${{v.toFixed(1)}}</b><span class="t"><i style="width:${{v/5*100}}%"></i></span></div>`).join('')}}
        <div class="p-facts"><span>${{PL}}</span><b>${{p.priceTxt}}</b></div>
      </div>
    </div>
    <div class="feats">${{FEATS.map(f=>{{const v=p.feats[f];return `<span class="${{v===1?'y':v===2?'q':'n'}}"${{v===2?' title="Not published, check with the vendor"':''}}>${{v===1?ck:v===2?'?':''}}${{fl(f)}}</span>`;}}).join('')}}</div>
    <div class="p-act">
      <a class="btn" href="${{p.url}}" target="_blank" rel="nofollow sponsored noopener">Visit website ↗</a>
      <a class="btn-o" href="${{p.k}}.html">Read full review</a>
      <label class="cmpbox"><input type="checkbox" data-k="${{p.k}}" ${{chosen.has(p.k)?'checked':''}}>Compare</label>
    </div>
  </article>`;
}}
const MID = `<div class="mid-cta"><div><b>Not sure which one fits?</b><p>Answer 5 quick questions and we'll introduce 3 that fit your spa, free.</p></div><a class="btn btn-pink" href="index.html#match">Get matched free</a></div>`;
function renderList(){{
  const feats=[...document.querySelectorAll('input[name=feat]:checked')].map(i=>i.value);
  let list=P.filter(p=>feats.every(f=>p.feats[f]===1));
  for(const g of FILTERS){{
    if(g.type==='any'){{const v=[...document.querySelectorAll(`input[name=${{g.key}}]:checked`)].map(i=>i.value);if(v.length)list=list.filter(p=>v.some(x=>p.tags.includes(x)));}}
    else{{const v=document.querySelector(`input[name=${{g.key}}]:checked`).value;if(v==='pub')list=list.filter(p=>p.pub);else if(v!=='any')list=list.filter(p=>p.price<+v);}}
  }}
  const sort=document.getElementById('sort').value;
  list.sort((a,b)=>sort==='score'?b.score-a.score:sort==='price'?a.price-b.price:a.rank-b.rank);
  document.getElementById('count').innerHTML=`Showing <b>${{list.length}}</b> of ${{P.length}} {cfg['noun']}`;
  let html=list.map(card);
  if(html.length>2) html.splice(3,0,MID); else html.push(MID);
  document.getElementById('prods').innerHTML = list.length ? html.join('') : `<div class="empty">Nothing matches all of those filters. Try removing one.</div>${{MID}}`;
  document.querySelectorAll('.cmpbox input').forEach(i=>i.onchange=()=>{{i.checked?chosen.add(i.dataset.k):chosen.delete(i.dataset.k);renderTray();renderTable();}});
}}
function renderTray(){{
  const t=document.getElementById('tray');
  t.classList.toggle('show',chosen.size>0);
  document.getElementById('trayStack').innerHTML=[...chosen].map(lg).join('');
  document.getElementById('trayTxt').textContent=`${{chosen.size}} selected`;
}}
document.querySelectorAll('#filters input, #sort').forEach(i=>i.onchange=renderList);
document.getElementById('fclear').onclick=()=>{{document.querySelectorAll('#filters input[type=checkbox]').forEach(i=>i.checked=false);document.querySelectorAll('#filters input[value=any]').forEach(i=>i.checked=true);renderList();}};
document.getElementById('mfilter').onclick=()=>document.getElementById('filters').classList.toggle('open');

function renderTable(){{
  const cols = chosen.size>1 ? P.filter(p=>chosen.has(p.k)) : P;
  const rows=[["Editor score",p=>`<b>${{p.score.toFixed(1)}}</b>`],[PL,p=>p.priceTxt],...TFACTS.map(f=>[f,p=>p.facts[f]]),...[...FEATS,...TEXTRA].map(f=>[f,p=>p.cells[f]])];
  document.getElementById('tbl').innerHTML=`<thead><tr><th></th>${{cols.map(p=>`<th>${{lg(p.k)}}<b>${{L[p.k].n}}</b></th>`).join('')}}</tr></thead><tbody>${{rows.map(([n,f,raw])=>`<tr><th>${{n}}</th>${{cols.map(p=>{{const v=f(p);return Array.isArray(v)?`<td class="${{v[0]}}">${{v[1]}}</td>`:`<td>${{v}}</td>`;}}).join('')}}</tr>`).join('')}}</tbody>`;
}}
renderList();
renderTable();
</script>
</body>
</html>
'''


if __name__ == '__main__':
    sw = SRC.replace('{{HEADER}}', HEADER.rstrip('\n')).replace('{{FOOTER}}', FOOTER.rstrip('\n'))
    sw = re.sub(r'<div class="subcats">.*?</div>', subcats('software.html'), sw, flags=re.S)
    open('software.html', 'w').write(sw)
    print('built software')
    for f in sorted(glob.glob('data/cat-*.json')):
        cfg = json.load(open(f))
        open(cfg['out'], 'w').write(build(cfg))
        print('built', cfg['out'])
