#!/usr/bin/env node
// Bill a free-website client for last month's new clients (Gabe 11-30-2026).
// Charges the card they saved at /free-website/card/ ($75 each, PER_CLIENT in
// lib/freeSiteOffer.ts). Stripe emails them the receipt.
//
//   node scripts/bill-new-clients.mjs --email owner@spa.com --clients 3 --month "December 2026"          # preview only
//   node scripts/bill-new-clients.mjs --email owner@spa.com --clients 3 --month "December 2026" --yes    # charge
//   node scripts/bill-new-clients.mjs --list                                                              # who has a card on file
//
// Key: MBC_STRIPE_SECRET_KEY env, else ~/.secrets/mbc_stripe_secret_key.
import { readFileSync } from "node:fs";
import { homedir } from "node:os";

const PER_CLIENT = 75; // keep in sync with lib/freeSiteOffer.ts

const args = process.argv.slice(2);
const arg = (k) => {
  const i = args.indexOf(`--${k}`);
  return i >= 0 ? args[i + 1] : undefined;
};
const flag = (k) => args.includes(`--${k}`);

const KEY = process.env.MBC_STRIPE_SECRET_KEY || readFileSync(`${homedir()}/.secrets/mbc_stripe_secret_key`, "utf8").trim();

async function stripe(method, path, params = {}) {
  const body = new URLSearchParams(Object.entries(params).filter(([, v]) => v !== undefined).map(([k, v]) => [k, String(v)]));
  const qs = body.toString();
  const res = await fetch(`https://api.stripe.com/v1/${path}${method === "GET" && qs ? `?${qs}` : ""}`, {
    method,
    headers: { Authorization: `Bearer ${KEY}`, ...(method === "POST" ? { "Content-Type": "application/x-www-form-urlencoded" } : {}) },
    body: method === "POST" ? qs : undefined,
  });
  const json = await res.json();
  if (!res.ok) throw new Error(`Stripe ${method} ${path}: ${json.error?.message ?? res.status}`);
  return json;
}

if (flag("list")) {
  const { data } = await stripe("GET", "customers", { limit: 100 });
  const withCard = data.filter((c) => c.invoice_settings?.default_payment_method);
  if (!withCard.length) console.log("No customers with a card on file yet.");
  for (const c of withCard) console.log(`${c.name ?? "?"}  <${c.email}>  saved ${c.metadata?.card_saved_at?.slice(0, 10) ?? "?"}`);
  process.exit(0);
}

const email = arg("email")?.toLowerCase();
const clients = Number(arg("clients"));
const month = arg("month");
if (!email || !Number.isInteger(clients) || clients < 0 || !month) {
  console.error('Usage: --email <owner email> --clients <n> --month "<Month YYYY>" [--yes]   or   --list');
  process.exit(1);
}

const { data } = await stripe("GET", "customers", { email, limit: 1 });
const c = data[0];
if (!c) throw new Error(`No Stripe customer with email ${email}. Did they save a card at /free-website/card/?`);
if (!c.invoice_settings?.default_payment_method) throw new Error(`${c.name} <${email}> has no card on file yet.`);

const total = clients * PER_CLIENT;
console.log(`${c.name} <${email}>: ${clients} new client${clients === 1 ? "" : "s"} in ${month} × $${PER_CLIENT} = $${total}`);
if (clients === 0) {
  console.log("Nothing to charge.");
  process.exit(0);
}
if (!flag("yes")) {
  console.log("Preview only. Add --yes to charge the card.");
  process.exit(0);
}

const inv = await stripe("POST", "invoices", {
  customer: c.id,
  collection_method: "charge_automatically",
  auto_advance: "false",
  description: `Free website: new clients booked in ${month}`,
  "metadata[month]": month,
  "metadata[clients]": clients,
});
await stripe("POST", "invoiceitems", {
  customer: c.id,
  invoice: inv.id,
  amount: total * 100,
  currency: "usd",
  description: `${clients} new client${clients === 1 ? "" : "s"} in ${month} × $${PER_CLIENT}`,
});
await stripe("POST", `invoices/${inv.id}/finalize`);
const paid = await stripe("POST", `invoices/${inv.id}/pay`);
console.log(`Invoice ${paid.number ?? paid.id}: ${paid.status}, $${(paid.amount_paid / 100).toFixed(2)} charged. Receipt: ${paid.hosted_invoice_url}`);
