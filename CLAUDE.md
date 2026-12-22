# CLAUDE.md — MoreBookedConsults.com

## READ FIRST: the site is now a med spa buyer's guide (2026-12-07)
Gabe retired the agency (12-04/05). The homepage and the guide pages are a buyer's guide for med spa OWNERS: software, EMR, patient financing, marketing agencies and SEO companies, with a free "get matched with 3" form. Vendors will pay per matched owner and for labeled Featured spots; affiliate links where programs exist.
- Guide pages are static HTML generated in `~/mbc-planning/guide-v4` (backup of scripts + data in `guide-src/`, see its README), exported by `export_live.py` to `public/guide/pages/` and served at clean URLs through `beforeFiles` rewrites in `next.config.ts` from `lib/guide-routes.json` ("/" included, so `app/page.tsx` is no longer the homepage). The sitemap adds those URLs; robots blocks the raw `/guide/pages/`.
- Edit guide content in the working copy and re-export; never hand-edit `public/guide/pages/`.
- The match form posts to `/api/audit/` with `source: "guide-match: ..."`, so leads arrive at hello@ like audit leads.
- Never add copy that sells More Booked Consults as an agency. Old agency pages are being rewritten or redirected. Its old plans, prices and page specs are in `docs/agency-archive.md`, as history only.
- Guide copy rules: no fake proof (scores, ratings, pros/cons are labeled Sample), never claim we tested a product, every vendor fact comes from the vendor's site with the check date.

Editor: Gabe Meierotto (solo), former Director of CRO at LaserAway (2018–2023). Never imply a team.

## Hard copy rules (never violate)
- LaserAway results (3% → 11% sitewide conversion, 210x ROI, 2,600+ variations tested, 200% avg lift on core pages, 11x testing velocity) are attributed to Gabe PERSONALLY in his former role — never to this company. The mockup copy does this correctly; preserve it.
- Never promise or guarantee results.
- No fake proof: no partner logos we don't have, no testimonials until real ones exist, and every made-up number on a visual is labeled Sample or Illustrative.
- Aesthetic industry only. Never broaden copy to dentists, chiro, or general healthcare.
- Tone: direct, numbers-driven, zero agency fluff, written for practice owners (never patients).
- Canonical brand string everywhere (schema, footer, bylines): "More Booked Consults" (never MBC or MoreBookedConsults in prose).
- No em dashes (—) anywhere in copy. Use commas, colons, parentheses, or separate sentences instead. En dashes in number ranges (2018–2023, 40–60%) are fine; the arrow → in "3% → 11%" is fine.
- One sentence per paragraph in body prose. Put a blank line (paragraph break) after each sentence so text never becomes a wall — this reads far better on mobile. Bullet lists, headings, short callouts, at-a-glance bullets, and FAQ answers are exempt (already broken up). Article depth: hubs/money pages/cluster heads ~1,300–1,500 substantive words is the practical bar (not thin); the topical map's higher targets are aspirational.

## Design system (match mockup exactly)
- Colors (Berry → Orchid, 2026-11-03; replaced violet → blue so we don't look like Forever Booked): paper #F8F8FD, lilac #FAEAEE, mist #F5EAF5, line #EED7DD, ink #391A29, soft #8A6070, violet (berry) #C32E84, violet-deep #A91573, blue (orchid) #BF69D2, deep #2F1220. The variable names stayed (`--violet`, `--blue`) so nothing else had to change. Gradients run berry → orchid.
- Fonts: Satoshi 700 (self-hosted `/public/fonts/`, -0.025em, `--display` in globals.css) for ALL headlines and big numbers sitewide since 2026-11-03; DM Serif Display only for the wordmark (`--serif`); Instrument Sans (body, incl. 700 for the wordmark "Consults"), Spline Sans Mono (eyebrows/labels/chart axes). The homepage, /demo/ and /about/ use Satoshi 700 (`/public/fonts/`, -0.025em) with every word capitalized for headlines; no eyebrow above the hero.
- Wordmark: one word, no spaces — "MoreBooked" (DM Serif Display) + "Consults" (Instrument Sans bold, .92em, violet). This supersedes the v18 mockup's Great Vibes script wordmark.
- Logomark: three ascending petals (blush → orchid → berry-orchid gradient; exact colors in components/Logo.tsx). Petal SVG path: `M0,-46 C22,-32 24,-4 0,12 C-24,-4 -22,-32 0,-46 Z`. Same shape reused for all background decoration.
- Dark (--deep) sections use the animated prism light (`components/PrismBackground.tsx`, WebGL, added 2026-10-06 at Gabe's request): the homepage proof section and the sitewide footer. The homepage hero is LIGHT (`tone="light"` prism, fixed header over it). Each instance gets its own `tilt`/`phase`/`gain` so they don't look copied; mark text it should dim behind with `data-prism-calm="<0-1>"` (max 3 per instance). Never reuse it as a CTA treatment. Light top sections use `tone="light"` (transparent canvas, white cores + pastel fringes, bottom fade): every page-top hero (`.article-hero` on money pages + blog posts, `.page-hero` on blog index + pricing, `.page-intro` on tools + offer builder, ad checker, results). New page templates get it too; mid-page light sections keep the petals. The form-first landing pages (/free-audit/, /get-leads/, /convert-more/, /rank-higher/) and client /audits/ pages deliberately have none.
- Petal background motion on light sections (all disabled under prefers-reduced-motion), two independent layers:
  1. Small petals: CSS drift animation (vertical + slight rotation).
  2. Oversized petal trios (7 sections): sway animation on the SVG element + scroll parallax on a wrapper div. Keep as two separate elements so transforms don't conflict.
- Charts: hand-built inline SVGs (mono uppercase title, metric range, timeframe caption, ▲ delta badge, gridlines, endpoint labels). Main chart: 3% → 11% conversion line, LaserAway 2018–2023.
- No bottom sticky CTA on mobile (removed 2026-11-03): the sticky header already keeps the free-website CTA on screen.

## No calls, demos or audits (2026-12-01, Gabe)
Never add a Cal.com link, "book a call", "free demo", "free audit" or kickoff call back to the site. The old demo and audit URLs 308 in `next.config.ts`.

## Site architecture (must not conflict with the SEO topical map)
- Root-level money pages; `/blog/` is flat (no nested folders) for all informational content; cluster hierarchy is expressed via internal links, not URL folders.
- Two hubs: `/medspa-marketing/` and `/plastic-surgeon-marketing/`. No umbrella hub at launch — homepage + About own the umbrella entity "aesthetic practice marketing."
- The guide header and footer come from `lib/guide-chrome.json` (`components/guide/GuideChrome.tsx`).
- Slugs use `medspa` (one URL per concept). ~115 pages planned; the Next.js routing must make root-level slugs and flat `/blog/{slug}/` trivial to add.
- Title pattern sitewide: `{Query-matched title} | More Booked Consults`.
- Schema: Organization (description, founder → Gabe Person entity, knowsAbout, sameAs → LinkedIn + AestheticHires); breadcrumbs on every blog node.

## Build conventions
- Port the mockup's vanilla CSS as-is (CSS Modules or global stylesheet). Do NOT rewrite in Tailwind.
- Hosting: Gabe's own server pipeline1 (66.45.246.46), site name `mbc`, since 2026-10-06. Not Vercel. Caddy serves morebookedconsults.com (www 308s to the apex). A systemd timer (`site-deploy@mbc.timer`, user `sites`) polls origin/main every 5 minutes, runs `npm run build` in the idle slot, health-checks it and swaps. A merge to main is live in about 6 minutes; there is no `[deploy-now]` and no scheduled deploy. A failed build leaves the live site untouched. After each deploy `scripts/indexnow.mjs` runs as the post-deploy hook and pings changed pages.
- `.github/workflows/deploy-content.yml` is disabled (kept only for a Vercel failover). Don't re-enable or dispatch it.
- Env vars live in `/srv/sites/mbc/site.env` on the server (owner `sites`, mode 600; sourced at build and start), not in Vercel. `/root/site-env/mbc.env` is an older root copy the deploy does NOT read. `NEXT_PUBLIC_*` vars are baked in at build, so after changing one run `sudo -u sites XDG_RUNTIME_DIR=/run/user/$(id -u sites) site-deploy mbc --force` as root on the server.
- Email on site: hello@morebookedconsults.com — live, forwards to Gabe's personal inbox for now. Audit submissions email here via `/api/audit` (Resend: set `RESEND_API_KEY` + `AUDIT_FROM_EMAIL` in the server env file; optional `CRM_WEBHOOK_URL`). Without those env vars the API logs instead of sending. See `.env.example`.

## Visual kit (use on every new article and money page)
Text-heavy pages underperform; every NEW page ships with 2–3 visuals where they fit (Gabe, 2026-09-25). Components live in `components/mdx/Visuals.tsx` (CSS: the "visual kit" block at the end of `app/globals.css`, all classes `vk-`), registered in `components/mdx/MdxComponents.tsx`. Reference pages: `content/money/laser-clinic-seo.mdx`, `content/money/plastic-surgery-marketing-consultant.mdx`, `content/blog/how-to-grow-a-plastic-surgery-practice.mdx`.
- String props + MDX children only (next-mdx-remote blocks JS expressions, so no `{[...]}`); blank lines around markdown inside a component.
- Pick by content shape: 3–6 parallel items → `<Cards>`/`<Card icon title>` (4 = 2×2, avoid 5); a sequence → `<Steps>`/`<Step title>`; X vs Y → `<Compare>`/`<Side title tone="yes|no|neutral">`; a to-do list → `<Checklist>` around a markdown list; a funnel → `<Funnel>`/`<Stage label value width>`; a formula → `<Equation result>`/`<Term label note>`; worked-example numbers → `<Bars>`/`<Bar label value display highlight>`; options by two qualities → `<Matrix xLow xHigh yLow yHigh best>`/`<Dot x y label>`; seasonality → `<Season work build peak>`; local-SEO pages → `<LocalPack query you category>` (category is the grey line under the "you" listing; defaults to "Laser clinic", so set it, e.g. `category="Med spa"`; `categoryA`/`categoryB` relabel the two competitor listings, default "Med spa"/"Laser center").
- Icons: pin star page link chart calendar search shield clock zap target funnel check x sun.
- Visuals never add claims: chart numbers must be in the page or simple arithmetic on them, and examples are captioned "Illustrative". No invented benchmarks or client results.
- Animations are scroll-triggered by `Reveal.tsx`; the server renders the final state, and reduced motion is respected. New components: append with the `vk-` prefix; don't restyle existing ones.
- Verify visually at 1100px and 390px. Screenshots ONLY via Playwright's `chrome-headless-shell` with `--use-mock-keychain` (other Chrome binaries pop keychain dialogs and hang); to see lower on a page, frame it in an offset iframe.

## Workflow rules for every Claude Code session
- Work on feature branches, never directly on main.
- Use plan mode for big changes; the user approves the approach first.
- After scaffolding or dependency changes: run the dev server and fix all errors before finishing.
- When guiding the user through terminal steps: ONE instruction at a time. Never dump multi-step command walls.
- Before merging visual work: preview it on localhost (`npx next build && npx next start`, not `next dev`) and let Gabe sign off.
