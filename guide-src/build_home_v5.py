"""Homepage v5 preview -> index-v5.html (NOT exported live). Facts come from data/*.json; no editor scores shown."""
import json, re, html
src = open('_home_src.html').read()  # the pre-v5 homepage: head, header, footer and match form are reused from it
D = lambda k: json.load(open(f'data/{k}.json'))
between = lambda a, b: src[src.index(a):src.index(b)]
header = between('<div class="note">', '<!-- HERO -->')
footer = src[src.index('<footer class="foot">'):src.index('</footer>')+9].replace('Paying never changes a score.', 'Paying never changes a review or a ranking.').replace('index.html#', '#')
widget = between('// match widget', '// software tabs').replace('100% free for owners. Takes about a minute.', 'Free, about a minute. Only the 3 we pick get your details.')
URLS = json.loads(re.search(r'const URLS = (\{.*?\});', src).group(1))
LOGO = {m[0]: (m[1], m[2], bool(m[3])) for m in re.findall(r'"?([\w-]+)"?:\{n:"([^"]+)",f:"([^"]+)"(,full:1)?\}', src)}
key = lambda k: 'aesthetic' if k == 'aesthetic-record' else k
def lg(k):
    n, f, full = LOGO[key(k)]
    return f'<span class="lg{" full" if full else ""}"><img src="logos/{f}" alt="" width="50" height="50" loading="lazy"></span>'
name = lambda k: LOGO[key(k)][0]
url = lambda k: html.escape(URLS.get(k) or URLS[key(k)])
chk = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
visit = lambda k, c: f'<a class="{c}" href="{url(k)}" target="_blank" rel="nofollow sponsored noopener">Visit {name(k)} <span aria-hidden="true">↗</span></a>'
strip = ''.join(f'<a href="{k}.html">{lg(k)}{name(k)}</a>' for k in ['boulevard','mangomint','glossgenius','zenoti','vagaro','aesthetic-record','cherry'])

# (slug, best for, big value, small note)
TABS = [
 ('Booking software', 'software.html', 'See all booking software',
  ('boulevard', 'spas with 5+ providers', '$143', '/mo to start, for 1 location', 'Boulevard handles memberships, packages, charting and ePrescribe in one system.', ['Memberships and auto-billing', 'Packages and banked credits', 'Deposits and no-show fees'], 'img/home/boulevard-calendar.webp', 'Boulevard calendar', 'bleed', 848, 706),
  [('mangomint', 'small, growing teams', '$120', '/mo + $10 per user'), ('glossgenius', 'solo injectors and new spas', '$148', '/mo med spa plan, basic from $24'),
   ('vagaro', 'budget-minded small spas', '$30', '/mo after intro price'), ('zenoti', '3 or more locations', 'Quote', 'prices not published')]),
 ('EMR and charting', 'emr.html', 'See all EMR and charting software',
  ('aesthetic-record', 'injector-led spas', '$15', '/user/mo to start', 'Aesthetic Record builds its charting around how injectors actually work.', ['Injection mapping on iPad and iPhone', 'Patient charts with photos', 'Calendar and payments'], 'img/aesthetic-record/shot-1.webp', 'Aesthetic Record injection mapping on an iPad', 'tablet', 1600, 2135),
  [('patientnow', 'surgical and multi-provider practices', 'Quote', 'prices not published'), ('symplast', 'plastic surgery plus med spa', 'Quote', 'prices not published'),
   ('aestheticspro', 'one system with a published price', '$160', '/mo for 2 users'), ('pabau', 'solo clinics that want consent and photos in one place', '$104', '/mo for a solo plan')]),
 ('Patient financing', 'financing.html', 'See all patient financing',
  ('cherry', 'easy payment plans', '$0', 'monthly fee', 'Cherry lets patients pick a payment plan at checkout, with approvals in the provider app.', ['Patients choose their own plan', 'Approvals in the provider app', 'No hard credit check to apply'], 'img/cherry/shot-1.webp', 'Choosing a Cherry payment plan', 'phone', 1242, 2208),
  [('carecredit', 'a name patients already know', '1.9%', 'merchant fee, as low as'), ('patientfi', 'approvals patients can reuse', 'None', 'monthly fee published'),
   ('alphaeon', 'an aesthetics credit card', '$0', 'sign-up fee, per Alphaeon'), ('sunbit', 'simple payment plans', 'Quote', 'fees not published')]),
]
panels = tabs = ''
for i, (t, page, more, f, rest) in enumerate(TABS):
    k, best, big, note, line, pts, shot, alt, kind, w, h = f
    tabs += f'<button role="tab" id="tab{i}" aria-controls="panel{i}" aria-selected="{"true" if i==0 else "false"}"{"" if i==0 else " tabindex=-1"}>{t}</button>'
    rows = ''.join(f'''<article class="pick">
        <div class="pick-id">{lg(a)}<div><h3>{name(a)}</h3><p>Best for {b}</p></div></div>
        <p class="pick-price"><b>{c}</b> <span>{d}</span></p>
        <p class="pick-links">{visit(a,"btn-o")}<a class="tlink" href="{a}.html" aria-label="Read our {name(a)} review">Read review</a></p>
      </article>''' for a, b, c, d in rest)
    panels += f'''<div role="tabpanel" id="panel{i}" aria-labelledby="tab{i}"{"" if i==0 else " hidden"}>
      <article class="feat">
        <div class="feat-copy">
          <p class="feat-best">Best for {best}</p>
          <div class="feat-id">{lg(k)}<h3>{name(k)}</h3></div>
          <p class="feat-line">{line}</p>
          <ul>{"".join(f"<li>{chk}{p}</li>" for p in pts)}</ul>
          <p class="feat-price"><b>{big}</b> <span>{note}</span></p>
          <div class="feat-act">{visit(k,"btn")}<a class="tlink" href="{k}.html" aria-label="Read our {name(k)} review">Read review</a></div>
        </div>
        <div class="feat-shot {kind}"><img src="{shot}" alt="{alt}" width="{w}" height="{h}" {"" if i==0 else 'loading="lazy"'}></div>
      </article>
      <div class="picks">{rows}</div>
      <p class="sec-more"><a class="tlink" href="{page}">{more}</a></p>
    </div>'''

# comparison: straight from each review's checked facts
C = ['boulevard', 'mangomint', 'glossgenius', 'zenoti']
fit = {k: {r[0]: r for r in D(k)['fit']} for k in C}
fit['boulevard']['Charting and SOAP notes'] = fit['boulevard']['Intake forms and charting']
fit['boulevard']['Memberships and packages'] = fit['boulevard']['Memberships and auto-billing']
facts = {k: dict(map(tuple, D(k)['facts'])) for k in C}
PR = {'boulevard': ('$143', 'a month, 1 location'), 'mangomint': ('$120', 'a month + $10 per user'), 'glossgenius': ('$148', 'a month for a med spa plan, billed yearly. Basic plans from $24'), 'zenoti': ('Quote', 'prices not published')}
def cell(k, row):
    r = fit[k][row]; t = r[2]
    if r[1] == 'yes':
        x = re.sub(r'^Yes,?\s*', '', t)
        return f'<td><span class="yes">{chk}<span>{(x[:1].upper()+x[1:]) if x else "Yes"}</span></span></td>'
    return f'<td class="ask">{t}</td>'
cmp_rows = '<tr class="price"><th scope="row">Starting price</th>' + ''.join(f'<td><b>{PR[k][0]}</b><span>{PR[k][1]}</span></td>' for k in C) + '</tr>'
cmp_rows += '<tr><th scope="row">Best for</th>' + ''.join(f'<td>{facts[k]["Best for"]}</td>' for k in C) + '</tr>'
cmp_rows += '<tr><th scope="row">Try before you buy</th>' + ''.join(f'<td>{facts[k]["Free trial"]}</td>' for k in C) + '</tr>'
for lab, row in [('Memberships', 'Memberships and packages'), ('Charting', 'Charting and SOAP notes'), ('Injection mapping', 'Injection mapping'), ('Before and after photos', 'Before and after photos'), ('ePrescribe', 'ePrescribe')]:
    cmp_rows += f'<tr><th scope="row">{lab}</th>' + ''.join(cell(k, row) for k in C) + '</tr>'
cmp_rows += '<tr class="go"><td></td>' + ''.join(f'<td>{visit(k,"btn-o")}<a class="tlink" href="{k}.html" aria-label="Read our {name(k)} review">Read review</a></td>' for k in C) + '</tr>'
cmp_head = ''.join(f'<th scope="col"><a href="{k}.html">{lg(k)}<span>{name(k)}</span></a></th>' for k in C)

AG = [('etna-interactive', 'Etna Interactive', 'A veteran full-service agency for aesthetic practices.', 'Quote', 'Not stated, deposit to start'),
      ('aesthera', 'Aesthera Marketing', 'Clear prices and clear ownership, from a brand new name.', '$1,500/mo', 'Month to month'),
      ('pronk', 'Pronk MedSpa Marketing', 'Published prices and short terms for med spas only.', '$997/mo', '3 to 6 months, then monthly')]
agencies = ''.join(f'''<article class="agc">
      <a class="agc-img" href="{s}-review.html" tabindex="-1" aria-hidden="true"><img src="img/agencies/{s}/home-d.webp" alt="" width="1200" height="750" loading="lazy"></a>
      <h3>{n}</h3><p>{d}</p>
      <dl><div><dt>Starts at</dt><dd>{p}</dd></div><div><dt>Contract</dt><dd>{c}</dd></div></dl>
      <div class="feat-act"><a class="btn-o" href="#match" data-need="Marketing agency" data-vendor="{n}">Request intro</a><a class="tlink" href="{s}-review.html" aria-label="Read our {n} review">Read review</a></div>
    </article>''' for s, n, d, p, c in AG)

PT = [('Medical directors and exams', 'Find a medical director', 'Medical director', 'med-spa-medical-director.html', 'Compare medical directors', [('moxie', 'Finds you a director from its physician network'), ('qualiphy', 'Good faith exams by video')]),
      ('Insurance', 'Get insurance options', 'Insurance', 'med-spa-insurance.html', 'Compare insurance', [('cmf', 'Malpractice coverage for owners and providers'), ('heffernan', 'A broker that compares several carriers')]),
      ('Consultants', 'Match me with a consultant', 'Consultant', 'best-med-spa-consultants.html', 'Compare consultants', [('acara', 'Startup planning, staffing and growth'), ('illumination', 'Business reviews, pricing and training')])]
partners = ''.join(f'''<div class="ptn"><h3>{t}</h3>
      {"".join(f'<a class="ptn-row" href="{pg}">{lg(k)}<span><b>{name(k)}</b><small>{d}</small></span></a>' for k, d in rows)}
      <div class="feat-act"><a class="btn-o" href="#match" data-need="{need}">{cta}</a><a class="tlink" href="{pg}">{cmpr}</a></div></div>''' for t, cta, need, pg, cmpr, rows in PT)

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Med Spa Buyer's Guide</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Young+Serif&family=DM+Serif+Display&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
<link rel="stylesheet" href="home-v5.css">
</head>
<body class="v5">
{header}
<main>
<section class="h5">
  <picture><source media="(max-width:820px)" srcset="img/home/room-m.webp"><img class="h5-bg" src="img/home/room.webp" alt="" width="2000" height="1125" fetchpriority="high"></picture>
  <div class="wrap h5-in">
    <div class="h5-copy">
      <h1>The right tools and teams for your med spa</h1>
      <p>Honest reviews of the software, agencies and partners med spa owners hire, plus free matching when you're not sure where to start.</p>
      <p class="h5-pick">Pick what you need and we'll send 3 matches.</p>
      <a class="h5-browse" href="#software">Browse the reviews</a>
    </div>
    <div class="match" id="match">
      <div class="m-top"><b>Get 3 vendor matches, free</b><span id="mStep">Step 1 of 5</span></div>
      <p class="m-lede">We email you options that fit your spa within 1 business day.</p>
      <div class="m-bar"><i id="mBar"></i></div>
      <div id="mBody"></div>
    </div>
  </div>
  <div class="h5-strip"><div class="wrap"><span>Reviewed in this guide</span>{strip}</div></div>
</section>

<section class="s5" id="software">
  <div class="wrap">
    <div class="s5-h"><h2>Med spa software worth a look</h2><div class="tabs5" role="tablist" aria-label="Software type">{tabs}</div></div>
    {panels}
  </div>
</section>

<section class="s5 blush" id="compare">
  <div class="wrap">
    <div class="s5-h"><h2>Compare booking software side by side</h2><p>Prices and features from each company's website, checked December 2026.</p></div>
    <p class="swipe" aria-hidden="true">Swipe to compare →</p><div class="tbl" tabindex="0" role="region" aria-label="Booking software comparison, scrolls sideways on small screens"><table><thead><tr><td></td>{cmp_head}</tr></thead><tbody>{cmp_rows}</tbody></table></div>
    <p class="sec-more"><a class="btn" href="#match" data-need="Booking software">Not sure? Get matched free</a><a class="tlink" href="compare.html">See all comparisons</a></p>
  </div>
</section>

<section class="s5" id="agencies">
  <div class="wrap">
    <div class="s5-h"><h2>Marketing agencies that know med spas</h2><p>Every agency here already works with aesthetic practices.</p></div>
    <div class="agcs">{agencies}</div>
    <p class="sec-more"><a class="tlink" href="agencies.html">See all marketing agencies</a><a class="tlink" href="best-med-spa-seo-companies.html">See SEO companies</a></p>
    <div class="band"><div><h3>Not sure which agency fits?</h3><p>Tell us your budget and goals, and we'll introduce 3 that do.</p></div><a class="btn btn-pink" href="#match" data-need="Marketing agency">Match me with agencies</a></div>
  </div>
</section>

<section class="s5 tight" id="partners">
  <div class="wrap">
    <div class="s5-h"><h2>Partners that keep your spa running</h2><p>Medical oversight, insurance and expert help, from companies that work with med spas.</p></div>
    <div class="ptns">{partners}</div>
  </div>
</section>

<section class="s5 blush" id="how">
  <div class="wrap how">
    <div><h2>How we review</h2><p class="how-l"><a class="tlink" href="about.html#how-we-review">Read our full review process</a></p></div>
    <div>
      <dl>
        <div><dt>We read the fine print</dt><dd>Reviews come from pricing pages, help docs, contracts and public owner reviews.</dd></div>
        <div><dt>We say what we don't know</dt><dd>We haven't tested these products hands-on, and we mark anything a company doesn't publish.</dd></div>
        <div><dt>Paying never changes a review</dt><dd>We may earn a fee from links and intros, and Featured spots are always labeled.</dd></div>
      </dl>
    </div>
  </div>
</section>

<section class="end">
  <picture><source media="(max-width:820px)" srcset="img/home/desk-m.webp"><img src="img/home/desk.webp" alt="" width="2000" height="1125" loading="lazy"></picture>
  <div class="wrap"><h2>Tell us what your spa needs</h2><p>Answer 5 quick questions and we'll email you 3 vendors that fit.</p><a class="btn btn-pink" href="#match">Get matched free</a><small>Free for owners. Only the 3 we pick get your details.</small></div>
</section>
</main>
{footer}
<script>
{widget}
// software tabs (all panels are in the HTML; this only switches them)
const tabsEl=[...document.querySelectorAll('.tabs5 [role=tab]')];
function pickTab(i,focus){{tabsEl.forEach((t,n)=>{{const on=n===i;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;document.getElementById('panel'+n).hidden=!on;}});if(focus)tabsEl[i].focus();}}
tabsEl.forEach((t,i)=>{{t.onclick=()=>pickTab(i);t.onkeydown=e=>{{const d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(d){{e.preventDefault();pickTab((i+d+tabsEl.length)%tabsEl.length,true);}}}};}});
// "Get matched" links scroll to the form; links that already say what the owner needs skip question 1
function goMatch(smooth){{const el=innerWidth>1050?document.querySelector('.h5'):document.getElementById('match');
  scrollTo({{top:Math.max(0,el.getBoundingClientRect().top+scrollY-document.querySelector('header').offsetHeight-(innerWidth>1050?0:12)),behavior:smooth&&!matchMedia('(prefers-reduced-motion:reduce)').matches?'smooth':'auto'}});}}
document.addEventListener('click',e=>{{const a=e.target.closest('a[href="#match"]');if(!a)return;e.preventDefault();
  if(a.dataset.need&&si<STEPS.length){{ans[0]=a.dataset.need+(a.dataset.vendor?' ('+a.dataset.vendor+')':'');if(si===0)si=1;renderMatch();}}
  goMatch(true);history.replaceState(null,'','#match');}});
const qp=new URLSearchParams(location.search),qNeed=qp.get('need'),qVendor=qp.get('vendor');
if(qNeed){{ans[0]=qNeed.slice(0,60)+(qVendor?' ('+qVendor.slice(0,80)+')':'');si=1;renderMatch();if(qVendor)document.querySelector('#match .m-title, #match b, #match h2').textContent='Request an intro to '+qVendor.slice(0,80);}}
if(location.hash==='#match')addEventListener('load',()=>goMatch(false));
</script>
</body>
</html>'''
assert not re.search(r'Editor score|class="sample"', page)
import re as _re
page = _re.sub(r'<header>.*?</header>', lambda m: _re.search(r'<header>.*?</header>', open('_header.html').read(), _re.S).group(0).replace(' style="color:var(--accent)"', '').replace('href="index.html#match"', 'href="#match"'), page, count=1, flags=_re.S)
open('index-v5.html', 'w').write(page)
open('index.html', 'w').write(page)
print(len(page))
