/* eslint-disable @next/next/no-img-element -- small static logo PNGs */
import type { Metadata } from "next";
import Link from "next/link";
import "../home-v2.css";
import "../pricing/pr.css";
import "../pricing/pv.css";
import "../pricing/pv3.css";
import "../local-seo/ls.css";
import "../full-book/fb.css";
import "./fw.css";
import LaserAwayProof from "@/components/home/LaserAwayProof";
import PrismBackground from "@/components/PrismBackground";
import ProofLine from "@/components/home/ProofLine";
import { LineIcon } from "@/components/LineIcon";
import { ProductTitle, ProductMark, MARK_FOR } from "@/components/home/ProductMark";
import { FastArt, KeepArt, DoneArt, MeasuredArt, GlidePathArt, SiennaArt, SecondGlanceArt, LeakFinderArt, LiftLabArt, ClearViewArt } from "@/components/home/SystemArt";

// Homepage v3 PREVIEW (2026-11-21, Gabe): the free website, pay per new client
// offer from the proposals becomes the homepage offer. The $499 plan and
// Spotlight Ads stay on the site (nav, /pricing/, "Prefer a flat monthly
// plan?") so the free site reads as a special offer, not a cheap one.
// Noindex until Gabe signs off; then it replaces app/page.tsx.
export const metadata: Metadata = {
  title: "Free Med Spa Website, Pay Only For New Clients",
  description:
    "Aesthetic practice marketing for med spas and plastic surgeons: we build and market a free website with six booking systems for your practice, and you pay only for the new clients it books.",
  robots: { index: false, follow: false },
};

// One place for the offer numbers (from the 11-21 proposals).
const PER_CLIENT = 75; // Gabe 11-21: $75 flat (pays for Facebook ads, so clients don't wait on SEO)
const FOUNDING_SPOTS = 10;
const EXAMPLE_CLIENTS = 6;
const usd = (n: number) => "$" + n.toLocaleString("en-US");

// Gabe 11-21: keep "free website" (stronger offer) with an asterisk that says plainly who owns it.
const FREE_NOTE = `*Free to you: we build, host and market the site at our cost, on a domain we own, and you pay ${usd(PER_CLIENT)} for each new client it books. If you ever want to own it, you can buy it after 6 months. That part is optional.`;

// Live sample site (mbc-client-sites, clients/glow-aesthetics). Goes live once Gabe OKs the deploy + public preview host.
const SAMPLE_URL = "https://glow-aesthetics.morebookedconsults.com/";

const CALL = "/free-website/"; // signup form with the ownership terms (app/free-website/)

const SYSTEMS = [
  {
    n: "01",
    cat: "Booking flow",
    name: "Glide Path",
    tag: "A booking path people actually finish.",
    pts: [
      "A short, step-by-step booking form built for your treatments, written and designed for your brand.",
      "Asks the easy questions first and the contact details later, so more people get to the end.",
      "Every request lands in the booking software you already use.",
    ],
    Art: GlidePathArt,
  },
  {
    n: "02",
    cat: "Follow-up agent",
    name: "Sienna AI",
    tag: "Every lead gets a call in 60 seconds.",
    pts: [
      "Your AI receptionist calls each new booking request within a minute, day or night.",
      "Answers questions about your treatments, books the consult, or hands the call to your front desk.",
      "Anyone who stops halfway, or calls when nobody can pick up, gets a text with your booking link.",
    ],
    Art: SiennaArt,
  },
  {
    n: "03",
    cat: "Design tests",
    name: "Lift Lab",
    tag: "Your booking rate climbs every month.",
    pts: [
      "New design tests on your site every month: offers, booking steps, layouts and treatment pages.",
      "Picked from what your numbers show, starting with the biggest leak.",
      "We keep the winners, so each month starts from a higher booking rate.",
    ],
    Art: LiftLabArt,
  },
  {
    n: "04",
    cat: "Exit offer",
    name: "Second Glance",
    tag: "Win back the people about to leave.",
    pts: [
      "A branded popup with a first-visit offer, shown only when someone is about to leave.",
      "We write the offer, design it, build it and track it.",
      "Visitors who were going to disappear leave their details instead.",
    ],
    Art: SecondGlanceArt,
  },
  {
    n: "05",
    cat: "Drop-off analytics",
    name: "Leak Finder",
    tag: "See exactly where bookings slip away.",
    pts: [
      "Tracking on every step of your booking path, on phones and computers.",
      "Shows the one step where the most people quit.",
      "We fix the worst step first, so every month starts with the biggest win.",
    ],
    Art: LeakFinderArt,
  },
  {
    n: "06",
    cat: "Live dashboard",
    name: "Clear View",
    tag: "See every new client the site books.",
    pts: [
      "Your own private link with visitors, booking requests and new clients, updated live.",
      "Where each new client came from, and what we improved that month.",
      "The same list your monthly bill is built from, so there are no surprises.",
    ],
    Art: ClearViewArt,
  },
];

// Year-one values: the proposal stack (11-21) plus Lift Lab and Leak Finder
// from the /pricing/ ITEMS list. Crossed out, never charged.
type Row = { mark?: Parameters<typeof ProductMark>[0]["id"]; icon?: string; name: string; d: string; value: number };
const INCLUDED: Row[] = [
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

const WHY_FREE = [
  { Art: FastArt, t: "Live in 14 days", p: "Your name, photos, menu and prices, on a site built to book." },
  { Art: KeepArt, t: "Keep your booking software", p: "Every Book button opens Boulevard, Vagaro or whatever you use now, with the right treatment picked." },
  { Art: DoneArt, t: "Done for you", p: "We write, design, build, host and improve it. You check it before it goes live." },
  { Art: MeasuredArt, t: "You see every new client", p: "Each one is on your dashboard, with how they found you." },
];

const STEPS = [
  { when: "Day 1", t: "You say yes", p: "A short setup form. We fill in your menu, prices, photos and hours for you, so you mostly confirm." },
  { when: "Week 1", t: "We build it", p: "Your site, your Google pages and all six systems, set up for your treatments." },
  { when: "Day 14", t: "Your site goes live", p: "You check it first. Nothing goes live without your OK." },
  { when: "The 1st", t: "Your report", p: "The new clients it booked last month, and your bill, or $0." },
];

const PLATFORMS = [
  { name: "Boulevard", file: "boulevard.svg", h: 17 },
  { name: "Vagaro", file: "vagaro.svg", h: 22 },
  { name: "Aesthetic Record", file: "aestheticrecord.png", h: 28 },
  { name: "Mangomint", file: "mangomint.svg", h: 24 },
  { name: "Zenoti", file: "zenoti.svg", h: 24 },
  { name: "PatientNow", file: "patientnow.svg", h: 24 },
  { name: "Square", file: "square.svg", h: 24 },
];

const FAQ = [
  {
    q: "What's the catch?",
    a: `There isn't one. We only get paid when the site brings you new clients, so we're paid to get you more of them. If it books nobody in a month, you pay $0 that month.`,
  },
  {
    q: "Do I pay for ads?",
    a: "No. We market the site on Google, and where it makes sense we also run Facebook and Instagram ads to it, so you don't have to wait months for Google to kick in. Either way, the ad budget is ours, never yours.",
  },
  {
    q: "How much does it cost?",
    a: `Nothing to build, host or market the site. You pay ${usd(PER_CLIENT)} for each new client the site books, once they come in for their first visit.`,
  },
  {
    q: "What counts as a new client?",
    a: "Someone who has never booked with you before, found you through the site or its phone number, and comes in for their first visit. Your existing clients, repeat visits, no-shows, cancellations and spam never count. On the 1st you get the list, and you have 7 days to flag anyone who shouldn't be on it.",
  },
  {
    q: "Do I have to replace my current website?",
    a: "No. Your current site stays as it is. The free site goes after the treatment searches you don't show up for today, so people who haven't heard of you can find you.",
  },
  {
    q: "Who owns the free website?",
    a: "We do. It lives on a domain we own, and we pay for the hosting and marketing, which is why it costs you nothing up front. Your name, photos and bookings are always yours, and if you stop, we take the site down within 7 days and never use your name again.",
  },
  {
    q: "Can I buy it?",
    a: "Yes, if you want to, but you never have to. Once it's been live for 6 months, you can buy it outright for 12 times your average monthly bill. The domain, every page and all the content move to you, and your monthly bill stops. For example, if you've averaged $300 a month, the site is yours for $3,600.",
  },
  {
    q: "Does it work with my booking software?",
    a: "Yes. Every booking goes into the system you already use, like Boulevard, Vagaro, Aesthetic Record, Mangomint or Zenoti. If you book by phone or email, requests go straight to your front desk.",
  },
  {
    q: "Is there a contract or a monthly limit?",
    a: "No contract: stop anytime with 30 days' notice. No monthly limit either. If you're fully booked, tell us and we'll pause the new-client pages until you have room.",
  },
  {
    q: "What do you need from me?",
    a: "A short setup form, and one question added to your booking form: \"How did you hear about us?\" We do everything else.",
  },
  {
    q: "What does Sienna say on the call? Can I hear it first?",
    a: "Sienna is set up with your treatments, policies and tone, and you approve the script before it goes live. It never gives medical advice, and it hands the call to your front desk whenever a person is better. Call (773) 249-0840 to hear it now: Sienna answers for a sample med spa called Glow Aesthetics.",
  },
  {
    q: "How do I pay?",
    a: "Card on file. On the 1st, after you've seen the list, you're charged for last month's new clients, or nothing.",
  },
  {
    q: "Who will I work with?",
    a: "Every site is led by Gabe Meierotto, LaserAway's former Director of CRO. You get one point of contact for everything.",
  },
  {
    q: "Who is this for?",
    a: "Med spas, plastic surgeons, injectors and laser clinics that want more new clients without paying for a website, a retainer or an ad budget up front.",
  },
];

function Cta({ children = "Get my free website", className = "btn" }: { children?: React.ReactNode; className?: string }) {
  return (
    <a className={className} href={CALL}>
      {children}
    </a>
  );
}

function RowIcon({ r }: { r: Row }) {
  if (r.mark) return <ProductMark id={r.mark} />;
  return (
    <span className="pm-tile pm-md pv-ic" aria-hidden="true">
      <LineIcon name={r.icon ?? "check"} />
    </span>
  );
}

export default function HomeFreeSite() {
  return (
    <main className="hv">
      {/* ---------------- Hero ---------------- */}
      <section className="hv-hero hx-hero" id="top">
        <PrismBackground tone="light" gain={1.25} tilt={0.38} phase={70} />
        <div className="wrap hx-in">
          <div className="hx-copy">
            <p className="fw-offer">
              <span className="fw-offer-dot" aria-hidden="true" />
              Founding offer · first {FOUNDING_SPOTS} practices
            </p>
            <h1 data-prism-calm="0.8">Get A Free Website That Brings You New Clients<a className="fw-ast" href="#free-note" aria-label="See how the free website works">*</a></h1>
            <p className="fw-sub" data-prism-calm="0.6">
              We build it, market it and send new people your way. You pay {usd(PER_CLIENT)} for each new client who comes in, and nothing else.
            </p>
            <ul className="hx-bullets" data-prism-calm="0.6">
              <li><LineIcon name="check" /> Built for your spa, live in 14 days</li>
              <li><LineIcon name="check" /> We market it on Google and Facebook</li>
              <li><LineIcon name="check" /> You only pay for new clients it books</li>
              <li><LineIcon name="check" /> Books straight into your current software</li>
            </ul>
            <div className="hx-ctas">
              <a className="btn hv-cta-hero" href={CALL}>
                Get my free website
                <span className="hv-cta-arrow" aria-hidden="true">→</span>
              </a>
              <a className="hx-demo" href="#pay">
                Wondering how billing works? <span>See how you pay</span>
              </a>
            </div>
            <ProofLine />
            <p className="fw-note" id="free-note">{FREE_NOTE}</p>
          </div>
          {/* Sample site: an 11-21 proposal build with the name, phone and photos swapped (Glow Aesthetics is made up; photos are our own). */}
          <figure className="fw-mock">
            <a className="fw-browser" href={SAMPLE_URL} target="_blank" rel="noopener" aria-label="Open the full sample site in a new tab">
              <div className="fw-chrome" aria-hidden="true">
                <i />
                <i />
                <i />
                <span>glowaesthetics-austin.com</span>
              </div>
              <img src="/home/sample-site-d.webp" alt="A sample med spa website we built, on a computer" width={1200} height={750} />
            </a>
            <a href={SAMPLE_URL} target="_blank" rel="noopener" aria-label="Open the full sample site in a new tab">
              <img className="fw-phone" src="/home/sample-site-m.webp" alt="A sample med spa website we built, on a phone" width={390} height={844} />
            </a>
            <figcaption>
              Sample site for a made-up med spa ·{" "}
              <a href={SAMPLE_URL} target="_blank" rel="noopener">
                See the full site →
              </a>
            </figcaption>
          </figure>
        </div>
      </section>

      {/* ---------------- Booking software band ---------------- */}
      <section className="hv-band" aria-label="Booking software we work with">
        <div className="wrap">
          <p className="hv-band-l">Books straight into the software you already use</p>
          <ul className="hv-platforms">
            {PLATFORMS.map((p) => (
              <li key={p.name}>
                <img src={`/logos/booking/${p.file}`} alt={p.name} style={{ height: p.h }} />
              </li>
            ))}
          </ul>
        </div>
      </section>

      {/* ---------------- Two spots on Google (from the proposals) ---------------- */}
      <section className="hv-sec fw-two-sec">
        <div className="wrap fw-two">
          <div className="fw-two-copy">
            <h2>Two Spots On Google Instead Of One</h2>
            <p>Your current website stays exactly as it is.</p>
            <p>Your free website is a second way for people to find you, built for the searches you don&apos;t show up for today, like Botox or lip filler in your city.</p>
            <ul>
              <li><LineIcon name="check" /> Two results from you means two chances to get the click</li>
              <li><LineIcon name="check" /> Less room on the page for the spa down the street</li>
              <li><LineIcon name="check" /> Every booking from either site still goes to you</li>
            </ul>
          </div>
          <figure className="fw-serp-wrap">
            <div className="fw-serp" aria-label="Example Google results">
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
              <div className="fw-r">
                <div className="fw-src">
                  <span className="fw-fav other" />
                  <span>
                    <b>Another med spa</b>
                    <i>competitor.com</i>
                  </span>
                </div>
                <b className="fw-t">Another Med Spa in Austin</b>
              </div>
            </div>
            <figcaption>Example for a made-up med spa.</figcaption>
          </figure>
        </div>
      </section>

      {/* ---------------- Systems ---------------- */}
      <section className="hv-sec hv-systems" id="systems">
        <div className="wrap">
          <div className="hv-head">
            <h2>Your Free Website Comes With 6 Systems That Turn Visitors Into Booked Consults</h2>
            <p>We build and run each system for you, and each one raises how many of your visitors book.</p>
          </div>
          <div className="hv-sys-list">
            {SYSTEMS.map(({ n, cat, name, tag, pts, Art }, i) => (
              <article key={n} className={`hv-sys${i % 2 ? " flip" : ""}`}>
                <div className="hv-sys-art">
                  <Art />
                </div>
                <div className="hv-sys-copy">
                  <p className="hv-sys-k">
                    System {n} · {cat}
                  </p>
                  <ProductTitle id={MARK_FOR[name]} name={name} />
                  <p className="hv-sys-tag">{tag}</p>
                  <ul>
                    {pts.map((p) => (
                      <li key={p}>
                        <LineIcon name="check" />
                        {p}
                      </li>
                    ))}
                  </ul>
                </div>
              </article>
            ))}
          </div>
          <p className="hv-sys-more">
            <Link href="/booking-systems/">See how each system works, in detail →</Link>
          </p>
        </div>
      </section>

      {/* ---------------- Why it's free ---------------- */}
      <section className="hv-sec">
        <div className="wrap">
          <div className="hv-head">
            <h2>Why It Costs You Nothing Up Front</h2>
            <p>We only get paid when a new client walks in, so our job is to make the site book.</p>
          </div>
          <div className="hv-benefits">
            {WHY_FREE.map(({ Art, ...b }) => (
              <div key={b.t} className="hv-benefit has-art">
                <Art />
                <h3>{b.t}</h3>
                <p>{b.p}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ---------------- How it works ---------------- */}
      <section className="hv-sec hv-how">
        <div className="wrap">
          <div className="hv-head">
            <h2>From Yes To Live In 14 Days</h2>
          </div>
          <ol className="hv-steps">
            {STEPS.map((s, i) => (
              <li key={s.t}>
                <span className="hv-step-n">{i + 1}</span>
                <span className="hv-step-when">{s.when}</span>
                <b>{s.t}</b>
                <p>{s.p}</p>
              </li>
            ))}
          </ol>
        </div>
      </section>

      {/* ---------------- Proof ---------------- */}
      <LaserAwayProof
        title="We Know What Makes A Website Book"
        lede="Every site we build uses what Gabe learned in five years of testing at one of the biggest aesthetic brands in the country."
      />

      {/* ---------------- Pay per new client (plan card look) ---------------- */}
      <section className="hv-sec pr pv hv-pricing" id="pay">
        <div className="wrap">
          <div className="hv-head">
            <h2>$0 Up Front. You Only Pay For New Clients.</h2>
            <p>You don&apos;t pay to build, host or market the site. If it books nobody in a month, that month costs nothing.</p>
          </div>
          <div className="pv-one fw-card">
            <div className="pv-one-l">
              <span className="pr-tag">Founding offer</span>
              <h2 className="pr-name pv-name">Free Website<a className="fw-ast" href="#free-note" aria-label="See how the free website works">*</a> + 6 Booking Systems</h2>
              <p className="pr-sub">Designed, built, hosted and marketed by us.</p>
              <p className="pv-was">
                <s>{usd(TOTAL)}</s> value in year one
              </p>
              <p className="pr-price">
                $0<span> up front</span>
              </p>
              <p className="fw-then">
                Then <b>{usd(PER_CLIENT)}</b> per new client it books
              </p>
              <div className="pv-hi">
                <span>You never pay for</span>
                <ul>
                  {["Building or hosting the site", "Your existing clients", "No-shows and cancellations", "A month with no new clients"].map((h) => (
                    <li key={h}>
                      <LineIcon name="check" />
                      {h}
                    </li>
                  ))}
                </ul>
              </div>
              <Cta />
              <p className="pv-one-note">No setup fee, no contract. Stop anytime with 30 days&apos; notice.</p>
              <p className="fw-note fw-note-card">{FREE_NOTE}</p>
            </div>
            <div className="pv-one-r">
              <p className="pv-one-k">
                <span>What&apos;s included</span>
                <span>Value in year one</span>
              </p>
              <ul className="pv-rows pv-vrows">
                {INCLUDED.map((r) => (
                  <li key={r.name}>
                    <RowIcon r={r} />
                    <div>
                      <span className="pv-ttl">
                        <b className="pv-b">
                          {r.name}
                          {r.mark || r.name === "Signature Site" ? <sup>™</sup> : null}
                        </b>
                      </span>
                      <span>{r.d}</span>
                    </div>
                    <s className="pv-val">{usd(r.value)}</s>
                  </li>
                ))}
              </ul>
              <div className="fw-total">
                <span>Your cost to start</span>
                <b>$0</b>
              </div>
            </div>
          </div>

          {/* Example month + founding note */}
          <div className="fw-math">
            <div className="fw-ex">
              <p className="fw-k">Example month</p>
              <p className="fw-ex-row">
                <span>New clients booked</span>
                <b>{EXAMPLE_CLIENTS}</b>
              </p>
              <p className="fw-ex-row">
                <span>
                  {EXAMPLE_CLIENTS} × {usd(PER_CLIENT)}
                </span>
                <b>{usd(EXAMPLE_CLIENTS * PER_CLIENT)}</b>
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
                The average cost to bring in one new med spa client is $132, per Growth99&apos;s 2026 State of Aesthetic &amp; Elective Wellness
                Marketing Report, as cited by{" "}
                <a href="https://www.americanmedspa.org/" rel="noopener">
                  AmSpa
                </a>
                .
              </p>
            </div>
          </div>
          <div className="fw-found">
            <span className="fw-found-ic" aria-hidden="true">
              <LineIcon name="gift" />
            </span>
            <div className="fw-found-t">
              <p className="fw-k">Founding offer</p>
              <b>The first {FOUNDING_SPOTS} practices get their website built free.</b>
              <span>We&apos;re keeping the first group small, so each site gets built and marketed with our full attention.</span>
            </div>
            <Cta className="btn fw-found-btn">Get my free website →</Cta>
          </div>
        </div>
      </section>

      {/* ---------------- How we count ---------------- */}
      <section className="hv-sec fw-count-sec">
        <div className="wrap">
          <div className="hv-head">
            <h2>How We Count, So It&apos;s Always Fair</h2>
          </div>
          <div className="fw-count">
            <div className="fw-col yes">
              <p className="fw-k">Counts as a new client</p>
              <ul>
                <li><LineIcon name="check" /> Someone who has never booked with you before</li>
                <li><LineIcon name="check" /> Found you through the site or its phone number, or answers &quot;Website&quot; to &quot;How did you hear about us?&quot;</li>
                <li><LineIcon name="check" /> And comes in for their first visit. That&apos;s when it counts.</li>
              </ul>
            </div>
            <div className="fw-col no">
              <p className="fw-k">Never counts</p>
              <ul>
                <li><LineIcon name="ban" /> Your existing clients, ever</li>
                <li><LineIcon name="ban" /> The same person twice</li>
                <li><LineIcon name="ban" /> No-shows and bookings canceled and never rebooked</li>
                <li><LineIcon name="ban" /> Spam, wrong numbers and sales calls</li>
              </ul>
            </div>
          </div>
          <p className="fw-count-note">On the 1st of each month you get the list: date, first name, treatment and how they found you. You have 7 days to flag anyone who shouldn&apos;t be on it, and they come off.</p>
        </div>
      </section>

      {/* ---------------- Other ways to work with us (anchors the value) ---------------- */}
      <section className="hv-sec fw-other-sec">
        <div className="wrap">
          <div className="hv-head">
            <h2>Prefer A Flat Monthly Plan?</h2>
            <p>Keep the website you have and pay one fixed price instead.</p>
          </div>
          <div className="fw-other">
            <Link className="fw-o" href="/pricing/">
              <span className="pm-tile pm-md pv-ic" aria-hidden="true">
                <LineIcon name="layers" />
              </span>
              <div>
                <b>
                  Optimized Booking System<sup>™</sup>
                </b>
                <p>The same booking systems plus 20 new Google pages a month, added to your current site.</p>
              </div>
              <em>$499/mo</em>
            </Link>
            <Link className="fw-o" href="/spotlight-ads/">
              <ProductMark id="spotlight" />
              <div>
                <b>
                  Spotlight<sup>™</sup> Ads
                </b>
                <p>Managed Facebook and Instagram ads built around your best first-visit offer.</p>
              </div>
              <em>$499/mo</em>
            </Link>
          </div>
        </div>
      </section>

      {/* ---------------- FAQ ---------------- */}
      <section className="hv-sec hv-faq-sec" id="faq">
        <div className="wrap hv-faq-wrap">
          <div className="hv-head left">
            <h2>Questions, answered</h2>
            <p>Anything else, just ask.</p>
            <Cta />
          </div>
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

      {/* ---------------- Final CTA ---------------- */}
      <section className="hv-book" id="book">
        <div className="wrap hv-final">
          <h2>Get Your Free Website</h2>
          <p>
            We build it, run it and market it, and it&apos;s live in 14 days. You pay {usd(PER_CLIENT)} only when it books you a new client.
          </p>
          <ul>
            <li><LineIcon name="check" /> $0 to build, host and market</li>
            <li><LineIcon name="check" /> Six booking systems built in</li>
            <li><LineIcon name="check" /> Stop anytime with 30 days&apos; notice</li>
          </ul>
          <a className="btn hv-cta-hero" href={CALL}>
            Get my free website
            <span className="hv-cta-arrow" aria-hidden="true">→</span>
          </a>
          <p className="hv-book-alt">
            Free websites for our first {FOUNDING_SPOTS} practices. Prefer a flat plan? <Link href="/pricing/">See pricing</Link>.
          </p>
          <p className="fw-note fw-note-final">{FREE_NOTE}</p>
        </div>
      </section>
    </main>
  );
}
