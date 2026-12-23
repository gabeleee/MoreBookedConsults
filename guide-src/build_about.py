#!/usr/bin/env python3
"""Build about.html (About, How we review, How we make money, For vendors, Contact).
Usage: python3 build_about.py
Styles: site.css + review.css (.blk cards). Header/footer from _header.html/_footer.html.
"""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from build_reviews import HEADER, FOOTER

MAIL = 'hello@morebookedconsults.com'


def ps(*lines):
    return ''.join(f'<p>{x}</p>' for x in lines)


def ul(*items):
    return '<ul class="ab-list">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'


SECTIONS = [
    ('about', 'Who we are', ps(
        'More Booked Consults is a free buyer\'s guide for med spa owners.',
        'We review the booking software, EMRs, patient financing, marketing agencies and partners that owners hire, and we introduce owners to options that fit when they ask.',
        'The guide is run by Gabe Meierotto, former Director of CRO at LaserAway.',
    )),
    ('how-we-review', 'How we review', ps(
        'Every product or agency in a category gets the same checklist.',
        'Each list page shows what we check, and we mark anything a company does not publish.',
    ) + ul(
        'We build reviews from public sources: vendor websites, pricing pages, help docs, contracts and terms, and public owner reviews.',
        'We note when we checked each fact, because prices and plans change often.',
        'We have not tested these products hands-on, and we never say we have.',
        'Claims an agency makes about its own results are labeled as their claims, not facts we verified.',
        'We do not publish scores yet, because we want owner reviews behind them first.',
        'We only publish owner reviews from verified med spa owners and managers.',
    )),
    ('money', 'How we make money', ps(
        'The guide is free for med spa owners, and it always will be.',
        'We may earn a fee when you visit a vendor through our links or when you ask us for an intro.',
        'Vendors can also pay for a Featured spot, and Featured spots are always labeled.',
        'Paying never changes a review or where a company appears.',
    )),
    ('vendors', 'For vendors', ps(
        'Getting listed is free if you serve med spas or aesthetic practices.',
        f'If a fact about you is wrong or out of date, email <a href="mailto:{MAIL}?subject=Fact%20fix">{MAIL}</a> with a link to the source and we\'ll fix it.',
        'You can also ask about paid intros or a labeled Featured spot.',
        'Neither one changes your review.',
    )),
    ('contact', 'Contact', ps(
        f'Email <a href="mailto:{MAIL}">{MAIL}</a> and we\'ll reply within one business day.',
        'Med spa owners looking for software, an agency or a partner can <a href="index.html#match">get matched free</a> instead.',
    )),
]

STYLE = '''<style>
.ab-hero{padding:34px 0 10px}
.ab-hero h1{font-size:clamp(34px,4.4vw,52px);line-height:1.05}
.ab-hero p{font-size:18px;color:var(--soft);margin-top:12px;max-width:640px}
.ab-wrap{max-width:820px;padding-bottom:60px}
.ab-wrap .blk p{font-size:16.5px;margin-top:12px}
.ab-wrap .blk p:first-of-type{margin-top:10px}
.ab-wrap .blk a{color:var(--accent);font-weight:600}
.ab-list{margin:14px 0 0 20px;display:flex;flex-direction:column;gap:8px;font-size:16px}
.ab-list li::marker{color:var(--accent)}
.ab-toc{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 26px}
.ab-toc a{font-size:14px;font-weight:600;background:var(--card);border-radius:999px;padding:7px 14px}
.ab-toc a:hover{color:var(--accent)}
</style>
'''


PRICING = [
    ('owners', 'For med spa owners: free', ps(
        'Reading the reviews, lists and comparisons is free.',
        'Getting matched with 3 options is free too, and there is no account to create.',
        'You never pay us anything, and you are never charged for an intro.',
    )),
    ('vendors', 'For software companies, agencies and partners', ul(
        '<b>Listing:</b> free if you serve med spas or aesthetic practices.',
        '<b>Intros:</b> you can pay to be introduced to owners who ask for help in your category.',
        '<b>Featured spot:</b> a paid spot on a list page, always labeled Featured.',
    ) + ps(
        'Paying never changes a review or where a company appears.',
        f'Email <a href="mailto:{MAIL}?subject=Vendor%20pricing">{MAIL}</a> for current intro and Featured pricing.',
    )),
    ('agency', 'Looking for the old More Booked Consults plans?', ps(
        'More Booked Consults used to be a marketing agency for med spas, and it no longer sells agency services.',
        f'If you are a current client, email <a href="mailto:{MAIL}">{MAIL}</a> and we\'ll help.',
        'If you need an agency now, see <a href="agencies.html">the best med spa marketing agencies</a> or <a href="index.html#match">get matched free</a>.',
    )),
]


def build(fname, sections, title, desc, h1, sub, crumb):
    toc = ''.join(f'<a href="#{i}">{t}</a>' for i, t, _ in sections)
    blocks = ''.join(f'<section class="blk" id="{i}"><h2>{t}</h2>{body}</section>' for i, t, body in sections)
    header = HEADER.replace(' style="color:var(--accent)"', '')
    page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Young+Serif&family=DM+Serif+Display&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
<link rel="stylesheet" href="review.css">
{STYLE}<link rel="stylesheet" href="theme-v5.css">
</head>
<body>
{header}
<main>
  <div class="wrap crumbs"><a href="index.html">Home</a><span>›</span>{crumb}</div>
  <div class="pp ab-band"><div class="wrap"><div class="ab-hero">
      <h1>{h1}</h1>
      <p>{sub}</p>
      <nav class="ab-toc">{toc}</nav>
    </div></div></div>
  <div class="wrap ab-wrap">
    {blocks}
  </div>
</main>
{FOOTER}
</body>
</html>
'''
    open(fname, 'w').write(page)
    print('wrote', fname)


build('about.html', SECTIONS, 'About the guide', "Who runs the More Booked Consults med spa buyer's guide, how we review software and agencies, how we make money, and how vendors can get listed.", 'About the guide', 'Free, honest reviews of what med spa owners hire, and how we keep them honest.', 'About')
build('pricing.html', PRICING, 'Pricing', 'More Booked Consults is free for med spa owners. Vendors can get listed free, or pay for intros and labeled Featured spots that never change a review.', 'Pricing', 'Free for med spa owners, always.', 'Pricing')
