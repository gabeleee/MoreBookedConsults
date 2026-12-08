import type { Metadata } from "next";
import { HeadIcon, iconizeHeadings } from "@/components/LineIcon";
import { notFound } from "next/navigation";
import { MDXRemote } from "next-mdx-remote/rsc";
import remarkGfm from "remark-gfm";
import { mdxComponents, FAQ, Related } from "@/components/mdx/MdxComponents";
import MatchCard from "@/components/guide/MatchCard";
import "@/app/demo/demo.css";
import "@/app/free-website/start/fs.css";
import { getMoneyPage, getAllMoneyPages, isScheduled, showDrafts } from "@/lib/content";
import { SITE } from "@/lib/site";
import PrismBackground from "@/components/PrismBackground";

// Root-level money pages (M1-M8, P1-P7, N1, N2), MDX-backed. Static routes
// (/results/, /pricing/, /free-audit/, /blog/, metadata files) take precedence
// over this dynamic segment; unknown slugs 404.
type Params = { params: Promise<{ slug: string }> };

export function generateStaticParams() {
  // All money pages (incl. drafts) get a route so scaffolds resolve.
  return getAllMoneyPages().map((p) => ({ slug: p.slug }));
}

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { slug } = await params;
  const page = getMoneyPage(slug);
  if (!page || (isScheduled(page) && !showDrafts)) return {};
  const draft = page.frontmatter.status !== "published";
  return {
    title: page.frontmatter.title,
    description: page.frontmatter.description,
    alternates: { canonical: `/${slug}/` },
    ...(draft ? { robots: { index: false, follow: false } } : {}),
  };
}

export default async function MoneyPage({ params }: Params) {
  const { slug } = await params;
  const page = getMoneyPage(slug);
  // scheduled (future publishOn) pages 404 in production until their day, like blog posts
  if (!page || (isScheduled(page) && !showDrafts)) notFound();
  const { frontmatter, body } = page;
  // Lift the page's leading <AtAGlance> block into the hero, under the lede,
  // so the summary sits beside the audit form instead of below the fold.
  const glanceMatch = body.match(/<AtAGlance>[\s\S]*?<\/AtAGlance>/);
  const glance = glanceMatch?.[0];
  const pageBody = glance ? body.replace(glance, "") : body;
  const serviceLd = frontmatter.services?.map((s) => ({
    "@context": "https://schema.org",
    "@type": "Service",
    name: s.name,
    description: s.description,
    url: `${SITE.url}/${slug}/`,
    provider: { "@type": "Organization", name: SITE.name, url: SITE.url },
  }));
  const articleLd = frontmatter.article
    ? {
        "@context": "https://schema.org",
        "@type": "Article",
        headline: frontmatter.title,
        description: frontmatter.description,
        ...(frontmatter.date ? { datePublished: frontmatter.date } : {}),
        ...(frontmatter.updated ? { dateModified: frontmatter.updated } : {}),
        author: {
          "@type": "Person",
          name: SITE.founder.name,
          url: SITE.founder.linkedin,
        },
        publisher: { "@type": "Organization", name: SITE.name, url: SITE.url },
        mainEntityOfPage: `${SITE.url}/${slug}/`,
      }
    : null;
  const itemListLd = frontmatter.itemList?.length
    ? {
        "@context": "https://schema.org",
        "@type": "ItemList",
        name: frontmatter.title,
        itemListOrder: "https://schema.org/ItemListOrderAscending",
        numberOfItems: frontmatter.itemList.length,
        itemListElement: frontmatter.itemList.map((it, i) => ({
          "@type": "ListItem",
          position: i + 1,
          name: it.name,
          url: it.url,
        })),
      }
    : null;

  return (
    <main>
      {serviceLd && serviceLd.length > 0 && (
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(serviceLd) }}
        />
      )}
      {itemListLd && (
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(itemListLd) }}
        />
      )}
      {articleLd && (
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(articleLd) }}
        />
      )}
      <section className="article-hero">
        <PrismBackground tone="light" gain={1.3} tilt={0.42} phase={55} />
        <div className="wrap hero-grid">
          <div data-prism-calm="0.6">
            {frontmatter.eyebrow && (
              <p className="eyebrow">{frontmatter.eyebrow}</p>
            )}
            <h1>{frontmatter.h1 ?? frontmatter.title}</h1>
            {frontmatter.lede && <p className="lede">{frontmatter.lede}</p>}
            {glance && (
              <div className="hero-glance">
                <MDXRemote
                  source={iconizeHeadings(glance)}
                  components={mdxComponents}
                  options={{ mdxOptions: { remarkPlugins: [remarkGfm] } }}
                />
              </div>
            )}
          </div>
          <MatchCard />
        </div>
      </section>
      <section className="page-section">
        <div className="wrap article-body">
          <MDXRemote
            source={iconizeHeadings(pageBody)}
            components={mdxComponents}
            options={{ mdxOptions: { remarkPlugins: [remarkGfm] } }}
          />
          {frontmatter.faq && frontmatter.faq.length > 0 && (
            <>
              <h2>
                <HeadIcon name="help" /> Frequently asked questions
              </h2>
              <FAQ items={frontmatter.faq} />
            </>
          )}
          {frontmatter.related && frontmatter.related.length > 0 && (
            <Related items={frontmatter.related} />
          )}
        </div>
      </section>
    </main>
  );
}
