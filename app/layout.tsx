import type { Metadata } from "next";
import {
  DM_Serif_Display,
  Figtree,
  Young_Serif,
  Spline_Sans_Mono,
} from "next/font/google";
import "./globals.css";
import { SITE } from "@/lib/site";
import SvgDefs from "@/components/SvgDefs";
import { GuideNote, GuideHeader, GuideFooter } from "@/components/guide/GuideChrome";
import PetalParallax from "@/components/PetalParallax";
import OrgSchema from "@/components/OrgSchema";
import MetaPixel from "@/components/MetaPixel";
import Script from "next/script";

// Fonts self-hosted via next/font (no CDN <link>, no layout shift).
// Each exposes a CSS variable consumed by :root in globals.css.

// Headings
const dmSerif = DM_Serif_Display({
  subsets: ["latin"],
  weight: "400",
  style: ["normal", "italic"],
  variable: "--font-dm-serif",
  display: "swap",
});

// Body (700 is used by the bold "Consults" in the wordmark)
// Body font: Figtree, same as the static guide pages (variable name kept for existing CSS).
const instrument = Figtree({
  subsets: ["latin"],
  weight: ["400", "500", "600", "700"],
  variable: "--font-instrument",
  display: "swap",
});

// Headings: Young Serif, same as the static guide pages.
const young = Young_Serif({
  subsets: ["latin"],
  weight: "400",
  variable: "--font-young",
  display: "swap",
});

// Eyebrows / labels / chart axes
const splineMono = Spline_Sans_Mono({
  subsets: ["latin"],
  weight: ["400", "500"],
  variable: "--font-spline-mono",
  display: "swap",
});

const TITLE_DEFAULT =
  "More Booked Consults: Honest Reviews for Med Spa Owners";

export const metadata: Metadata = {
  metadataBase: new URL(SITE.url),
  title: {
    default: TITLE_DEFAULT,
    template: "%s | More Booked Consults",
  },
  description: SITE.description,
  // og:image / twitter:image: static public/og-image.png (set below).
  openGraph: {
    type: "website",
    siteName: "More Booked Consults",
    title: TITLE_DEFAULT,
    description: SITE.description,
    url: SITE.url,
    locale: "en_US",
    // Static file, not a route: trailingSlash:true 308-redirects the
    // generated /opengraph-image route and LinkedIn won't follow it.
    images: [{ url: "/og-image.png", width: 1200, height: 630, alt: "More Booked Consults" }],
  },
  twitter: {
    card: "summary_large_image",
    title: TITLE_DEFAULT,
    description: SITE.description,
    images: ["/og-image.png"],
  },
};

export default function RootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <html
      lang="en"
      className={`${dmSerif.variable} ${instrument.variable} ${young.variable} ${splineMono.variable}`}
    >
      <body>
        <OrgSchema />
        <SvgDefs />
        <GuideNote />
        <GuideHeader />
        {children}
        <GuideFooter />
        <PetalParallax />
        <MetaPixel />
        <Script
          src={`https://www.googletagmanager.com/gtag/js?id=${SITE.gaId}`}
          strategy="lazyOnload"
        />
        <Script id="ga4" strategy="lazyOnload">
          {`window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());try{var q=new URLSearchParams(location.search).get('notrack');if(q==='1'||location.pathname.indexOf('/admin')===0)localStorage.setItem('notrack','1');if(q==='0')localStorage.removeItem('notrack');if(localStorage.getItem('notrack')==='1')window['ga-disable-${SITE.gaId}']=true;}catch(e){}gtag('config','${SITE.gaId}');`}
        </Script>
      </body>
    </html>
  );
}
