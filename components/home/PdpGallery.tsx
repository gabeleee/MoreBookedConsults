"use client";
import { useEffect, useRef, useState, type ReactNode } from "react";

// Product-page style gallery for the v4 homepage: one big slide with a caption
// title, a row of thumbnails, arrows. Slides are rendered on the server and
// passed in, this only switches which one shows. Styles: .pg-* in app/free-website/pdp.css.
export type Slide = { key: string; title: string; sub: string; thumb: ReactNode; node: ReactNode };

export default function PdpGallery({ slides }: { slides: Slide[] }) {
  const [i, setI] = useState(0);
  const row = useRef<HTMLDivElement>(null);
  // Keep the active thumbnail in view when the arrows move past the edge.
  useEffect(() => {
    const el = row.current?.children[i] as HTMLElement | undefined;
    const r = row.current;
    if (el && r) r.scrollTo({ left: el.offsetLeft - r.offsetLeft - r.clientWidth / 2 + el.clientWidth / 2, behavior: "smooth" });
  }, [i]);
  const go = (n: number) => setI((n + slides.length) % slides.length);
  const s = slides[i];
  return (
    <div className="pg">
      <div className="pg-cap">
        <b>{s.title}</b>
        <span>{s.sub}</span>
      </div>
      <div className="pg-main">
        {slides.map((x, n) => (
          <div key={x.key} className={`pg-slide${n === i ? " on" : ""}`} aria-hidden={n !== i}>
            {x.node}
          </div>
        ))}
      </div>
      <div className="pg-row">
        <button type="button" className="pg-arrow" aria-label="Previous" onClick={() => go(i - 1)}>
          ‹
        </button>
        <div className="pg-thumbs" ref={row}>
          {slides.map((x, n) => (
            <button key={x.key} type="button" className={`pg-thumb${n === i ? " on" : ""}`} aria-label={x.title} onClick={() => setI(n)}>
              {x.thumb}
            </button>
          ))}
        </div>
        <button type="button" className="pg-arrow" aria-label="Next" onClick={() => go(i + 1)}>
          ›
        </button>
      </div>
    </div>
  );
}
