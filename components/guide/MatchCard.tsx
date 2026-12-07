import "./guide-chrome.css";

// Hero card on the older guides and blog posts: sends owners to the free match form on the homepage.
const NEEDS = ["Booking software", "EMR and charting", "Marketing agency", "New website", "Medical director", "Something else"];

export default function MatchCard() {
  return (
    <div className="gx gx-match">
      <b className="gx-match-h">Get matched with 3</b>
      <p>Tell us what your med spa needs, and we&apos;ll introduce 3 vetted options that fit. Free for owners.</p>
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
