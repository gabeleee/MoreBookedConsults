# Buyer's guide source

The med spa buyer's guide (homepage, category lists, software and agency reviews, X vs Y pages, SEO list, stats) is generated as static HTML from this folder and served by Next.js at clean URLs.

Working copy: `~/mbc-planning/guide-v4` (has images and logos; this folder is a backup of the scripts, data and hand-written pages).

Build order (run inside the working copy):
1. `python3 build_reviews.py` (software reviews from `data/<slug>.json`)
2. `python3 build_compare.py` (X vs Y pages from `data/compare.json`)
3. `python3 build_category.py` (software, EMR, financing lists)
4. `python3 build_agencies.py` and `python3 build_agency_reviews.py` (agencies list and reviews from `data/agencies.json` + `data/agency-*.research.json`)
5. `python3 build_seo.py` (SEO list from `data/seo-list.json` + `data/seo-facts-*.json`)
6. `python3 build_about.py` (about page: who we are, how we review, how we make money, vendors, contact)
6b. `python3 build_partners.py` (partner lists + hub from `data/partner-*.json`)
6c. `python3 build_stats.py` (stats page; reads ~/mbc-bench, ~/mbc-census, ~/ads-intel)
7. `python3 export_live.py <repo>` (also pre-exports dated variants for pages in data/schedule.json; lib/guide-live.ts serves the right one each night)
7a. old: `python3 export_live.py <repo>` writes `public/guide/` and `lib/guide-routes.json` in this repo.

`index.html` (homepage) is built by `build_home_v5.py` from `_home_src.html` plus `data/`. `theme-v5.css` and `guide.js` load on every other guide page. The guide shows no scores.
