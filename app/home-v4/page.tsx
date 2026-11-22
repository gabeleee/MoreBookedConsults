/* eslint-disable @next/next/no-img-element -- static screenshots and logos */
import type { Metadata } from "next";
import Link from "next/link";
import "../home-v2.css";
import "../pricing/pr.css";
import "../pricing/pv.css";
import "../home-v3/fw.css";
import "./pdp.css";
import { LineIcon } from "@/components/LineIcon";
import { ProductMark } from "@/components/home/ProductMark";
import OfferCountdown from "@/components/home/OfferCountdown";
import PdpGallery, { type Slide } from "@/components/home/PdpGallery";
import PdpStickyBar from "@/components/home/PdpStickyBar";
import { GlidePathArt, SiennaArt, SecondGlanceArt, ClearViewArt, LiftLabArt } from "@/components/home/SystemArt";

// Homepage v4 PREVIEW (Gabe 11-22): the free website sold like a product page
// (PDP): gallery left, product panel right, sticky buy bar. Same offer and
// numbers as /home-v3/. No reviews until real ones exist: the review card's
// slot holds Gabe's LaserAway proof instead. Noindex until Gabe signs off.
export const metadata: Metadata = {
  title: "Free Med Spa Website, Pay Only For New Clients",
  description: "A free website for your med spa, built and marketed by us. You pay only for the new clients it books.",
  robots: { index: false, follow: false },
};

const PER_CLIENT = 75;
const OFFER_ENDS = "2026-12-31T23:59:59-06:00"; // keep in step with app/home-v3/page.tsx
const OFFER_ENDS_LABEL = "Dec 31";
const CALL = "/free-website/";
const SAMPLE_URL = "https://glow-aesthetics.morebookedconsults.com/";
const usd = (n: number) => "$" + n.toLocaleString("en-US");

// Year-one values, same list as the v3 pricing card.
const INCLUDED: { mark?: Parameters<typeof ProductMark>[0]["id"]; icon?: string; name: string; d: string; value: number }[] = [
  { icon: "monitor", name: "Signature Site", d: "Your free website, fast on phones", value: 3500 },
  { mark: "atlas", name: "Authority Atlas", d: "New Google pages for your treatments every month", value: 6000 },
  { mark: "lift-lab", name: "Lift Lab", d: "Design tests that raise your booking rate", value: 2400 },
  { mark: "sienna", name: "Sienna AI", d: "AI receptionist, answers 24/7", value: 1800 },
  { mark: "glide-path", name: "Glide Path", d: "A booking flow built to convert", value: 1200 },
  { icon: "shield", name: "Hosting and care", d: "Hosting, security, updates and small edits", value: 1200 },
  { mark: "second-glance", name: "Second Glance", d: "Exit offer for leaving visitors", value: 400 },
  { mark: "leak-finder", name: "Leak Finder", d: "Pinpoints where visitors drop off", value: 250 },
  { mark: "clear-view", name: "Clear View", d: "Live dashboard of every new client", value: 250 },
];
const TOTAL = INCLUDED.reduce((a, r) => a + r.value, 0);

const PLATFORMS = [
  { name: "Boulevard", file: "boulevard.svg", h: 11 },
  { name: "Vagaro", file: "vagaro.svg", h: 14 },
  { name: "Aesthetic Record", file: "aestheticrecord.png", h: 18 },
  { name: "Mangomint", file: "mangomint.svg", h: 15 },
  { name: "Zenoti", file: "zenoti.svg", h: 15 },
  { name: "PatientNow", file: "patientnow.svg", h: 15 },
  { name: "Square", file: "square.svg", h: 15 },
];

const TILES = [
  { icon: "clock", k: "Fast setup", v: "Live in 14 days, and you check it before it launches" },
  { icon: "shield", k: "No risk", v: "No setup fee, no retainer, no contract" },
  { icon: "dollar", k: "Fair billing", v: "Existing clients and no-shows never count" },
  { icon: "users", k: "Real people", v: "Gabe leads every site, by email or text" },
];

type MarkId = Parameters<typeof ProductMark>[0]["id"];
const FEATURES: { marks: MarkId[]; names: string[]; p: string }[] = [
  { marks: ["glide-path"], names: ["Glide Path"], p: "Visitors pick what they want help with, see the real price, and land in your booking software with the right treatment already picked." },
  { marks: ["atlas"], names: ["Authority Atlas"], p: "New Google pages for your treatments and your city every month, so people who don't know you yet can find you." },
  { marks: ["sienna"], names: ["Sienna AI"], p: "Your AI receptionist answers calls while you're with a client, and texts back anyone who stops booking halfway." },
  { marks: ["second-glance"], names: ["Second Glance"], p: "A friendly first-visit offer for visitors about to leave, so more of them book instead of disappearing." },
  { marks: ["lift-lab", "leak-finder"], names: ["Lift Lab", "Leak Finder"], p: "We watch where visitors drop off and test fixes every month, keeping whatever books more people." },
  { marks: ["clear-view"], names: ["Clear View"], p: "Your own live dashboard: every new client the site booked, where they came from, and what we improved." },
];

const FAQ = [
  { q: "What's the catch?", a: "There isn't one. We only get paid when the site brings you new clients, so we're paid to get you more of them. If it books nobody in a month, you pay nothing that month." },
  { q: "What counts as a new client?", a: "Someone who has never booked with you before, found you through the site or its phone number, and comes in for their first visit. Existing clients, repeat visits, no-shows, cancellations and spam never count. On the 1st you get the list, and you have 7 days to flag anyone who shouldn't be on it." },
  { q: "Do I have to replace my current website?", a: "No. Your current site stays as it is. The free site goes after the treatment searches you don't show up for today, so people who haven't heard of you can find you." },
  { q: "Who owns the free website?", a: "We do. It lives on a domain we own, and we pay for the hosting and marketing, which is why it costs you nothing up front. Your name, photos and bookings are always yours, and if you stop, we take the site down within 7 days." },
  { q: "Can I buy it?", a: "Yes, if you want to, but you never have to. Once it's been live for 6 months, you can buy it outright for 12 times your average monthly bill." },
  { q: "Do I pay for ads?", a: "No. Any marketing we do for the site is on us, never on your bill. You only pay for the new clients it brings in." },
];

function Shot({ src, alt, w, h, phone = false }: { src: string; alt: string; w: number; h: number; phone?: boolean }) {
  return phone ? (
    <div className="pg-phone">
      <img src={src} alt={alt} width={w} height={h} />
    </div>
  ) : (
    <div className="fw-browser pg-browser">
      <div className="fw-chrome" aria-hidden="true">
        <i />
        <i />
        <i />
        <span>glowaesthetics-austin.com</span>
      </div>
      <img src={src} alt={alt} width={w} height={h} />
    </div>
  );
}

function Serp() {
  return (
    <div className="fw-serp pg-serp" aria-label="Example Google results">
      <div className="fw-q">
        <LineIcon name="search" />
        botox austin tx
      </div>
      <div className="fw-r you">
        <span className="fw-tag">Your current site</span>
        <div className="fw-src">
          <span className="fw-fav">G</span>
          <span>
            <b>Glow Aesthetics</b>
            <i>glowaesthetics.com</i>
          </span>
        </div>
        <b className="fw-t">Glow Aesthetics | Med Spa in Austin, TX</b>
      </div>
      <div className="fw-r you">
        <span className="fw-tag new">Your free website</span>
        <div className="fw-src">
          <span className="fw-fav">G</span>
          <span>
            <b>Glow Aesthetics</b>
            <i>glowaesthetics-austin.com › botox-austin-tx</i>
          </span>
        </div>
        <b className="fw-t">Botox in Austin, TX: Prices and Booking | Glow Aesthetics</b>
      </div>
    </div>
  );
}

const thumbImg = (src: string) => <img src={src} alt="" loading="lazy" />;
const thumbMark = (id: Parameters<typeof ProductMark>[0]["id"]) => <ProductMark id={id} />;

const SLIDES: Slide[] = [
  { key: "site", title: "Your new homepage", sub: "Built for your spa, with Book and Call always on screen", thumb: thumbImg("/home/sample-site-d.webp"), node: <Shot src="/home/sample-site-d.webp" alt="A sample med spa website we built, on a computer" w={1200} h={750} /> },
  { key: "phone", title: "Fast on phones", sub: "Where most of your visitors book", thumb: thumbImg("/home/sample-site-m.webp"), node: <Shot src="/home/sample-site-m.webp" alt="The same sample website on a phone" w={390} h={844} phone /> },
  { key: "booking", title: "Booking in a few taps", sub: "Pick a goal, see the treatments and real prices", thumb: thumbImg("/home/sample-booking.webp"), node: <Shot src="/home/sample-booking.webp" alt="The sample site's booking card after picking a goal" w={1200} h={750} /> },
  { key: "treatments", title: "Every treatment, with prices", sub: "A clear menu people can book from", thumb: thumbImg("/home/sample-treatments.webp"), node: <Shot src="/home/sample-treatments.webp" alt="The sample site's treatments and prices page" w={1200} h={750} /> },
  { key: "treatment", title: "A page for each treatment", sub: "Built to show up on Google in your city", thumb: thumbImg("/home/sample-treatment.webp"), node: <Shot src="/home/sample-treatment.webp" alt="The sample site's Botox page" w={1200} h={750} /> },
  { key: "team", title: "Your team, front and center", sub: "Real faces build trust before the first visit", thumb: thumbImg("/home/sample-team.webp"), node: <Shot src="/home/sample-team.webp" alt="The sample site's team page" w={1200} h={750} /> },
  { key: "google", title: "Two spots on Google", sub: "Your current site, plus a new page for each treatment", thumb: <span className="pg-ic"><LineIcon name="search" /></span>, node: <Serp /> },
  { key: "glide", title: "Glide Path™ booking", sub: "Pick a goal, see the price, book", thumb: thumbMark("glide-path"), node: <div className="pg-art"><GlidePathArt /></div> },
  { key: "sienna", title: "Sienna AI™ receptionist", sub: "Every call answered, 24/7", thumb: thumbMark("sienna"), node: <div className="pg-art"><SiennaArt /></div> },
  { key: "glance", title: "Second Glance™ offer", sub: "Win back visitors about to leave", thumb: thumbMark("second-glance"), node: <div className="pg-art"><SecondGlanceArt /></div> },
  { key: "lift", title: "Lift Lab™ tests", sub: "Your booking rate climbs every month", thumb: thumbMark("lift-lab"), node: <div className="pg-art"><LiftLabArt /></div> },
  { key: "view", title: "Clear View™ dashboard", sub: "Every new client, live", thumb: thumbMark("clear-view"), node: <div className="pg-art"><ClearViewArt /></div> },
];

export default function HomePdp() {
  return (
    <main className="hv pdp">
      <section className="pdp-top">
        <div className="wrap">
          <nav className="pdp-crumbs" aria-label="Breadcrumb">
            <Link href="/">Home</Link> <span>/</span> Free Website
          </nav>
          <div className="pdp-grid">
            {/* ---------- Left: gallery ---------- */}
            <div className="pdp-left">
              <PdpGallery slides={SLIDES} />
              <a className="pdp-sample" href={SAMPLE_URL} target="_blank" rel="noopener">
                See the full sample site →
              </a>
              <figure className="pdp-proof">
                <img src="/gabe-96.webp" alt="Gabe Meierotto" width={48} height={48} />
                <div>
                  <blockquote>Before More Booked Consults, I spent six years as Director of CRO at LaserAway, where the website&apos;s conversion rate went from 3% to 11%.</blockquote>
                  <figcaption>Gabe Meierotto, founder</figcaption>
                </div>
              </figure>
            </div>

            {/* ---------- Right: product panel ---------- */}
            <div className="pdp-right">
              <p className="pdp-proofline">
                <span className="pdp-pill">Limited-time offer</span> Built by LaserAway&apos;s former CRO director
              </p>
              <h1>
                Free Website
                <a className="fw-ast" href="#free-note" aria-label="See how the free website works">
                  *
                </a>
              </h1>
              <p className="pdp-desc">A website built to bring your spa new clients. We build it, market it and send new people your way.</p>
              <ul className="pdp-bullets">
                <li>A custom website for your spa, built and hosted free</li>
                <li>New Google pages for your treatments every month</li>
                <li>Six booking systems built in, live in 14 days</li>
                <li>Bookings go straight into your current software</li>
                <li>
                  Want to see one first? <a href={SAMPLE_URL} target="_blank" rel="noopener">Look around a sample site</a>.
                </li>
              </ul>

              <OfferCountdown ends={OFFER_ENDS} label={OFFER_ENDS_LABEL} />

              <div className="pdp-price">
                <p className="pdp-save">Save {usd(TOTAL)} in year one</p>
                <p className="pdp-amt">
                  <b>$0</b>
                  <s>{usd(TOTAL)}</s>
                </p>
                <p className="pdp-then">
                  Then <b>{usd(PER_CLIENT)}</b> per new client it books. Nothing else, ever.
                </p>
              </div>

              <a id="pdp-buy" className="pdp-buy" href={CALL}>
                Get my free website
              </a>

              <div className="pdp-logos" aria-label="Books into the software you already use">
                <span>Books into</span>
                {PLATFORMS.map((p) => (
                  <img key={p.name} src={`/logos/booking/${p.file}`} alt={p.name} style={{ height: p.h }} />
                ))}
              </div>

              <div className="pdp-tiles">
                {TILES.map((t) => (
                  <div key={t.k} className="pdp-tile">
                    <span className="pdp-tile-ic" aria-hidden="true">
                      <LineIcon name={t.icon} />
                    </span>
                    <div>
                      <small>{t.k}</small>
                      <span>{t.v}</span>
                    </div>
                  </div>
                ))}
              </div>

              <p className="pdp-fine" id="free-note">
                *Free to you: we build, host and market the site at our cost, on a domain we own, and you pay {usd(PER_CLIENT)} for each new client it books. If you
                ever want to own it, you can buy it after 6 months. That part is optional.
              </p>

              <div className="pdp-feat">
                <h2>Six Systems That Turn Your Visitors Into Booked Consults</h2>
                {FEATURES.map((f) => (
                  <div key={f.names[0]} className="pdp-f">
                    <span className="pdp-f-ic">
                      {f.marks.map((m) => (
                        <ProductMark key={m} id={m} />
                      ))}
                    </span>
                    <div>
                      <b>
                        {f.names.map((n, i) => (
                          <span key={n}>
                            {i > 0 && " and "}
                            {n}
                            <sup>™</sup>
                          </span>
                        ))}
                      </b>
                      <p>{f.p}</p>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* ---------- What's included ---------- */}
      <section className="pdp-band">
        <div className="wrap pdp-inc">
          <div className="pdp-inc-l">
            <h2>Everything In The Box</h2>
            <p>What each piece would cost on its own for a year.</p>
            <p className="pdp-inc-tot">
              <s>{usd(TOTAL)}</s>
              <b>$0 to start</b>
            </p>
            <a className="pdp-buy sm" href={CALL}>
              Get my free website
            </a>
          </div>
          <ul className="pv-rows pv-vrows pdp-rows">
            {INCLUDED.map((r) => (
              <li key={r.name}>
                {r.mark ? (
                  <ProductMark id={r.mark} />
                ) : (
                  <span className="pm-tile pm-md pv-ic" aria-hidden="true">
                    <LineIcon name={r.icon ?? "check"} />
                  </span>
                )}
                <div>
                  <b className="pv-b">
                    {r.name}
                    <sup>™</sup>
                  </b>
                  <span>{r.d}</span>
                </div>
                <s className="pv-val">{usd(r.value)}</s>
              </li>
            ))}
          </ul>
        </div>
      </section>

      {/* ---------- How you pay ---------- */}
      <section className="pdp-sec">
        <div className="wrap">
          <h2 className="pdp-h2">How You Pay</h2>
          <div className="fw-math">
            <div className="fw-ex">
              <p className="fw-k">Example month</p>
              <p className="fw-ex-row">
                <span>New clients booked</span>
                <b>6</b>
              </p>
              <p className="fw-ex-row">
                <span>6 × {usd(PER_CLIENT)}</span>
                <b>{usd(6 * PER_CLIENT)}</b>
              </p>
              <p className="fw-ex-row fw-ex-tot">
                <span>A month with none</span>
                <b>$0</b>
              </p>
              <p className="fw-small">Illustrative. There&apos;s no monthly limit.</p>
            </div>
            <div className="fw-ex">
              <p className="fw-k">What a new client usually costs</p>
              <div className="fw-bars">
                <div className="fw-bar">
                  <span>Industry average</span>
                  <i style={{ width: "100%" }} />
                  <b>$132</b>
                </div>
                <div className="fw-bar us">
                  <span>More Booked Consults</span>
                  <i style={{ width: `${Math.round((PER_CLIENT / 132) * 100)}%` }} />
                  <b>{usd(PER_CLIENT)}</b>
                </div>
              </div>
              <p className="fw-small">
                Growth99&apos;s 2026 State of Aesthetic &amp; Elective Wellness Marketing Report, as cited by{" "}
                <a href="https://www.americanmedspa.org/" rel="noopener">
                  AmSpa
                </a>
                .
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* ---------- FAQ ---------- */}
      <section className="pdp-sec">
        <div className="wrap pdp-faq">
          <h2 className="pdp-h2">Questions</h2>
          <div className="hv-faq">
            {FAQ.map((f) => (
              <details key={f.q}>
                <summary>
                  {f.q}
                  <span className="hv-plus" />
                </summary>
                <p>{f.a}</p>
              </details>
            ))}
          </div>
        </div>
      </section>

      <PdpStickyBar href={CALL} was={usd(TOTAL)} />
    </main>
  );
}
