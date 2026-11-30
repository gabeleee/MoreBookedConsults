// Free website, card on file (Gabe 11-30-2026). The onboarding email links to
// /free-website/card/?p=<practice>&e=<email>&n=<name>; the page POSTs here and we
// send the owner to Stripe Checkout in SETUP mode: the card is saved, $0 is charged.
// On the 1st, scripts/bill-new-clients.mjs invoices last month's new clients
// ($75 each) to that card. Public endpoint: trims fields and rate-limits per IP.
// Reuses the Stripe customer with the same email so a second visit doesn't duplicate.
import { NextResponse } from "next/server";
import { SITE } from "@/lib/site";
import { stripe, stripeConfigured } from "@/lib/stripeMbc";
import { PER_CLIENT } from "@/lib/freeSiteOffer";

const hits = new Map<string, number[]>();
function limited(ip: string): boolean {
  const now = Date.now();
  const recent = (hits.get(ip) ?? []).filter((t) => now - t < 10 * 60 * 1000);
  recent.push(now);
  hits.set(ip, recent);
  if (hits.size > 5000) hits.clear();
  return recent.length > 6;
}
const clean = (v: unknown, max: number) => (typeof v === "string" ? v.replace(/[\r\n\t]+/g, " ").trim().slice(0, max) : "");

type Customer = { id: string };

export async function POST(req: Request) {
  const ip = (req.headers.get("x-forwarded-for") ?? "").split(",")[0].trim() || "unknown";
  if (limited(ip)) return NextResponse.json({ ok: false, error: "Too many tries. Wait a few minutes and try again." }, { status: 429 });
  if (!stripeConfigured()) return NextResponse.json({ ok: false, error: "Card setup is offline right now. Reply to Gabe's email and he'll sort it." }, { status: 503 });

  let data: Record<string, unknown>;
  try {
    data = (await req.json()) as Record<string, unknown>;
  } catch {
    return NextResponse.json({ ok: false, error: "Bad request." }, { status: 400 });
  }
  const practice = clean(data.practice, 100);
  const name = clean(data.name, 80);
  const email = clean(data.email, 120).toLowerCase();
  if (practice.length < 2 || name.length < 2 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    return NextResponse.json({ ok: false, error: "Add your practice name, your name and a valid email." }, { status: 400 });
  }

  try {
    const found = await stripe<{ data: Customer[] }>("GET", "customers", { email, limit: 1 });
    const customer =
      found.data[0] ??
      (await stripe<Customer>("POST", "customers", {
        email,
        name: practice,
        "metadata[contact_name]": name,
        "metadata[offer]": `free-website-${PER_CLIENT}-per-client`,
      }));
    const back = `${SITE.url}/free-website/card/?p=${encodeURIComponent(practice)}&e=${encodeURIComponent(email)}&n=${encodeURIComponent(name)}`;
    const session = await stripe<{ url: string }>("POST", "checkout/sessions", {
      mode: "setup",
      currency: "usd",
      customer: customer.id,
      "allowed_payment_method_types[0]": "card",
      success_url: `${SITE.url}/free-website/card/done/?session_id={CHECKOUT_SESSION_ID}`,
      cancel_url: back,
      "metadata[practice]": practice,
      "metadata[contact_name]": name,
      "custom_text[submit][message]": `Nothing is charged today. On the 1st of each month you're charged $${PER_CLIENT} for each new client your site booked last month, or nothing.`,
    });
    return NextResponse.json({ ok: true, url: session.url });
  } catch (err) {
    console.error("[card-setup]", err);
    return NextResponse.json({ ok: false, error: "Couldn't open the secure card page. Try again in a minute." }, { status: 502 });
  }
}
