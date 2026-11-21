/* eslint-disable @next/next/no-img-element -- small static image */
import type { Metadata } from "next";
import "../home-v2.css";
import "../demo/demo.css";
import "./fs.css";
import PrismBackground from "@/components/PrismBackground";
import FreeSiteForm from "@/components/home/FreeSiteForm";
import { LineIcon } from "@/components/LineIcon";

// Signup page for the free website (pay per new client) offer. Every
// "Get my free website" button on the v3 homepage preview points here.
// Noindex until Gabe signs off.
const PRICE = 50; // founding price; keep in step with app/home-v3/page.tsx

export const metadata: Metadata = {
  title: "Claim Your Free Website",
  description: "Get a free website for your med spa, built and marketed by us. You pay only for the new clients it books.",
  robots: { index: false, follow: false },
};

export default function FreeWebsitePage() {
  return (
    <main className="hv dm">
      <section className="dm-hero">
        <PrismBackground tone="light" gain={1.15} tilt={0.34} phase={150} />
        <div className="wrap dm-grid">
          <div className="dm-copy" data-prism-calm="0.7">
            <h1>Claim Your Free Website</h1>
            <p className="hv-lede">4 quick questions. We fill in the rest from your current site.</p>
            <ul>
              <li><LineIcon name="check" /> Built for your spa, live in 14 days</li>
              <li><LineIcon name="check" /> We market it and bring people to it</li>
              <li><LineIcon name="check" /> ${PRICE} for each new client it books, nothing else</li>
              <li><LineIcon name="check" /> Stop anytime with 30 days&apos; notice</li>
            </ul>
            <div className="fs-terms">
              <b>How it works, in plain words</b>
              <p>The site is free to you: we build, host and market it at our cost.</p>
              <p>Because we pay for it, we own the site and its domain.</p>
              <p>Want to own it? That&apos;s optional: after 6 months you can buy it for 12 times your average monthly bill, or never buy it at all.</p>
            </div>
            <div className="dm-by">
              <img src="/gabe-96.webp" alt="Gabe Meierotto" width={44} height={44} />
              <span>
                Every site is led by <b>Gabe Meierotto</b>, LaserAway&apos;s former Director of CRO (3% → 11% sitewide conversion).
              </span>
            </div>
          </div>
          <FreeSiteForm price={PRICE} />
        </div>
      </section>
    </main>
  );
}
