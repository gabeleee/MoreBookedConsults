"use client";
import { useEffect, useState } from "react";
import { LineIcon } from "@/components/LineIcon";

type State = { s: "loading" } | { s: "ok"; card: string } | { s: "error" };

export default function CardDone() {
  const [st, setSt] = useState<State>({ s: "loading" });

  useEffect(() => {
    const id = new URLSearchParams(window.location.search).get("session_id") ?? "";
    fetch("/api/card-setup/confirm/", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ session_id: id }),
    })
      .then((r) => r.json() as Promise<{ ok: boolean; card?: string }>)
      .then((d) => setSt(d.ok ? { s: "ok", card: d.card ?? "" } : { s: "error" }))
      .catch(() => setSt({ s: "error" }));
  }, []);

  return (
    <div className="form-card demo-form is-done">
      <div className="fs-done">
        <span className="fs-done-ic" aria-hidden="true">
          <LineIcon name={st.s === "error" ? "alert" : st.s === "ok" ? "check" : "card"} />
        </span>
        {st.s === "loading" && <h3>Checking with Stripe…</h3>}
        {st.s === "ok" && (
          <>
            <h3>Card saved. Nothing was charged.</h3>
            {st.card && <p>{st.card} is on file.</p>}
            <p>You&apos;ll only be charged on the 1st for new clients your site booked the month before.</p>
            <p>Gabe will email you when your site is ready to review.</p>
          </>
        )}
        {st.s === "error" && (
          <>
            <h3>We couldn&apos;t confirm your card</h3>
            <p>If you finished on Stripe&apos;s page, it&apos;s probably fine. Reply to Gabe&apos;s email and he&apos;ll check.</p>
          </>
        )}
      </div>
    </div>
  );
}
