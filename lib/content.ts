import fs from "fs";
import path from "path";
import matter from "gray-matter";

// File-backed content system for the topical-map cluster. MDX articles live in
// content/blog/ (flat /blog/{slug}/ nodes) and content/money/ (root-level money
// pages). Frontmatter carries the SEO metadata + draft/published gate.

const ROOT = process.cwd();
const BLOG_DIR = path.join(ROOT, "content", "blog");
const MONEY_DIR = path.join(ROOT, "content", "money");

export type ContentStatus = "draft" | "published";
export type Hub = "medspa" | "ps" | "both" | "none";

export type Frontmatter = {
  title: string; // meta <title> lead ("| More Booked Consults" appended by the template)
  description: string;
  cluster?: string; // e.g. "B", "PS-B", "G-tier1", "core"
  hub?: Hub;
  primaryQuery?: string;
  queries?: string[];
  status: ContentStatus;
  date?: string; // ISO, for blog nodes
  publishOn?: string; // YYYY-MM-DD (Chicago): hidden until this day, see isPublished
  needsResearch?: boolean;
  // money-page hero (the template renders these above the MDX body)
  eyebrow?: string;
  h1?: string; // visible headline when it differs from the meta title
  lede?: string;
  // rendered by the routes after the MDX body
  faq?: { q: string; a: string }[];
  related?: { href: string; title: string; desc?: string }[];
  // money pages: emitted as Service JSON-LD (provider = the Organization)
  services?: { name: string; description: string }[];
  // money pages that are guides: emitted as Article JSON-LD (date = first
  // published, updated = dateModified)
  article?: boolean;
  updated?: string;
  // ranked comparison pages: emitted as ItemList JSON-LD, in order
  itemList?: { name: string; url: string }[];
};

export type ContentDoc = {
  slug: string;
  frontmatter: Frontmatter;
  body: string;
};

function readDir(dir: string): ContentDoc[] {
  if (!fs.existsSync(dir)) return [];
  return fs
    .readdirSync(dir)
    .filter((f) => f.endsWith(".mdx"))
    .map((file) => {
      const slug = file.replace(/\.mdx$/, "");
      const raw = fs.readFileSync(path.join(dir, file), "utf8");
      const { data, content } = matter(raw);
      return { slug, frontmatter: data as Frontmatter, body: content };
    });
}

// Drip release (2026-12-07): a published post with a future `publishOn` date (YYYY-MM-DD, Chicago)
// stays hidden (404, out of the sitemap and the Guides index) until that day. pipeline1's nightly
// site-release rebuilds MBC at 2:30 AM Chicago, so each day's posts go live on their own.
const todayChicago = () =>
  new Intl.DateTimeFormat("en-CA", { timeZone: "America/Chicago" }).format(new Date());
export const isScheduled = (d: ContentDoc) =>
  d.frontmatter.status === "published" && !!d.frontmatter.publishOn && String(d.frontmatter.publishOn) > todayChicago();
const isPublished = (d: ContentDoc) =>
  d.frontmatter.status === "published" &&
  (!d.frontmatter.publishOn || String(d.frontmatter.publishOn) <= todayChicago());
// Drafts render in dev for preview, but 404 / drop out of the sitemap in prod.
export const showDrafts = process.env.NODE_ENV !== "production";

// ---- blog nodes ----
export const getAllBlogPosts = () => readDir(BLOG_DIR);
export const getBlogPost = (slug: string) =>
  getAllBlogPosts().find((d) => d.slug === slug) ?? null;
export const getPublishedBlogPosts = () => getAllBlogPosts().filter(isPublished);
export const getVisibleBlogPosts = () =>
  getAllBlogPosts().filter((d) => isPublished(d) || showDrafts);

// ---- money pages ----
export const getAllMoneyPages = () => readDir(MONEY_DIR);
export const getMoneyPage = (slug: string) =>
  getAllMoneyPages().find((d) => d.slug === slug) ?? null;
export const getPublishedMoneyPages = () =>
  getAllMoneyPages().filter(isPublished);
