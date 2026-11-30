"use client";
import { useEffect, useState } from "react";

// Small inline countdown for the hero's "Free website offer" pill. Same fixed
// deadline for every visitor (lib/freeSiteOffer.ts OFFER_ENDS). Renders nothing
// until hydration and hides once the offer ends. Styles: .fw-pcd in app/fw.css.
export default function PillCountdown({ ends }: { ends: string }) {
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

  if (now === null || now >= end) return null;
  const left = end - now;
  const pad = (n: number) => String(n).padStart(2, "0");
  const d = Math.floor(left / 864e5);
  const h = Math.floor(left / 36e5) % 24;
  const m = Math.floor(left / 6e4) % 60;
  const s = Math.floor(left / 1e3) % 60;

  return (
    <span className="fw-pcd" aria-hidden="true">
      <span>{d}<i>d</i></span>
      <span>{pad(h)}<i>h</i></span>
      <span>{pad(m)}<i>m</i></span>
      <span>{pad(s)}<i>s</i></span>
    </span>
  );
}
