"use client";
import { useEffect, useState } from "react";
import Link from "next/link";

// /free-website/card/ form: practice, name, email (prefilled from the onboarding
// email link), then off to Stripe Checkout in setup mode. See app/api/card-setup.
export default function CardSetupForm() {
  const [practice, setPractice] = useState("");
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    const q = new URLSearchParams(window.location.search);
    const t = setTimeout(() => {
      setPractice(q.get("p") ?? "");
      setName(q.get("n") ?? "");
      setEmail(q.get("e") ?? "");
    }, 0);
    return () => clearTimeout(t);
  }, []);

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    if (practice.trim().length < 2 || name.trim().length < 2 || !/.+@.+\..+/.test(email.trim())) {
      setError("Add your practice name, your name and a valid email.");
      return;
    }
    setError("");
    setBusy(true);
    try {
      const res = await fetch("/api/card-setup/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ practice, name, email }),
      });
      const d = (await res.json()) as { ok: boolean; url?: string; error?: string };
      if (d.ok && d.url) {
        window.location.href = d.url;
        return;
      }
      setError(d.error ?? "Something went wrong. Try again in a minute.");
    } catch {
      setError("Couldn't reach the server. Check your connection and try again.");
    }
    setBusy(false);
  }

  return (
    <div className="form-card demo-form" data-form id="card-form">
      <form className="fstep active" onSubmit={submit} noValidate>
        <h3>Save your card securely</h3>
        <p className="hint">You&apos;ll enter the card on Stripe&apos;s secure page next.</p>
        <div className="field">
          <label htmlFor="cs-practice">Practice name</label>
          <input id="cs-practice" type="text" placeholder="Glow Aesthetics" autoComplete="organization" value={practice} onChange={(e) => setPractice(e.target.value)} />
        </div>
        <div className="field">
          <label htmlFor="cs-name">Your name</label>
          <input id="cs-name" type="text" placeholder="First and last name" autoComplete="name" value={name} onChange={(e) => setName(e.target.value)} />
        </div>
        <div className="field">
          <label htmlFor="cs-email">Email for receipts</label>
          <input id="cs-email" type="email" placeholder="you@yourmedspa.com" autoComplete="email" inputMode="email" value={email} onChange={(e) => setEmail(e.target.value)} />
        </div>
        <p className={`ferror${error ? " show" : ""}`}>{error || " "}</p>
        <div className="fnav">
          <button type="submit" className="btn" disabled={busy}>
            {busy ? "Opening Stripe…" : "Continue to secure card page"}
          </button>
        </div>
        <p className="ba-consent">
          Nothing is charged today. By continuing, you authorize More Booked Consults to charge this card on the 1st of each month for
          the new clients your site booked the month before, at the agreed price per new client. <Link href="/terms/">Terms</Link> ·{" "}
          <Link href="/privacy/">Privacy</Link>
        </p>
      </form>
    </div>
  );
}
