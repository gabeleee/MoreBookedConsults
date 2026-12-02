import { NextResponse } from "next/server";
import { SITE } from "@/lib/site";
import { sesConfigured, sesSend } from "@/lib/ses";
import { captureServerEvent, posthogIdsFromRequest } from "@/lib/posthog-server";
import type { AuditSubmission } from "@/lib/submitAudit";
import { sendOnboarding, cardLink, type OnboardingResult } from "@/lib/freeSiteOnboarding";

// Single ingest point for audit-form submissions. Fans out to the CRM webhook
// and an email notification. Both no-op gracefully (log only) when their env
// vars are absent, so local dev works without secrets. In production a log-only
// channel does not count as delivered: when no channel delivers the lead the
// route returns 502, so the form shows an error instead of the success screen.
//
// Env (set in Vercel):
//   AWS_SES_ACCESS_KEY_ID, AWS_SES_SECRET_ACCESS_KEY — when both are set the email
//                      goes through Amazon SES (lib/ses.ts; optional AWS_SES_REGION,
//                      AWS_SES_CONFIGURATION_SET)
//   RESEND_API_KEY   — fallback email send when SES is not configured (Resend's HTTP API)
//   AUDIT_FROM_EMAIL — verified Resend sender, e.g. "More Booked Consults <audits@morebookedconsults.com>"
//   CRM_WEBHOOK_URL  — optional; the submission JSON is POSTed here (Zapier/Make/CRM)
const LOG_ONLY_DELIVERS = process.env.NODE_ENV !== "production";

export async function POST(req: Request) {
  let data: AuditSubmission;
  try {
    data = (await req.json()) as AuditSubmission;
  } catch {
    return NextResponse.json(
      { ok: false, error: "invalid json" },
      { status: 400 },
    );
  }

  // Free website signups get the onboarding email (card link) automatically.
  const ip = (req.headers.get("x-forwarded-for") ?? "").split(",")[0].trim() || "unknown";
  const onboarding = (data.source ?? "").startsWith("free-website") ? await sendOnboarding(data, ip) : null;

  const results = await Promise.allSettled([sendToCrm(data), sendEmailNotification(data, onboarding)]);
  const delivered = results.some((r) => r.status === "fulfilled" && r.value);
  if (!delivered) {
    console.error("[audit] no channel delivered the lead ->", data);
    return NextResponse.json(
      { ok: false, error: "delivery failed" },
      { status: 502 },
    );
  }

  const ph = posthogIdsFromRequest(req);
  await captureServerEvent({
    distinctId: ph.distinctId ?? crypto.randomUUID(),
    sessionId: ph.sessionId,
    event: "audit_request_submitted",
    properties: {
      practice_type: data.practice ?? "unknown",
      growth_goal: data.need ?? "unknown",
      consult_value_provided: data.worth != null,
      market_provided: Boolean(data.market),
    },
  });
  return NextResponse.json({ ok: true });
}

async function sendToCrm(data: AuditSubmission): Promise<boolean> {
  const url = process.env.CRM_WEBHOOK_URL;
  if (!url) {
    console.info("[audit] CRM (no CRM_WEBHOOK_URL; logging only) ->", data);
    return LOG_ONLY_DELIVERS;
  }
  const res = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  if (!res.ok) {
    console.error("[audit] CRM webhook failed", res.status, await res.text());
  }
  return res.ok;
}

async function sendEmailNotification(data: AuditSubmission, onboarding: OnboardingResult | null = null): Promise<boolean> {
  const apiKey = process.env.RESEND_API_KEY;
  const from =
    process.env.AUDIT_FROM_EMAIL ||
    "More Booked Consults <audits@morebookedconsults.com>";

  const baseBody = [
    "New lead from morebookedconsults.com",
    "",
    `Name:          ${data.name}`,
    `Email:         ${data.email}`,
    `Website:       ${data.website}`,
    `Mobile:        ${data.phone ?? "n/a"}`,
    `Source:        ${data.source ?? "n/a"}`,
    `Practice type: ${data.practice ?? "n/a"}`,
    `Looking for:   ${data.need ?? "n/a"}`,
    `Market/city:   ${data.market ?? "n/a"}`,
    `Consult value: ${data.worth != null ? "$" + data.worth : "not provided"}`,
  ].join("\n");
  const isFreeSite = (data.source ?? "").startsWith("free-website");
  const subject = isFreeSite
    ? `Free website signup: ${data.name || "unknown"} (${data.practice ?? "n/a"})`
    : `New lead (${data.source || "unknown source"}): ${data.name || "unknown"} (${data.practice ?? "n/a"})`;
  const body = isFreeSite ? `${baseBody}\n\n${freeSiteStatus(data, onboarding)}` : baseBody;

  if (sesConfigured()) {
    try {
      await sesSend({
        from,
        to: [SITE.email],
        replyTo: data.email ? [data.email] : undefined,
        subject,
        text: body,
      });
      return true;
    } catch (err) {
      console.error("[audit] SES email send failed", err);
      return false;
    }
  }

  if (!apiKey) {
    console.info(
      `[audit] email notify -> ${SITE.email} (no RESEND_API_KEY; logging only) ->`,
      data,
    );
    return LOG_ONLY_DELIVERS;
  }

  const res = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: {
      Authorization: `Bearer ${apiKey}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      from,
      to: SITE.email,
      reply_to: data.email,
      subject,
      text: body,
    }),
  });

  if (!res.ok) {
    console.error("[audit] email send failed", res.status, await res.text());
  }
  return res.ok;
}

// Free website signups (Gabe 11-30-2026): the onboarding email goes out
// automatically (lib/freeSiteOnboarding.ts); this tells Gabe whether it did.
function freeSiteStatus(data: AuditSubmission, onboarding: OnboardingResult | null): string {
  const status =
    onboarding === "sent"
      ? "SENT automatically (menu/prices/photos ask + card link). Replies come to this inbox."
      : onboarding === "skipped"
        ? "NOT sent (same email or IP already got one recently). Send it yourself if this is real."
        : "NOT sent (email send failed). Send it yourself.";
  return [
    `Onboarding email: ${status}`,
    `Their card link: ${cardLink(data)}`,
    "You'll get a \"Card on file\" email when they save a card.",
  ].join("\n");
}
