import type { MarkId } from "@/components/home/ProductMark";

// The free-website offer, in one place. Used by the homepage (app/page.tsx),
// the product page (app/free-website) and the signup page (app/free-website/start).
// Change a number here and every page follows.

// Gabe 11-21: $75 flat per new client. Gabe 11-22: Facebook ads are an
// unadvertised extra, never promised on the page.
export const PER_CLIENT = 75;

// Gabe 11-22: a countdown to a real end date (same for every visitor).
// When it passes, the countdown hides itself; the offer has to really end or change.
export const OFFER_ENDS = "2026-12-31T23:59:59-06:00";
export const OFFER_ENDS_LABEL = "Dec 31";

export const SIGNUP = "/free-website/start/"; // the 4-step form with the ownership checkbox
export const PRODUCT = "/free-website/"; // the product page (nav "Free Website")
export const SAMPLE_URL = "https://glow-aesthetics.morebookedconsults.com/"; // mbc-client-sites, clients/glow-aesthetics

export const usd = (n: number) => "$" + n.toLocaleString("en-US");

// Buyout (Gabe 11-22): optional, after 12 months live, 12x the average monthly
// bill over the last 3 months (so the slow ramp-up months don't count), $2,000 minimum.
export const BUYOUT_MONTHS = 12;
export const BUYOUT_MIN = 2000;
export const BUYOUT_TERMS = `Once it's been live for ${BUYOUT_MONTHS} months, you can buy it outright for 12 times your average monthly bill over the last 3 months, or ${usd(BUYOUT_MIN)}, whichever is more.`;

// Gabe 11-21: keep "free website" with an asterisk that says plainly who owns it.
export const FREE_NOTE = `*Free to you: we build, host and market the site at our cost, on a domain we own, and you pay ${usd(PER_CLIENT)} for each new client it books. If you ever want to own it, you can buy it after ${BUYOUT_MONTHS} months. That part is optional.`;

// Year-one values (the proposal stack plus Lift Lab and Leak Finder from
// /pricing/). Shown crossed out, never charged.
export type IncludedRow = { mark?: MarkId; icon?: string; name: string; d: string; value: number };
export const INCLUDED: IncludedRow[] = [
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
export const TOTAL = INCLUDED.reduce((a, r) => a + r.value, 0);
