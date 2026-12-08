import guideRoutes from "./guide-routes.json";

// Guide routes can have dated variants (export_live.py + guide-src/data/schedule.json): several entries for one URL,
// each with an optional `from` date (YYYY-MM-DD, Chicago). Per URL, serve the newest entry whose `from` is on or
// before today; a URL whose entries are all in the future isn't served (404) or listed in the sitemap.
// next.config.ts and app/sitemap.ts run at build time, and pipeline1 rebuilds MBC nightly, so releases switch on
// by themselves.
type GuideRoute = { url: string; file: string; from?: string };

export function liveGuideRoutes(today = new Intl.DateTimeFormat("en-CA", { timeZone: "America/Chicago" }).format(new Date())): GuideRoute[] {
  const best = new Map<string, GuideRoute>();
  for (const r of guideRoutes as GuideRoute[]) {
    const from = r.from ?? "";
    if (from > today) continue;
    const cur = best.get(r.url);
    if (!cur || from > (cur.from ?? "")) best.set(r.url, r);
  }
  return [...best.values()];
}
