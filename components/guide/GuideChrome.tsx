import chrome from "@/lib/guide-chrome.json";
import "./guide-chrome.css";

// Same note bar, header and footer as the static buyer's guide pages.
// The markup comes from lib/guide-chrome.json, written by guide-src/export_live.py,
// so the Next.js pages (blog, older guides, free tools) never drift from the guide.
export function GuideNote() {
  return <div className="gx" dangerouslySetInnerHTML={{ __html: chrome.note }} />;
}

// The wrapper div is the sticky element (a direct child of <body>), so the bar stays on top while scrolling.
export function GuideHeader() {
  return <div className="gx gx-sticky" dangerouslySetInnerHTML={{ __html: chrome.header }} />;
}

export function GuideFooter() {
  return <div className="gx" dangerouslySetInnerHTML={{ __html: chrome.footer }} />;
}
