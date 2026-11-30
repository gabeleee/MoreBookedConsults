// Minimal Stripe REST client for the free-website card-on-file flow (SERVER ONLY).
// Env: MBC_STRIPE_SECRET_KEY, the restricted live key for the "More Booked Consults"
// Stripe account (Customers, Checkout Sessions, Setup Intents, Invoices write).
// Without it the card routes answer 503 and the page says to reply to Gabe's email.

export function stripeConfigured(): boolean {
  return Boolean(process.env.MBC_STRIPE_SECRET_KEY);
}

type Params = Record<string, string | number | undefined>;

export async function stripe<T = Record<string, unknown>>(method: "GET" | "POST", path: string, params: Params = {}): Promise<T> {
  const body = new URLSearchParams();
  for (const [k, v] of Object.entries(params)) if (v !== undefined && v !== "") body.append(k, String(v));
  const qs = body.toString();
  const url = `https://api.stripe.com/v1/${path}${method === "GET" && qs ? `?${qs}` : ""}`;
  const res = await fetch(url, {
    method,
    headers: {
      Authorization: `Bearer ${process.env.MBC_STRIPE_SECRET_KEY}`,
      ...(method === "POST" ? { "Content-Type": "application/x-www-form-urlencoded" } : {}),
    },
    body: method === "POST" ? qs : undefined,
    cache: "no-store",
  });
  const json = (await res.json()) as T & { error?: { message?: string } };
  if (!res.ok) throw new Error(`Stripe ${method} ${path}: ${json.error?.message ?? res.status}`);
  return json;
}
