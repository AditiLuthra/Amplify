# Milestone 12 status

Not part of `CLAUDE.md`'s original build order. A separate "Master Product,
Design & Development Brief" proposed a much larger platform (accounts,
Premium, a Research Portal, Research Connections, Appointment Booking,
medical report management) plus an immersive scroll-story Mission/About
page. Confirmed scope with the product owner before writing anything:
build the Mission page only. The account/portal/premium architecture is
explicitly out of scope here — it needs its own backend, auth, and
payments decision first, which hasn't happened.

```bash
cd trial-finder
python3 -m http.server 8743   # serve the repo root so web/ and data/ resolve
# then open http://localhost:8743/web/mission.html
```

## What was built

`web/mission.html` — a standalone static page with no dependency on the
trial data pipeline. Seven chapters (Curiosity, The Abundance of
Knowledge, Our Belief, The Human Reality, Frustration, Possibility, Our
Mission), each revealed via `IntersectionObserver` as it scrolls into
view. Content lives in one `CHAPTERS` data array, separate from the
reveal/animation code, per the brief's own instruction that this copy
will keep being edited.

Design details:
- Oversized Literata headlines, an animated underline under emphasized
  phrases (CSS `scaleX`, not a width animation), fade/slide-in stat
  blocks and fragment lists.
- Chapter 5's climax: a calm italic quote, then an oversized "BUT HOW?"
  burst on a delayed, bouncier transition — scale and timing carry the
  emotion, no exclamation marks or color tricks.
- Chapter 3's "chaos becoming organized" visual: an abstract SVG scatter
  of dots that resolves into a grid, not literal healthcare iconography.
- A thin scroll-progress rail and a quiet text link back to the main
  app — no built-out nav bar for pages (How It Works, Premium, accounts)
  that don't exist yet.
- The last two chapters pick up the existing `--accent-soft` background
  for the brief's "gradually calmer and more hopeful" mood shift.
- Same font pairing and color tokens as `web/index.html`
  (Literata/Atkinson Hyperlegible, warm-cream/forest palette), pushed
  much larger — cross-page consistency per the brief's own instruction.

## Stats: hedged, not fabricated

The brief asks for integrated statistics in Chapters 2 and 4 but gives no
numbers. Rather than invent precise-sounding figures, used widely-cited,
rounded public figures (clinicaltrials.gov's own registration count,
commonly-cited biomedical-publication and diagnostic-error estimates),
phrased approximately ("500,000+," "an estimated 1 in 20") and flagged in
a code comment as needing a real citation pass before this ships. This
matches both `CLAUDE.md`'s own "never fabricate" rule and the brief's own
Core Product Principle 7 ("Unknown information must never be
fabricated").

## Scope boundary

The brief's manifesto text ends mid-sentence after Chapter 7 ("Chapter"
with nothing following) — built exactly what was given, not an invented
eighth chapter. The much larger Part III architecture (accounts, Premium,
Research Portal, Appointment Booking, Medical Report Management) was not
started; it's a different kind of project (backend, database, auth,
payments) than anything built so far, which has been a static site over a
client-side JSON pipeline by design.

## Verified

- JS syntax check on both `web/mission.html` and the (lightly touched)
  `web/index.html`.
- Playwright: all seven chapters reach `in-view` on scroll in order; the
  scroll-progress rail reaches ~95%+ at the bottom; navigation both
  directions (`index.html` → `mission.html` via the new "Our Mission"
  link, and back via the page's own home link) works; no console errors
  besides the pre-existing benign favicon 404.
- Mobile viewport (390×844): no horizontal overflow, type scales
  correctly.
- `prefers-reduced-motion: reduce`: content still reaches `in-view` (no
  transform/scale, per the CSS media query), so nothing is gated behind
  motion a visitor has disabled.

## Follow-up fix (2026-12-08): "Our Mission" link 404s on the deployed site

The navigation check above was real but incomplete - it only ever hit the
local test server directly at `/web/index.html`, never through
`vercel.json`'s `/` → `/web/index.html` rewrite. On the real deployment,
the browser's visible path stays `/` while `web/index.html`'s content is
served there, so the *relative* `href="mission.html"` link resolved
against `/` (not `/web/`) and 404'd on `/mission.html`. Fixed by making
all three internal nav links (`index.html`'s link to Mission, and
`mission.html`'s two links back) root-absolute (`/web/mission.html`,
`/web/index.html`). See `UI_DECISIONS.md` D22 for the full root cause and
how it was verified against a server that replicates the rewrite.
