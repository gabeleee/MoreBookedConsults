"use client";
import { useEffect, useState } from "react";

// Countdown to the free-website offer's real end date (one fixed deadline for
// every visitor, never a per-visitor timer that resets). The server renders the
// end date as text; the live numbers start after hydration. Hidden once it ends.
// Styles: .fw-cd* in app/home-v3/fw.css.
export default function OfferCountdown({ ends, label }: { ends: string; label: string }) {
  const end = new Date(ends).getTime();
  const [now, setNow] = useState<number | null>(null);

  useEffect(() => {
    const tick = () => setNow(Date.now());
    const first = setTimeout(tick, 0);
    const t = setInterval(tick, 1000);
    return () => {
      clearTimeout(first);
      clearInterval(t);
    };
  }, []);

  if (now !== null && now >= end) return null;
  const left = now === null ? null : Math.max(0, end - now);
  const parts: [string, number | null][] = [
    ["days", left === null ? null : Math.floor(left / 864e5)],
    ["hrs", left === null ? null : Math.floor(left / 36e5) % 24],
    ["min", left === null ? null : Math.floor(left / 6e4) % 60],
    ["sec", left === null ? null : Math.floor(left / 1e3) % 60],
  ];

  return (
    <div className="fw-cd" role="timer" aria-label={`Free website offer ends ${label}`}>
      <p className="fw-cd-k">Free website offer ends {label}</p>
      <div className="fw-cd-row">
        {parts.map(([u, v]) => (
          <span key={u} className="fw-cd-box">
            <b>{v === null ? "--" : String(v).padStart(2, "0")}</b>
            <small>{u}</small>
          </span>
        ))}
      </div>
    </div>
  );
}
