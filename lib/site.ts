// Central site constants — used by metadata, JSON-LD schema, and the audit
// notification. Update the founder LinkedIn URL when the real one is known.
export const SITE = {
  name: "More Booked Consults",
  url: "https://morebookedconsults.com",
  email: "hello@morebookedconsults.com",
  gaId: "G-FS79BPHH7X", // GA4 property, added 2026-09-25
  description:
    "Honest reviews of the software, marketing agencies and partners med spa owners hire, plus free matching.",
  founder: {
    name: "Gabe Meierotto",
    jobTitle: "Founder",
    linkedin: "https://www.linkedin.com/in/gabemeierotto/",
  },
  aestheticHires: "https://aesthetichires.com",
} as const;
