import type { Metadata } from "next";
import "../../../home-v2.css";
import "../../../demo/demo.css";
import "../../start/fs.css";
import CardDone from "@/components/home/CardDone";

// Stripe sends the owner here after saving a card (setup mode). CardDone verifies
// the session through /api/card-setup/confirm/, which also emails Gabe once.
export const metadata: Metadata = {
  title: "Card Saved",
  robots: { index: false, follow: false },
};

export default function CardDonePage() {
  return (
    <main className="hv dm">
      <section className="dm-hero">
        <div className="wrap" style={{ maxWidth: 560 }}>
          <CardDone />
        </div>
      </section>
    </main>
  );
}
