#!/usr/bin/env python3
"""Export the built guide pages into the MBC Next.js repo as static pages with clean URLs.
Usage: python3 export_live.py /path/to/morebookedconsults-worktree
Writes:
  public/guide/pages/<file>.html  (links rewritten to clean URLs, assets to /guide/..., tracking + canonical added)
  public/guide/{site.css,review.css,...,logos/,img/,gabe.webp,track.js}
  lib/guide-routes.json           ([{"url": "/best-med-spa-software/", "file": "software.html"}, ...])
next.config.ts reads lib/guide-routes.json for beforeFiles rewrites; app/sitemap.ts adds the URLs.
"""
import json, os, re, shutil, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
REPO = os.path.abspath(sys.argv[1])
SITE = 'https://morebookedconsults.com'

D = json.load(open('data/agencies.json'))
COMPARE = json.load(open('data/compare.json'))['pairs']
SOFT = [os.path.basename(p)[:-5] for p in glob.glob('data/*.json')
        if not p.endswith('.research.json') and '"verdict"' in open(p).read() and '"pricing"' in open(p).read()
        and not os.path.basename(p).startswith(('agenc', 'cat-', 'compare', 'seo-', 'stats'))]

URL = {
    'index.html': '/',
    'software.html': '/best-med-spa-software/',
    'emr.html': '/best-med-spa-emr/',
    'financing.html': '/best-patient-financing-for-med-spas/',
    'agencies.html': '/best-med-spa-marketing-agencies/',
    'best-med-spa-seo-companies.html': '/best-med-spa-seo-companies/',
    'stats.html': '/med-spa-software-statistics/',
    'about.html': '/about/',
    'pricing.html': '/pricing/',
    'partners.html': '/partners/',
    'med-spa-medical-director.html': '/med-spa-medical-director/',
    'good-faith-exam-services.html': '/good-faith-exam-services/',
    'best-med-spa-consultants.html': '/best-med-spa-consultants/',
    'med-spa-insurance.html': '/med-spa-insurance/',
    'compare.html': '/compare/',
}
for s in SOFT:
    URL[f'{s}.html'] = f'/{s}-review/'
for a in D['agencies']:
    URL[f'{a["slug"]}-review.html'] = f'/{a["slug"]}-review/'
for p in COMPARE:
    URL[f'{p["a"]}-vs-{p["b"]}.html'] = f'/{p["a"]}-vs-{p["b"]}/'
# drip-scheduled static pages (data/schedule.json): exported only on/after their liveOn date
import datetime, zoneinfo
_today = datetime.datetime.now(zoneinfo.ZoneInfo('America/Chicago')).strftime('%Y-%m-%d')
for f, s in json.load(open('data/schedule.json')).items():
    if not f.startswith('_') and s['liveOn'] <= _today:
        URL[f] = s['url']
missing = [f for f in URL if not os.path.exists(f)]
assert not missing, missing

ASSETS = ['prism.js', 'guide.js', 'theme-v5.css', 'home-v5.css', 'site.css', 'review.css', 'list.css', 'compare.css', 'stats.css', 'agency-review.css', 'gabe.webp']
import hashlib
VER = {a: hashlib.md5(open(a, 'rb').read()).hexdigest()[:8] for a in ASSETS if a.endswith(('.css', '.js'))}
TRACK = '<script src="/guide/track.js" defer></script>'


def fix(html, file):
    # page links: foo.html, foo.html#x  (skip absolute URLs)
    def link(m):
        attr, target, frag = m.group(1), m.group(2), m.group(3) or ''
        if target in URL:
            return f'{attr}="{URL[target]}{frag}"'
        return m.group(0)
    html = re.sub(r'(href)="([a-z0-9][a-z0-9\-]*\.html)(#[^"]*)?"', link, html)
    # same links inside JS template strings / JS-built hrefs: `${k}.html`, `${p.k}.html`, "${RV(k)}"
    html = html.replace('href="${p.k}.html"', 'href="/${p.k}-review/"').replace('href="${k}-review.html"', 'href="/${k}-review/"')
    html = re.sub(r'href="\$\{([a-zA-Z_.]+)\}\.html"', r'href="/${\1}-review/"', html)
    # page filenames inside JS strings/arrays (e.g. homepage partner tabs ["med-spa-insurance.html", ...])
    html = re.sub(r'"([a-z0-9][a-z0-9\-]*\.html)(#[^"]*)?"', lambda m: f'"{URL[m.group(1)]}{m.group(2) or ""}"' if m.group(1) in URL else m.group(0), html)
    # homepage software cards build review links in JS: RV(k) -> clean review URL
    html = html.replace("const RV = k => (k==='aesthetic'?'aesthetic-record':k)+'.html';", "const RV = k => '/'+(k==='aesthetic'?'aesthetic-record':k)+'-review/';")
    # image paths inside the embedded product data (lead screenshot on the software lists)
    html = html.replace('"shot": "img/', '"shot": "/guide/img/')
    # assets
    for a in ASSETS:
        v = f'?v={VER[a]}' if a in VER else ''   # cache-bust css/js: browsers keep /guide/* for 4 hours
        html = html.replace(f'href="{a}"', f'href="/guide/{a}{v}"').replace(f'src="{a}"', f'src="/guide/{a}{v}"')
    html = re.sub(r'(srcset|src|href|data-src)="(logos|img)/', r'\1="/guide/\2/', html)
    html = html.replace('`logos/', '`/guide/logos/').replace("'logos/", "'/guide/logos/").replace('"logos/', '"/guide/logos/')
    html = html.replace('src="gabe.webp"', 'src="/guide/gabe.webp"')
    # head: canonical, title suffix, tracking
    url = SITE + URL[file]
    extra = f'<link rel="canonical" href="{url}">\n<link rel="icon" href="/icon.svg">\n<meta property="og:url" content="{url}">\n<meta property="og:site_name" content="More Booked Consults">\n{TRACK}\n'
    html = html.replace('</head>', extra + '</head>', 1)
    html = re.sub(r'<title>([^<|]+)</title>', lambda m: f'<title>{m.group(1).strip()} | More Booked Consults</title>', html, count=1)
    return html


TRACK_JS = """// Analytics for the static buyer's guide pages (same GA4 property + PostHog project as the Next.js pages).
(function(){
  var GA='G-FS79BPHH7X';
  var off=false;
  try{var q=new URLSearchParams(location.search).get('notrack');if(q==='1')localStorage.setItem('notrack','1');if(q==='0')localStorage.removeItem('notrack');off=localStorage.getItem('notrack')==='1';}catch(e){}
  window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments);};
  if(off){window['ga-disable-'+GA]=true;}
  gtag('js',new Date());gtag('config',GA);
  var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+GA;document.head.appendChild(s);
  if(off)return;
  !function(t,e){var o,n,p,r;e.__SV||(window.posthog=e,e._i=[],e.init=function(i,s,a){function g(t,e){var o=e.split(".");2==o.length&&(t=t[o[0]],e=o[1]),t[e]=function(){t.push([e].concat(Array.prototype.slice.call(arguments,0)))}}(p=t.createElement("script")).type="text/javascript",p.crossOrigin="anonymous",p.async=!0,p.src=s.api_host.replace(".i.posthog.com","-assets.i.posthog.com")+"/static/array.js",(r=t.getElementsByTagName("script")[0]).parentNode.insertBefore(p,r);var u=e;for(void 0!==a?u=e[a]=[]:a="posthog",u.people=u.people||[],u.toString=function(t){var e="posthog";return"posthog"!==a&&(e+="."+a),t||(e+=" (stub)"),e},u.people.toString=function(){return u.toString(1)+".people (stub)"},o="init capture register register_once unregister identify alias set_config reset opt_in_capturing opt_out_capturing has_opted_out_capturing get_distinct_id".split(" "),n=0;n<o.length;n++)g(u,o[n]);e._i.push([i,s,a])},e.__SV=1)}(document,window.posthog||[]);
  posthog.init('phc_yDq8ATrKZD7qEy4KEJ3KnJSfEa6pH2wRw5n4iAC8jvtH',{api_host:'https://us.i.posthog.com',person_profiles:'identified_only'});
  posthog.register({site:'mbc',section:'guide'});
})();
"""

out = os.path.join(REPO, 'public/guide')
pages = os.path.join(out, 'pages')
if os.path.exists(out):
    shutil.rmtree(out)
os.makedirs(pages)
for f in URL:
    open(os.path.join(pages, f), 'w').write(fix(open(f).read(), f))
for a in ASSETS:
    shutil.copy(a, out)
shutil.copytree('logos', os.path.join(out, 'logos'), ignore=shutil.ignore_patterns('raw', '*.html'))
shutil.copytree('img', os.path.join(out, 'img'), ignore=shutil.ignore_patterns('raw', '*.png', '*.jpg', '*.jpeg'))
open(os.path.join(out, 'track.js'), 'w').write(TRACK_JS)
routes = [{'url': u, 'file': f} for f, u in URL.items()]

# Scheduled static pages (data/schedule.json): pre-export dated variants so they release with no session open.
# For each future release date d: rebuild the partner pages as they will look on d (AS_OF=d), export them as
# <name>@<d>.html, and add routes {url, file, from: d}. next.config.ts + app/sitemap.ts pick, per URL, the
# newest entry whose `from` is on/before today (Chicago); pipeline1 rebuilds MBC nightly, so links and new
# pages switch on by themselves.
import subprocess
SCHED_ALL = {f: s for f, s in json.load(open('data/schedule.json')).items() if not f.startswith('_')}
future = sorted({s['liveOn'] for s in SCHED_ALL.values() if s['liveOn'] > _today})
variant_files = []
for d in future:
    built = subprocess.run(['python3', 'build_partners.py'], env=dict(os.environ, AS_OF=d), capture_output=True, text=True, check=True).stdout
    files = [l.split()[1] for l in built.splitlines() if l.startswith('built ')]
    url_d = dict(URL)
    url_d.update({f: s['url'] for f, s in SCHED_ALL.items() if s['liveOn'] <= d})
    saved = dict(URL); URL.clear(); URL.update(url_d)
    for f in files:
        name = f[:-5] + '@' + d + '.html'
        open(os.path.join(pages, name), 'w').write(fix(open(f).read(), f))
        routes.append({'url': url_d[f], 'file': name, 'from': d})
        variant_files.append(name)
    URL.clear(); URL.update(saved)
if future:
    subprocess.run(['python3', 'build_partners.py'], capture_output=True, check=True)   # restore today's build
json.dump(routes, open(os.path.join(REPO, 'lib/guide-routes.json'), 'w'), indent=1)

# shared chrome for the Next.js pages (blog, old money pages, tools): same note bar, header and footer as the guide
ab = open(os.path.join(pages, 'about.html')).read()
note = re.search(r'<div class="note">.*?</div>', ab, re.S).group(0)
head = re.search(r'<header>.*?</header>', ab, re.S).group(0)
foot = re.search(r'<footer class="foot">.*?</footer>', ab, re.S).group(0)  # (prism script sits after </footer>, so it is not copied)
head = head.replace(' style="color:var(--accent)"', '')
json.dump({'note': note, 'header': head, 'footer': foot}, open(os.path.join(REPO, 'lib/guide-chrome.json'), 'w'))
# sanity: any leftover local .html links or relative assets?
left = set()
for f in list(URL) + variant_files:
    t = open(os.path.join(pages, f)).read()
    left |= set(re.findall(r'href="([a-z0-9][a-z0-9\-]*\.html[^"]*)"', t))
    left |= set(re.findall(r'(?:srcset|src|href)="((?:logos|img)/[^"]*)"', t))
print(f'exported {len(URL)} pages + {len(variant_files)} scheduled variants to {pages}; leftover relative refs: {sorted(left)[:10]}')
assert not left, f'pages link to files that are not exported (preview build? unreleased page?): {sorted(left)[:10]}'
