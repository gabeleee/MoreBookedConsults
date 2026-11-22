"use client";
import { useEffect, useState } from "react";

// Sticky buy bar for the v4 homepage: appears once the main button has scrolled
// out of view (watches #pdp-buy). Styles: .psb-* in app/free-website/pdp.css.
export default function PdpStickyBar({ href, was }: { href: string; was: string }) {
  const [show, setShow] = useState(false);
  useEffect(() => {
    const el = document.getElementById("pdp-buy");
    if (!el) return;
    const io = new IntersectionObserver(([e]) => setShow(!e.isIntersecting && e.boundingClientRect.top < 0));
    io.observe(el);
    return () => io.disconnect();
  }, []);
  return (
    <div className={`psb${show ? " on" : ""}`} aria-hidden={!show}>
      <div className="wrap psb-in">
        <p className="psb-trust">
          Live in 14 days
          <br />
          No setup fee or contract
          <br />
          Pay per new client
        </p>
        <p className="psb-price">
          <b>Free Website</b>
          <span>
            $0 <s>{was}</s>
          </span>
        </p>
        <a className="psb-btn" href={href} tabIndex={show ? 0 : -1}>
          Get my free website
        </a>
      </div>
    </div>
  );
}
