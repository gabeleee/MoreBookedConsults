// Called by /free-website/card/done/ after Stripe sends the owner back. Verifies the
// setup session, makes the saved card the customer's default for invoices (so the
// monthly bill charges it automatically) and emails Gabe once (the customer's
// metadata remembers the session, so a page refresh doesn't email again).
import { NextResponse } from "next/server";
import { SITE } from "@/lib/site";
import { stripe, stripeConfigured } from "@/lib/stripeMbc";
import { sesConfigured, sesSend } from "@/lib/ses";

type Session = {
  id: string;
  status: string;
  mode: string;
  customer: string | null;
  metadata?: Record<string, string>;
  setup_intent: { status: string; payment_method: { id: string; card?: { brand: string; last4: string } } | null } | null;
};
type Customer = { id: string; email: string | null; name: string | null; metadata?: Record<string, string> };

export async function POST(req: Request) {
  if (!stripeConfigured()) return NextResponse.json({ ok: false }, { status: 503 });
  let id = "";
  try {
    id = String(((await req.json()) as { session_id?: unknown }).session_id ?? "");
  } catch {}
  if (!/^cs_(live|test)_[A-Za-z0-9]+$/.test(id)) return NextResponse.json({ ok: false }, { status: 400 });

  try {
    const s = await stripe<Session>("GET", `checkout/sessions/${id}`, { "expand[0]": "setup_intent.payment_method" });
    const pm = s.setup_intent?.payment_method;
    if (s.mode !== "setup" || s.status !== "complete" || s.setup_intent?.status !== "succeeded" || !pm || !s.customer) {
      return NextResponse.json({ ok: false }, { status: 409 });
    }
    const card = pm.card ? `${pm.card.brand[0].toUpperCase()}${pm.card.brand.slice(1)} ending ${pm.card.last4}` : "";
    const c = await stripe<Customer>("GET", `customers/${s.customer}`);
    if (c.metadata?.card_session !== s.id) {
      await stripe("POST", `customers/${c.id}`, {
        "invoice_settings[default_payment_method]": pm.id,
        "metadata[card_session]": s.id,
        "metadata[card_saved_at]": new Date().toISOString(),
      });
      const practice = s.metadata?.practice || c.name || "A practice";
      const text = [
        `${practice} put a card on file for the free website.`,
        "",
        `Contact:  ${s.metadata?.contact_name ?? c.metadata?.contact_name ?? "n/a"} <${c.email ?? "n/a"}>`,
        `Card:     ${card || "card"} (default for invoices; nothing charged)`,
        `Stripe:   https://dashboard.stripe.com/customers/${c.id}`,
        "",
        "Bill on the 1st (from the MoreBookedConsults repo):",
        `node scripts/bill-new-clients.mjs --email ${c.email ?? "<email>"} --clients <n> --month "<Month YYYY>"`,
      ].join("\n");
      if (sesConfigured()) {
        await sesSend({
          from: process.env.AUDIT_FROM_EMAIL || "More Booked Consults <audits@morebookedconsults.com>",
          to: [SITE.email],
          subject: `Card on file: ${practice}`,
          text,
        }).catch((err) => console.error("[card-setup] SES send failed", err));
      } else console.info("[card-setup] (no SES env; logging only)", text);
    }
    return NextResponse.json({ ok: true, practice: s.metadata?.practice ?? c.name ?? "", card });
  } catch (err) {
    console.error("[card-setup/confirm]", err);
    return NextResponse.json({ ok: false }, { status: 502 });
  }
}
