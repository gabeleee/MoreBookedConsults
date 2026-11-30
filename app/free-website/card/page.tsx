import type { Metadata } from "next";
import "../../home-v2.css";
import "../../demo/demo.css";
import "../start/fs.css";
import PrismBackground from "@/components/PrismBackground";
import CardSetupForm from "@/components/home/CardSetupForm";
import { LineIcon } from "@/components/LineIcon";
import { PER_CLIENT } from "@/lib/freeSiteOffer";

// Card on file for the free website (Gabe 11-30-2026). Linked from Gabe's
// onboarding email, prefilled with ?p=<practice>&e=<email>&n=<name>. Saves a card
// through Stripe Checkout (setup mode, $0 today). Not linked from the site; noindex.
export const metadata: Metadata = {
  title: "Put A Card On File",
  description: "Save a card for your free website. Nothing is charged today.",
  robots: { index: false, follow: false },
};

export default function CardOnFilePage() {
  return (
    <main className="hv dm">
      <section className="dm-hero">
        <PrismBackground tone="light" gain={1.15} tilt={0.3} phase={210} />
        <div className="wrap dm-grid">
          <div className="dm-copy" data-prism-calm="0.7">
            <h1>Put A Card On File</h1>
            <p className="hv-lede">Nothing is charged today. This is how we bill for the new clients your site books.</p>
            <ul>
              <li><LineIcon name="check" /> $0 today, no setup fee</li>
              <li><LineIcon name="check" /> ${PER_CLIENT} for each new client, nothing else</li>
              <li><LineIcon name="check" /> No new clients that month? No charge</li>
              <li><LineIcon name="check" /> Card details go straight to Stripe, never to us</li>
            </ul>
            <div className="fs-terms">
              <b>How billing works</b>
              <p>On the 1st of each month you get the list of last month&apos;s new clients.</p>
              <p>Then your card is charged ${PER_CLIENT} for each one, and you get a receipt by email.</p>
            </div>
          </div>
          <CardSetupForm />
        </div>
      </section>
    </main>
  );
}
