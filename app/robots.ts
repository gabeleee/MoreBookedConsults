import type { MetadataRoute } from "next";
import { SITE } from "@/lib/site";

export default function robots(): MetadataRoute.Robots {
  return {
    // /guide/pages/ holds the raw files behind the buyer's guide URLs (served via rewrites); crawl the clean URLs only.
    rules: { userAgent: "*", allow: "/", disallow: "/guide/pages/" },
    sitemap: `${SITE.url}/sitemap.xml`,
    host: SITE.url,
  };
}
