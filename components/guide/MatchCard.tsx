import "./guide-chrome.css";

// Hero card on the older guides and blog posts: sends owners to the free match form on the homepage.
const NEEDS = ["Booking software", "EMR and charting", "Marketing agency", "New website", "Medical director", "Something else"];

export default function MatchCard() {
  return (
    <div className="gx gx-match">
      <b className="gx-match-h">Find 3 vetted vendors for free</b>
      <p>Software, agencies or partners that fit your spa. Tell us what you need and we&apos;ll email you 3 options within 1 business day.</p>
      <div className="gx-match-needs">
        {NEEDS.map((n) => (
          <a key={n} href="/#match">{n}</a>
        ))}
      </div>
      <a className="btn" href="/#match">Get matched free</a>
      <small>Takes about a minute.</small>
    </div>
  );
}
