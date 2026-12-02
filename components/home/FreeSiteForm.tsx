"use client";
import { useState } from "react";
import Link from "next/link";
import { ph as posthog } from "@/lib/ph";
import { submitAudit } from "@/lib/submitAudit";
import { LineIcon } from "@/components/LineIcon";

// /free-website/start/ signup (2026-11-21 preview): practice, booking software,
// current site, then contact details plus a required "I understand" box that
// says plainly who owns the site (Gabe: ownership is said before they commit,
// not only in fine print). Same .form-card styles and submitAudit() path as /demo/.
const TOTAL = 4;

const PRACTICE = [
  { label: "Med spa", icon: "sparkles" },
  { label: "Plastic surgery", icon: "stethoscope" },
  { label: "Injector studio", icon: "syringe" },
  { label: "Laser clinic", icon: "zap" },
];
const SOFTWARE = ["Boulevard", "Vagaro", "GlossGenius", "Aesthetic Record", "Mangomint", "Zenoti", "Something else", "Phone or email only"];

// `source` tags where the signup came from; it must start with "free-website"
// so /api/audit sends the onboarding email.
// `intro` adds a one-line pitch at the top of the card (article heroes, where
// the page around the form doesn't explain the offer).
export default function FreeSiteForm({ price, source = "free-website", intro = false }: { price: number; source?: string; intro?: boolean }) {
  const [step, setStep] = useState(1);
  const [practice, setPractice] = useState<string | null>(null);
  const [software, setSoftware] = useState<string | null>(null);
  const [website, setWebsite] = useState("");
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [phone, setPhone] = useState("");
  const [agree, setAgree] = useState(false);
  const [error, setError] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [done, setDone] = useState(false);
  const [sendFailed, setSendFailed] = useState(false);

  function next(n: number, stepName: string) {
    setError(false);
    setStep(n);
    posthog.capture("free_site_step_completed", { step_name: stepName });
  }

  function websiteNext(e: React.FormEvent) {
    e.preventDefault();
    if (website.trim().length <= 3) {
      setError(true);
      return;
    }
    next(4, "website");
  }

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    const nm = name.trim();
    const em = email.trim();
    const ph = phone.trim();
    const ok = nm.length > 1 && /.+@.+\..+/.test(em) && ph.replace(/\D/g, "").length >= 10 && agree;
    setError(!ok);
    if (!ok) return;
    setSubmitting(true);
    const q = new URLSearchParams(window.location.search);
    const utm = ["utm_source", "utm_campaign", "utm_content"].map((k) => (q.get(k) ? `${k}=${q.get(k)}` : "")).filter(Boolean);
    const result = await submitAudit({
      practice,
      need: `Free website (pay per new client, $${price}) · booking software: ${software ?? "n/a"} · agreed to ownership terms: yes`,
      worth: null,
      market: null,
      name: nm,
      email: em,
      website: website.trim(),
      phone: ph,
      source: [source, ...utm].join(" "),
    });
    setSubmitting(false);
    if (!result.ok) {
      setSendFailed(true);
      return;
    }
    setSendFailed(false);
    setDone(true);
    const w = window as unknown as { fbq?: (...args: unknown[]) => void };
    w.fbq?.("track", "Lead", { content_name: "Free website" });
  }

  const domain = website.trim().replace(/^https?:\/\//i, "").replace(/^www\./i, "").replace(/[/?#].*$/, "");
  const cardHref = `/free-website/card/?${new URLSearchParams({ p: domain, n: name.trim(), e: email.trim() })}`;
  const cls = (n: number) => `fstep${step === n && !done ? " active" : ""}`;
  const back = (to: number) => (
    <button type="button" className="backlink" onClick={() => setStep(to)}>
      ← Back
    </button>
  );

  return (
    <div className={`form-card demo-form${done ? " is-done" : ""}`} data-form id="free-site-form">
      {intro && !done && (
        <p className="fs-intro">
          <b>Get a free website for your practice.</b> You pay ${price} only for each new client it books.
        </p>
      )}
      {!done && (
        <div className="progress">
          <span className="label">
            Step {step} of {TOTAL}
          </span>
          <span className="bars">
            {Array.from({ length: TOTAL }, (_, i) => (
              <i key={i} className={i < step ? "on" : undefined} />
            ))}
          </span>
        </div>
      )}

      <div className={cls(1)}>
        <h3>What kind of practice do you run?</h3>
        <p className="hint">So we design the right kind of site.</p>
        <div className="opts">
          {PRACTICE.map((o) => (
            <button key={o.label} type="button" className={`opt${practice === o.label ? " sel" : ""}`} onClick={() => { setPractice(o.label); next(2, "practice"); }}>
              <span className="opt-ic" aria-hidden="true"><LineIcon name={o.icon} weight={2.4} /></span>
              {o.label}
            </button>
          ))}
        </div>
      </div>

      <div className={cls(2)}>
        <h3>How do clients book with you today?</h3>
        <p className="hint">Every Book button on your new site will open it.</p>
        <div className="opts">
          {SOFTWARE.map((o) => (
            <button key={o} type="button" className={`opt${software === o ? " sel" : ""}`} onClick={() => { setSoftware(o); next(3, "software"); }}>
              {o}
            </button>
          ))}
        </div>
        {back(1)}
      </div>

      <form className={cls(3)} onSubmit={websiteNext} noValidate>
        <h3>Where can we see your spa now?</h3>
        <p className="hint">Your website, booking page or Instagram. We pull your menu, prices and photos from it, so you mostly confirm.</p>
        <div className="field">
          <label htmlFor="fs-website">Website or booking page</label>
          <input id="fs-website" type="text" placeholder="yourmedspa.com" autoComplete="url" inputMode="url" value={website} onChange={(e) => setWebsite(e.target.value)} />
        </div>
        <p className={`ferror${error && step === 3 ? " show" : ""}`}>Add a link so we can start your site.</p>
        <div className="fnav">
          <button type="submit" className="btn">Next</button>
        </div>
        {back(2)}
      </form>

      <form className={cls(4)} onSubmit={handleSubmit} noValidate>
        <h3>Last step: where should we send your site?</h3>
        <p className="hint">You&apos;ll see it before it goes live.</p>
        <div className="field">
          <label htmlFor="fs-name">Your name</label>
          <input id="fs-name" type="text" placeholder="First name" autoComplete="given-name" value={name} onChange={(e) => setName(e.target.value)} />
        </div>
        <div className="field">
          <label htmlFor="fs-email">Email</label>
          <input id="fs-email" type="email" placeholder="you@yourmedspa.com" autoComplete="email" inputMode="email" value={email} onChange={(e) => setEmail(e.target.value)} />
        </div>
        <div className="field">
          <label htmlFor="fs-phone">Mobile</label>
          <input id="fs-phone" type="tel" placeholder="(555) 555-5555" autoComplete="tel" inputMode="tel" value={phone} onChange={(e) => setPhone(e.target.value)} />
        </div>
        <label className="fs-agree">
          <input type="checkbox" checked={agree} onChange={(e) => setAgree(e.target.checked)} />
          <span>
            I understand the site is free to me, More Booked Consults owns the site and its domain, and I pay ${price} for each new
            client it books. Buying the site later is optional.
          </span>
        </label>
        <p className={`ferror${error && step === 4 ? " show" : ""}`}>Add your name, a valid email and your mobile, and tick the box above.</p>
        <p className={`ferror${sendFailed && !error ? " show" : ""}`}>
          That didn&apos;t send. Try again, or email hello@morebookedconsults.com.
        </p>
        <div className="fnav">
          <button type="submit" className="btn" disabled={submitting}>
            {submitting ? "Sending…" : "Claim my free website"}
          </button>
        </div>
        <p className="ba-consent">
          By clicking Claim my free website, you agree that More Booked Consults may call or text you at the number above about
          your site, including calls made with automated technology. Consent is not a condition of purchase. Msg &amp; data rates
          may apply, reply STOP to opt out. <Link href="/terms/">Terms</Link> · <Link href="/privacy/">Privacy</Link>
        </p>
        {back(3)}
      </form>

      {done && (
        <div className="fs-done">
          <span className="fs-done-ic" aria-hidden="true">
            <LineIcon name="check" />
          </span>
          <h3>Got it, {name.trim().split(" ")[0] || "thanks"}. One last step.</h3>
          <p>Put a card on file so we can start building. Nothing is charged today.</p>
          <p>You only pay ${price} on the 1st for each new client your site booked the month before.</p>
          <div className="fnav fs-done-cta">
            <a className="btn" href={cardHref} onClick={() => posthog.capture("free_site_card_cta_clicked")}>
              Put my card on file
            </a>
          </div>
          <p className="fs-done-later">Not now? We just emailed you this link, plus what we need for your site.</p>
        </div>
      )}
    </div>
  );
}
