// Automatic onboarding email for free-website signups (Gabe 11-30-2026: "step 1
// shouldn't need me"). Sent by /api/audit/ right after a signup from
// /free-website/start/, from Gabe's name with replies going to his inbox. It asks
// for menu/prices/photos and links the card-on-file page (/free-website/card/).
// SERVER ONLY. The thank-you screen also offers the card step right away
// (cardLink() is shared so both point at the same prefilled URL).
import { SITE } from "@/lib/site";
import { PER_CLIENT } from "@/lib/freeSiteOffer";
import { sesConfigured, sesSend } from "@/lib/ses";
import type { AuditSubmission } from "@/lib/submitAudit";

export const domainOf = (url: string) =>
  (url || "").trim().replace(/^https?:\/\//i, "").replace(/^www\./i, "").replace(/[/?#].*$/, "");

export function cardLink(d: { website?: string; name?: string; email?: string }): string {
  const q = new URLSearchParams({ p: domainOf(d.website ?? ""), n: d.name ?? "", e: d.email ?? "" });
  return `${SITE.url}/free-website/card/?${q}`;
}

const esc = (s: string) => s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]!);

export function onboardingEmail(d: AuditSubmission) {
  const first = (d.name || "").trim().split(/\s+/)[0] || "there";
  const link = cardLink(d);
  const subject = "Your free website: next steps";
  const lines = [
    `Hi ${first},`,
    "Thanks for claiming your free website. I'm starting on it now.",
    "Two quick things:",
  ];
  const steps = [
    "Reply with anything you want on the site that isn't on your current one: treatments, prices, photos, team.",
    "Put a card on file (takes a minute, nothing is charged today):",
  ];
  const after = [
    `You're only charged on the 1st for new clients the site booked the month before, $${PER_CLIENT} each. No new clients, no charge.`,
    "You'll see the site before it goes live, about 14 days from now.",
  ];
  const text = [...lines, `1. ${steps[0]}`, `2. ${steps[1]} ${link}`, ...after, "Gabe", "More Booked Consults"].join("\n\n");
  const p = (s: string) => `<p style="margin:0 0 14px">${esc(s)}</p>`;
  const html = `<div style="font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif;font-size:15px;line-height:1.55;color:#391A29;max-width:560px">
${lines.map(p).join("\n")}
<p style="margin:0 0 14px"><b>1.</b> ${esc(steps[0])}</p>
<p style="margin:0 0 10px"><b>2.</b> ${esc(steps[1])}</p>
<p style="margin:0 0 18px"><a href="${esc(link)}" style="display:inline-block;padding:12px 22px;border-radius:999px;background:#C32E84;color:#ffffff;text-decoration:none;font-weight:600">Put my card on file</a></p>
${after.map(p).join("\n")}
<p style="margin:0">Gabe<br>More Booked Consults</p>
</div>`;
  return { subject, text, html, link };
}

// Abuse guards for a public form: at most one onboarding email per address per
// day, and 3 per IP per hour (in memory; resets on deploy, which is fine).
const byEmail = new Map<string, number>();
const byIp = new Map<string, number[]>();
function allowed(email: string, ip: string): boolean {
  const now = Date.now();
  if (now - (byEmail.get(email) ?? 0) < 24 * 3600e3) return false;
  const recent = (byIp.get(ip) ?? []).filter((t) => now - t < 3600e3);
  if (recent.length >= 3) return false;
  recent.push(now);
  byIp.set(ip, recent);
  byEmail.set(email, now);
  if (byEmail.size > 5000) byEmail.clear();
  if (byIp.size > 5000) byIp.clear();
  return true;
}

export type OnboardingResult = "sent" | "skipped" | "failed" | "no-ses";

export async function sendOnboarding(d: AuditSubmission, ip: string): Promise<OnboardingResult> {
  const email = (d.email || "").trim().toLowerCase();
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || !allowed(email, ip)) return "skipped";
  const m = onboardingEmail(d);
  if (!sesConfigured()) {
    console.info("[free-site onboarding] (no SES env; logging only) ->", email, m.link);
    return "no-ses";
  }
  try {
    await sesSend({
      from: "Gabe at More Booked Consults <hello@morebookedconsults.com>",
      to: [email],
      replyTo: [SITE.email],
      subject: m.subject,
      text: m.text,
      html: m.html,
    });
    return "sent";
  } catch (err) {
    console.error("[free-site onboarding] SES send failed", err);
    return "failed";
  }
}
