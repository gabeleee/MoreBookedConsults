import type { NextConfig } from "next";
import { liveGuideRoutes } from "./lib/guide-live";

const nextConfig: NextConfig = {
  // Every URL in the SEO topical map uses a trailing slash
  // (/medspa-marketing/, /blog/{slug}/, etc.).
  trailingSlash: true,
  // Page speed (2026-11-05): static media in public/ gets a 30-day browser
  // cache (it was 4 h). If you replace a file, give it a new name (the site
  // already does, e.g. v2 file names), or visitors may see the old one.
  async headers() {
    const long = [{ key: "Cache-Control", value: "public, max-age=2592000, stale-while-revalidate=86400" }];
    return [
      { source: "/fonts/:path*", headers: long },
      { source: "/video/:path*", headers: long },
      { source: "/logos/:path*", headers: long },
      { source: "/home/:path*", headers: long },
      { source: "/:file(.*\\.(?:jpg|jpeg|png|webp|avif|svg|gif))", headers: long },
    ];
  },
  // Buyer's guide (2026-12-07): static pages built in ~/mbc-planning/guide-v4 (export_live.py)
  // live in public/guide/pages/ and are served at clean URLs. beforeFiles so "/" beats app/page.tsx.
  async rewrites() {
    return {
      beforeFiles: liveGuideRoutes().map((r) => ({ source: r.url, destination: `/guide/pages/${r.file}` })),
      afterFiles: [],
      fallback: [],
    };
  },
  // Merged pages: the old URL passes its signals to the one page that should rank.
  async redirects() {
    return [
      // 2026-12-07: the old agency list (MBC ranked itself #1) became the guide's agencies list.
      { source: "/best-medspa-marketing-agencies/", destination: "/best-med-spa-marketing-agencies/", permanent: true },
      // 2026-12-07: the site is a buyer's guide, not an agency (Gabe). Old agency service pages with
      // no search history redirect to the closest guide page; pages that ever got clicks or real
      // impressions keep their URL and were rewritten instead. Query strings (utm_*) carry over.
      ...["/demo/", "/free-audit/", "/get-leads/", "/convert-more/", "/rank-higher/", "/booking-audit/", "/more-bookings/",
        "/free-website/", "/free-website/start/", "/consult-magnet/", "/sienna-ai/", "/lift-lab/", "/rave-loop/"].map((source) => ({
        source,
        destination: "/",
        permanent: true,
      })),
      ...([
        ["/booking-systems/", "/best-med-spa-software/"],
        ["/spotlight-ads/", "/best-med-spa-facebook-ads-agencies/"],
        ["/local-seo/", "/best-med-spa-seo-companies/"],
        ["/results/", "/about/#how-we-review"],
        ["/fact-sheet/", "/about/"],
        ["/medspa-facebook-ads/", "/best-med-spa-facebook-ads-agencies/"],
        ["/dermatology-marketing/", "/best-dermatology-marketing-agencies/"],
        ["/laser-clinic-seo/", "/laser-clinic-marketing/"],
        ["/botox-lead-generation/", "/medspa-lead-generation/"],
        ["/exclusive-medspa-leads/", "/medspa-lead-generation/"],
        ["/laser-hair-removal-leads/", "/medspa-lead-generation/"],
        ["/plastic-surgery-marketing-consultant/", "/plastic-surgery-marketing-agency/"],
        ["/plastic-surgery-marketing-cost/", "/medspa-marketing-cost/"],
        ["/more-booked-consults-vs-plastix-marketing/", "/plastix-marketing-review/"],
        ["/more-booked-consults-vs-growth99/", "/growth99-review/"],
      ] as const).map(([source, destination]) => ({ source, destination, permanent: true })),
      // 2026-11-30: the home-v3 preview became the homepage.
      { source: "/home-v3/", destination: "/", permanent: true },
      // 2026-11-18: the draft Full Book page was retired for the one plan.
      { source: "/full-book/", destination: "/pricing/", permanent: true }, // /pricing/ is the guide pricing page now
      // 2026-12-11: the thin old business-plan post folds into the new full guide, once the guide is live
      // (next.config is evaluated at build; pipeline1 rebuilds MBC nightly, so this switches on by itself).
      ...(new Intl.DateTimeFormat("en-CA", { timeZone: "America/Chicago" }).format(new Date()) >= "2026-12-11"
        ? [{ source: "/blog/medspa-business-plan-marketing/", destination: "/blog/med-spa-business-plan/", permanent: true }]
        : []),
      // 2026-12-07 (Gabe): the long Boulevard vs Zenoti post was merged into the comparison page (in-depth sections + FAQ).
      { source: "/blog/boulevard-vs-zenoti/", destination: "/boulevard-vs-zenoti/", permanent: true },
      {
        source: "/blog/plastic-surgery-lead-generation/",
        destination: "/plastic-surgery-lead-generation/",
        permanent: true,
      },
      {
        source: "/blog/plastic-surgery-lead-follow-up/",
        destination: "/blog/plastic-surgery-lead-management/",
        permanent: true,
      },
    ];
  },
};

export default nextConfig;
