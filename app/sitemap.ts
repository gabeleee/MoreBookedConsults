import type { MetadataRoute } from "next";
import { SITE } from "@/lib/site";
import { getPublishedBlogPosts, getPublishedMoneyPages } from "@/lib/content";
import guideRoutes from "@/lib/guide-routes.json";

// Fixed routes that aren't content-driven.
const STATIC_ROUTES = ["/", "/free-website/", "/results/", "/pricing/", "/blog/", "/medspa-ad-checker/", "/medspa-offer-builder/", "/tools/", "/booking-systems/", "/sienna-ai/", "/rave-loop/", "/consult-magnet/", "/lift-lab/", "/spotlight-ads/", "/local-seo/", "/about/"];

export default function sitemap(): MetadataRoute.Sitemap {
  const staticEntries = STATIC_ROUTES.map((path) => ({
    url: SITE.url + path,
    changeFrequency: "weekly" as const,
    priority: path === "/" ? 1 : 0.8,
  }));

  const moneyEntries = getPublishedMoneyPages().map((p) => ({
    url: `${SITE.url}/${p.slug}/`,
    changeFrequency: "weekly" as const,
    priority: 0.8,
  }));

  const blogEntries = getPublishedBlogPosts().map((p) => ({
    url: `${SITE.url}/blog/${p.slug}/`,
    changeFrequency: "monthly" as const,
    priority: 0.6,
    ...(p.frontmatter.date ? { lastModified: p.frontmatter.date } : {}),
  }));

  // Buyer's guide pages (static, served via rewrites in next.config.ts).
  const guideEntries = guideRoutes
    .filter((r) => r.url !== "/")
    .map((r) => ({ url: SITE.url + r.url, changeFrequency: "weekly" as const, priority: 0.9 }));

  return [...staticEntries, ...guideEntries, ...moneyEntries, ...blogEntries];
}
