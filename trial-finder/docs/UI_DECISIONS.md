# UI decisions log

Pre-Milestone-6 decisions, made deliberately before any UI code exists so the
choices aren't biased by whatever gets built first. Each entry: the question,
options considered, the choice, and why. Revisit here if a later milestone
finds a decision doesn't hold up — don't silently override it in code.

---

## D1 — Where do Job 1 and Job 2 live?

**Question:** Job 1 (find a trial to enroll in, R1–R4) and Job 2 (stay
informed on a disease, R8) have distinct success metrics in the PRD (§7).
Does the UI give them separate destinations, or one surface?

**Options considered:**
- A — Two separate surfaces (explicit "Find a Trial" / "Disease Landscape" tabs)
- B — Landscape strip above results (one page, persistent stat strip above the ranked list)
- C — One view that mode-shifts (intake infers intent, same view reshapes)

**Decision: B — Landscape strip above results.**

One surface. Every search opens with a compact, persistent summary (e.g.
"501 trials · 62 recruiting · 243 completed · 21 flagged") sitting above the
ranked results list — always visible, never a separate destination a user has
to choose between up front.

**Why:** avoids A's cost (searching the same condition twice if intent shifts
mid-session) and C's cost (fuzzy intent inference, messier metric
instrumentation per PRD §7's job split). Landscape context is free even for a
Job-1 user, and nobody has to declare their intent before seeing anything.

**Open follow-on to watch:** a Job-2-only user (not ready to search, just
watching) still lands in a search-shaped page rather than a landscape-shaped
one. If usage data later shows this reads wrong for pure Job-2 sessions,
revisit — don't just add a mode-switch on top without coming back here.

---

## D2 — UI stack (Milestone 6)

**Question:** `CLAUDE.md` explicitly left the UI stack "undecided... do not
scaffold it ahead of the milestone that needs it." Milestone 6 is that
milestone.

**Options considered:**
- A — A framework (React/Next or similar) with a build step
- B — A static page: plain HTML/CSS/vanilla JS, no framework, no build step
- C — Reuse the diagnostic Artifact viewer's approach (same idea as B, just
  published as a Claude Artifact instead of repo files)

**Decision: B — static HTML/CSS/vanilla JS, no build step**, with an
Artifact publish of the same file for interactive preview (not a
replacement for the repo files — belt and suspenders, not option C alone).

**Why:** Phase 1 is explicitly client-side-only (PRD R1b — "nothing leaves
the device," no server, no auth). A static page that reads the pipeline's
own JSON output needs nothing a framework would add — no routing, no
server state, no build pipeline to maintain. This also matches the
project's own established pattern: `scripts/` is stdlib-only Python with
no dependencies "so ... scripts run anywhere without an install step"
(`CLAUDE.md`). A framework becomes worth its cost once Phase 2 introduces
real server state (R1 progressive intake persisted server-side, contact
template generation, matching across many conditions) — revisit then, not
now.

---

## D3 — Oversight flag display for the "undetermined" status (Milestone 6)

**Question:** Milestone 4 found TAG 5 produces three outcomes, not two:
confirmed `flagged` (27.5% of the corpus), confirmed `not_flagged` (1.6%),
and `undetermined` (70.9% — could reach the 4-of-8 threshold once TAG 6 and
a body-system taxonomy exist, but isn't confirmed either way yet). The
published rubric (`TAGGING_SPEC_v0.5.md` §3 TAG 5) only describes two UI
states ("≥4: show the label" / "<4: no label"). `docs/oversight_flag_brief.md`
§1 flagged this as open, pending this number.

**Options considered:**
- A — Treat `undetermined` the same as `not_flagged` (show nothing)
- B — Treat `undetermined` the same as `flagged` (show the warning label)
- C — A third, distinct, low-key state: facts panel always shown (per
  spec, unconditionally), a confirmed-flagged verdict badge only for
  `flagged`, and a quiet, separate note for `undetermined` that says
  plainly that the check is incomplete — not a warning, not a clean bill

**Decision: C.**

**Why:** A silently hides the real possibility that 70.9% of trials might
belong in the 27.5% once more data exists — exactly the false-negative
direction P1 says costs more than a false positive. B would put a warning
label on 7 of 10 trials in this corpus, most of which are ordinary small
academic studies (per `CLAUDE.md`'s own calibration note) — that's alarm
fatigue dressed as safety, and it's the specific harm `docs/oversight_flag_brief.md`
§2 already exists to avoid. C keeps the facts panel honest and
unconditional (nothing is hidden), reserves the verdict language the spec
mandates for the cases it's actually confirmed for, and names the
uncertainty instead of resolving it either direction. Revisit once TAG 6 /
a body-system taxonomy exist and `undetermined` mostly resolves to one of
the other two.

---

## D4 — "Sort by how promising" (declined), evidence-level sort (built)

**Question:** Requested directly during Milestone 6: sort trials by how
promising the therapy is, and flag dicey sponsors / unproven pay-to-enroll
therapies (stem cell clinics named as the motivating example).

**The oversight-flagging half was already built** — TAG 5 / `UI_DECISIONS.md`
D3, and the stem-cell-clinic scenario is the literal case its criteria
cite (ISSCR guidelines, FDA warnings). The gap is that criterion 1
("participants pay") needs TAG 6, not yet built — motivation to prioritize
Milestone 7 next, not a new decision.

**The "promising" half was declined**, not built. `PRD_trial_finder.md`
Non-goal §4.2 ("we do not rank trials by likelihood of benefit — we cannot
know this") already covers this, and §5.3 already explains why: there's no
honest computable signal, the spec's own results-framing rule says an LLM
summarizing outcome tables "will sometimes call a failed trial promising,"
and the PRD's risk table names "false hope" as a High-severity risk with
"no ranking by benefit" as its stated mitigation. Confirmed this with the
product owner rather than assuming the non-goal still held — see PRD
versioning 0.7.

**Built instead: evidence-level sort.** A toggle between "Lowest burden
first" (the existing default) and "Most evidence first" — the latter
sorts by TAG 1's phase ladder (`EARLY_PHASE1` → ... → `PHASE4`), which the
spec already frames as an evidence-accumulation order ("Large-scale
confirmation... more evidence stands behind the treatment at this stage
than at any earlier one"), never a benefit claim.

**One subtlety worth naming.** Trials with no FDA phase (`NA` — normal for
behavioral, device, and observational studies) aren't placed at the bottom
of the evidence sort. The spec is explicit that `NA` "is not a quality
signal," so ranking them last would visually assert the opposite of what
the spec says is true. They're shown in their own labeled group below the
phased trials instead, with a one-line note saying why — a separate fact,
not a lower rank.

---

## D5 — "Common signs of a predatory trial" tips content (raised 2026-10-20)

**Question:** Following D4, the oversight rubric (TAG 5) still only catches
what's computable from structured fields and TAG 6, and can't catch a
scientifically-unvalidated therapy run with clean oversight (an FDA-reviewed,
multi-site, DMC-monitored trial testing something speculative). Raised
directly: a static "tips/warnings" section teaching patients to recognize
predatory patterns themselves, reviewed twice a year. Where should it live?

**Options considered:**
- A — Standalone tab/page (a separate destination, closer to a FAQ/help page)
- B — Linked from the oversight panel (a small link next to each trial's
  facts panel, pointing at one shared section)
- C — Both: a teaser from the oversight panel plus a fuller standalone page

**Decision: B.** Confirmed directly rather than assumed, given D1's "one
surface" precedent would otherwise seem to argue against any new tab.

**Why this doesn't repeat D1's problem.** D1 was about not splitting Job 1
and Job 2 into two destinations a user has to choose between *before seeing
anything*. This is different in kind: one shared, reusable explainer,
surfaced contextually at the exact moment a user is already looking at
oversight information, never a page someone has to find on their own. No
new navigation, no URL, no choice to make up front — an inline `<details>`
block (same pattern as "More about this trial") anchored once in the page,
linked to from every card's oversight note.

**Scope boundary, same reasoning as TAG 5 and D4.** Content stays procedural
and financial (cost, evidence type, who's administering, oversight status) —
never a claim that a specific therapy modality doesn't work. That line is
what keeps this consistent with Non-goal §4.2/§4.3; "stem cell clinics
charging patients and relying on testimonials instead of published data" is
a pattern fact, not a verdict on stem cell therapy itself. Sourced from
ISSCR's patient handbook and FDA consumer guidance (both already the
implicit basis for TAG 5's own criteria per D4) — see citations in the page
itself.

**Maintenance:** a manually-edited static block, reviewed twice a year per
the request — no new mechanism needed, consistent with D2's no-build-step
stack. A "last reviewed" date is shown in the content itself so staleness is
visible rather than silently assumed-current.

---

## D6 — Real intake (R1/R1b), replacing the hardcoded example patient

**Question:** Every trial card's Tier A exclusion was baked at pipeline
time against one hardcoded example patient (30F, no prior surgery) passed
via `tag_trials.py --patient-*` CLI flags — not a real visitor's own
profile. R1 (structured intake) and R1b (local-only patient profile)
were speced but never built. How should real intake work, given Phase 1's
"nothing leaves the device" boundary?

**Options considered:**
- A — Keep Tier A exclusion server/pipeline-side; regenerate the tagged
  JSON per visitor profile (requires a server — Phase 2, out of scope)
- B — Expose the raw structured eligibility fields
  (`minimumAge`/`maximumAge`/`sex`/`healthyVolunteers`) per trial in the
  tagged JSON, unevaluated, and recompute Tier A exclusion **live in the
  browser** against whatever profile the visitor enters
- C — Client-side intake UI only, still evaluated against the one baked
  example profile (cosmetic form, no real effect)

**Decision: B.**

**Why:** A needs a server, which is exactly the Phase 1/Phase 2 boundary
R1b already drew ("nothing leaves the device," `UI_DECISIONS.md` D2). C
would be a form that does nothing — worse than not building it, since it
implies personalization that isn't real. B keeps everything client-side:
`tag_trials.py` now also emits an `eligibility_raw` field per trial (the
same four fields `tier_a_exclusion` was already computed from, just not
re-evaluated), and `web/index.html` carries a JS port of
`tier_a_exclusion()`/`parse_age_to_years()` — same logic, same reasons
text, verified to produce identical results to the Python original on
this corpus (spot-checked age/sex/healthy-volunteer mismatches against
known records).

**Placement, per R1b's progressive-disclosure requirement:** a collapsed
`<details>` panel ("Tell us about yourself (optional)") right below the
landscape strip, not a blocking modal or a separate screen before results
show — consistent with D1's "nobody has to declare intent before seeing
anything." Three fields only: age, sex, healthy-volunteer status — the
exact three Tier A already uses. The free-text attributes from
`reports/persona_field_categorization.md` (prior surgery, fertility
intent, anemia severity) are **not** in this panel; they'd feed Tier B/C,
which isn't wired into the UI yet (Milestone 7 status: only 10/501 records
have Stage 3 structuring) — adding fields that don't affect anything yet
would be the same "cosmetic form" problem option C had.

**Storage and disclosure:** `localStorage`, one JSON blob, wrapped in
try/catch (private browsing, blocked storage). The panel states plainly,
every time it's open, that this never leaves the browser and is lost on
clearing data or switching devices — R1b's own requirement, not a new
decision.

**Default behavior preserved:** with no saved profile, every card still
renders exactly as before (the baked example-persona result) — a first-time
visitor sees the same thing Milestone 6 already shipped, personalization is
additive, not a precondition for seeing anything.

---

## D7 — Shortlist + export (R9), and the confirm-step it unblocked

**Question:** R9 ("save trials; export a physician-ready file") was speced
but never built. Building it also directly answers
`oversight_flag_brief.md` §4's confirm-step question, which was explicitly
blocked on shortlisting not existing yet — "nothing to decide here until
R9 exists to attach a confirm step to" (this doc's own D6 entry said as
much).

**Decision:** Client-side only, same storage model as R1b (`localStorage`,
nothing transmitted). A "☆ Save for later" / "✓ Saved" toggle on every
visible card; a shortlist bar (count + "Download for your doctor") that
only appears once something's saved. Export is a self-contained static
HTML file — no app JS inside it, so it's genuinely something to hand to a
clinician (PRD G2), not an export of our interface. Each entry: title,
NCT ID + link, phase, placebo exposure, intervention category, brief
summary, oversight status, cost status — the same facts already on the
card, not new content.

**The confirm step, resolved:** saving a flagged trial (`tag5_oversight.status
=== "flagged"`) triggers one `window.confirm()` with the brief's own
proposed copy: *"You're saving a trial flagged on N of 8 oversight
criteria. Save anyway?"* Cancel just declines the save — the trial stays
fully visible and nothing else changes, preserving G7. This is a
simplification of the brief's exact proposal (native `confirm()` only
offers OK/Cancel, not the brief's suggested [Save]/[Learn more first]
button pair) — judged not worth a custom modal for a two-button decision;
revisit if usage data says otherwise.

**Scope boundary:** no multi-condition support (there's only one condition's
data to save from), and no "shared list" or server sync — purely a local
list of NCT IDs re-joined against `allData` at export time.

**Bug caught by testing, not inspection:** the shortlist bar's own CSS
(`display: flex`) silently overrode its `hidden` attribute — same
specificity, author rule wins, so it rendered even when JS had correctly
set `hidden`. Found by asserting `is_hidden()` in a real browser rather
than trusting the attribute was being respected; fixed with an explicit
`.shortlist-bar[hidden] { display: none; }` override. Worth remembering
for any future element that combines the native `hidden` attribute with
its own `display` override.

---

## D8 — Multi-condition support: a fixed picker, not free-text search

**Question:** The page was hardcoded to one condition (uterine fibroids).
R1's "describe disease and current condition" implies real search. What's
actually buildable in Phase 1?

**Options considered:**
- A — Free-text condition search, fetching + tagging on demand
- B — A picker among a small, fixed set of conditions, each pre-fetched
  and pre-tagged ahead of time by actually running
  `fetch_trials.py`/`tag_trials.py`

**Decision: B.**

**Why:** A needs a live backend - fetching from ClinicalTrials.gov and
running the full tagging pipeline (TAG 1-6, Tier A) takes real time and
can't happen client-side in response to a keystroke, which is exactly the
Phase 1 "nothing leaves the device, no server" boundary again (same
reasoning as D6). B stays genuinely client-side: each condition's data is
a real, already-tagged static JSON file, same as the original uterine
fibroids one. Added a second condition, endometriosis (959 records,
fetched and tagged for real, not fixture data) to prove the picker
actually swaps datasets rather than just relabeling the same one.

**Real finding from adding it:** endometriosis's TAG 5 flagged rate is
50.4% (483/959), nearly double uterine fibroids' 27.5% (Milestone 4).
Not investigated further here (out of scope for a UI change) but worth
the spec/product owner knowing before assuming the 27.5% baseline
generalizes across conditions.

**Shortlist/export, revised to make this safe:** R9 (D7) originally stored
bare NCT IDs and re-joined against whichever condition's data happened to
be loaded - correct only when exactly one condition ever loads. Changed to
store full trial snapshots at save time, so a trial saved under one
condition survives switching to another and still exports correctly. A
test proved the gap this fixes: saving under uterine fibroids, switching
to endometriosis, saving again, and exporting now correctly includes both,
verified by content-matching the export file.

**Scope boundary:** still no free-text search, no "add your own condition,"
and the patient profile (R1b) and shortlist (R9) are both intentionally
condition-independent - they're about the person, not the search.

---

## D9 — Contact templates (R10): mailto, not sending on the user's behalf

**Question:** R10 was speced (Template A "Am I a fit?", Template B "Keep me
posted," with explicit constraints) but never built. How to implement
"the user copies the text and sends it from their own email client"
without a backend?

**Decision:** `tag_trials.py` now resolves a `contact` field per trial
(first entry with an email, `centralContacts[]` then `locations[].contacts[]`
— checked against the real corpus: `PRINCIPAL_INVESTIGATOR`/`SUB_INVESTIGATOR`
entries often have a name but no email, so "first contact" alone would
silently pick an unreachable one on real records). 143/501 uterine
fibroids records and the equivalent share of endometriosis resolve to a
real contact; the rest show R10's own fallback ("no contact is listed...
see the full listing") rather than a fabricated route.

Each card's "more" details gets a `mailto:` link (prefilled subject +
body, opens the visitor's own configured email client) plus a "Copy
text" button (clipboard, with a manual-select fallback for browsers
without Clipboard API access) - two ways to get the same text into an
email the visitor sends themselves, never sent by this product.

**Trigger logic, per spec, verified against real records in all four
branches:** Template A alone when `overall_status === "RECRUITING"` and
not hesitant; Template B alone when not recruiting; **both together**
when recruiting but early-phase (`EARLY_PHASE1`/`PHASE1`) or high-burden
(rank ≥ 4) - confirmed on a real record that hits this exact combination,
not just reasoned about in the abstract.

**Constraints already in the spec, not new decisions, confirmed in the
implementation:** never "I qualify," never prefilled with intake-panel
(R1b) answers, one trial at a time (no bulk-contact UI exists to misuse).

---

## D10 — Filtering (R4's remaining dimension), and why cost isn't one

**Question:** R4 names five filter/sort dimensions: burden, placebo
probability, cost, oversight, recency. Burden and evidence (a proxy for
recency of research stage, not record freshness) already have sort
toggles. The other three had neither sort nor filter.

**Decision:** Added filter checkboxes (not sort — these are binary
hide/show, not orderings) for oversight ("Flagged trials"), placebo
("Trials with placebo risk"), and recency ("Records not updated in 2+
years" — `tag4_status.record_out_of_date`). **Deliberately no cost
filter**: `tag6_cost.status` is `"not_stated"` on every single record in
both corpora (Milestone 7's real finding, unchanged since). A filter
checkbox that can never remove a single trial is the same non-functional-
control problem D6 and D8 already named and avoided — building it now
would imply a capability that doesn't exist. Revisit once some corpus
actually resolves a cost status.

**`tag2_placebo` gained a `has_placebo` boolean** (`tag_trials.py`) rather
than the UI string-matching the existing label text — a label is
copy, not data, and matching against it would break the moment the
copy changes for an unrelated reason.

**Real finding from checking the distribution before building the UI:**
73.7% of the uterine fibroids corpus (369/501) is `record_out_of_date`
(no update in 2+ years) — a strikingly high share. Not a bug (verified
the field's own logic in Milestone 2/4), but worth the product owner
knowing: a staleness filter this aggressive-sounding will remove nearly
three-quarters of the corpus if used alone.

**Composability and scope:** filters apply on top of (never instead of)
the existing Tier A/TAG4 structured exclusion — a trial hidden by a
filter is a completely different thing from a trial in the "not shown
above" drawer (R6), and filters never add to that drawer. Filter state is
session-only (not `localStorage`) — unlike the patient profile (R1b) and
shortlist (R9), there's no "losing something real" cost to resetting on
reload, and persisting it would be unrequested scope.

---

## D11 — Surface TAG 1's phase explanation (found via a live screenshot, not a planned milestone)

**Finding:** The product owner spotted a real trial in production — an
esketamine trial for postoperative endometriosis pain, Phase 4, 50%
placebo arm — whose phase pill just said **"Already approved,"** with no
context, right next to "You may receive a placebo (about 50%)." Read on
its own, that reads as "this is proven to work," when what `PHASE4`
actually means (per `TAGGING_SPEC_v0.5.md`'s own table) is that the
underlying drug is approved *for something* — esketamine is approved for
treatment-resistant depression, not this use — and this trial exists
*because* that's still unproven for this condition, hence the placebo arm.
`tag1_phase()` has always computed an `explanation` field for exactly this
("Studies a treatment already on the market, usually for long-term or
real-world effects") — it was simply never rendered anywhere, for any
phase, since Milestone 2. Not a new bug from this session's work; a
pre-existing gap this screenshot happened to surface.

**First fix (insufficient):** the phase pill gained the explanation as a
native `title` (hover, desktop), plus an explicit "What '{label}' means:
..." line in "More about this trial." Shipped, verified in a desktop
browser against the exact record — and wrong-sized for how this product
is actually used. The product owner hit the *identical* confusion again
immediately after, on a phone, looking at the collapsed card: `title`
doesn't exist on touch, and nobody taps "More about this trial" before
forming a first impression. A fix that only helps once you've already
gone looking for more context doesn't help with a pill that's misleading
at a glance — the whole problem.

**Actual fix:** changed the always-visible pill text itself, no
interaction required. `TAGGING_SPEC_v0.5.md`'s own `PHASE4` row changed
from **"Already approved"** to **"Already approved (for other uses)"**,
with the explanation sharpened to say directly what was previously only
implied. Reverified on the same record (`NCT07881562`), this time
confirming the pill text alone, collapsed, no hover, no tap, already says
the disambiguating thing.

**Second round, same lesson:** the product owner saw this live and said
plainly it still wasn't clear, and named the word they wanted:
**"repurposing."** `PHASE4`'s label became **"Repurposing an FDA-approved
drug,"** explanation: *"This drug is already FDA-approved and sold for a
different use. This trial is testing whether it also works for this one
— that's exactly why there's a placebo or comparison group: it isn't
proven for this condition yet."* Same spec-plus-code pairing as the first
round (`TAGGING_SPEC_v0.5.md`'s `PHASE4` row and `tag_trials.py`'s
`PHASE_LABELS`/`PHASE_EXPLANATIONS` changed together). Two rounds past the
original gap is the actual count here — the product owner's own wording
was the thing that finally landed it, not a third guess of our own.

**Why this one became the actual fix and the hover/expand version
didn't:** this product's own screenshots, across this entire session,
are consistently phone-shaped. Designing a safety-relevant disambiguation
to depend on hover was never going to hold up — worth remembering for any
future case like this: if the fact matters enough to clarify, it belongs
in the string that's always on screen, not behind an interaction.

---

## D12 — Exclusion-concept keyword flags on the intake panel, and dropping the intro paragraph

**Request:** the product owner, reacting to a hand-annotated screenshot,
asked for three things: drop the intro paragraph entirely; expand the
intake panel past age/sex/healthy-volunteer into more of what actually
drives exclusion; and do it from real data ("brainstorm the top 10
exclusion criterias... is diabetes one of them?"), not a guess.

**Intro paragraph:** removed outright from `web/index.html`. Checked
first whether anything it said was load-bearing — the `.disclaimer`
paragraph at the bottom already covers the same ground ("we don't tell
you whether you qualify, always check with the trial team"), so nothing
was lost.

**Why this can't be a Tier A exclusion field:** age, sex, and
healthy-volunteer status are the only patient facts this product can
safely hard-filter on, because they're the only ones that arrive as
*structured fields* from the ClinicalTrials.gov API (`eligibility_raw`).
Everything the product owner actually wants — diabetes, prior surgery,
kidney disease — only exists as free text inside `eligibilityCriteria`,
and `TAGGING_SPEC_v0.5.md` §5.2 is explicit that text-derived signals
**downrank, never hide** (the asymmetric cost in play: wrongly hiding a
trial someone could actually join is worse than showing one they'll later
rule out themselves). So this had to be a new kind of control, not an
extension of the existing Tier A intake fields — confirmed with the
product owner before building ("Yes, build it").

**What it actually is:** a checklist of up-front concerns
(`#intake-concerns`, 11 items) saved onto the local patient profile
(`concerns: []` in `tf_patient_profile_v1`) alongside age/sex/HV. Each
trial's `exclusion_keyword_flags` (new field, `tag_trials.py`) is a
`{concept_key: verbatim_criterion}` map built by reusing Milestone 7's
`parse_eligibility.stage1_split`/`stage2_atomize` (split out the
Exclusion Criteria section, atomize it, regex-match each atomic criterion
against each concept) — deliberately *not* the full Tier B/C structuring
(no qualifiers, no thresholds; that still needs the LLM stage this
project doesn't have a key for). When a trial's flags intersect the
patient's saved concerns, the card shows a **"Worth asking about"** note
— directly on the collapsed card, not inside "More about this trial",
per the D11 lesson that a disambiguation gated behind an interaction
doesn't reach anyone glancing at a card. The note is explicit about its
own limits: *"A keyword match, not a confirmed exclusion — the exact
wording may not apply to you."* The trial is never removed from the list
regardless of a match; verified with Playwright (checking/unchecking a
concern leaves the rendered card count unchanged).

**The 11 concepts, and why these:** rather than guess, pulled real
frequency data from Milestone 7's already-atomized uterine fibroids
eligibility output (3,754 atomic criteria) before picking anything.
Pregnancy was the clear majority concern (7.6% of criteria); diabetes,
specifically asked about, was comparatively rare (1.1%) but included
anyway per explicit confirmation ("All 10 listed, including diabetes").
Final list: pregnancy, diabetes, cancer/malignancy, prior surgery, kidney
disease, allergy/hypersensitivity, liver disease, breastfeeding, bleeding
disorder/blood thinner use, heart disease, psychiatric/mental health
condition.

**False-positive check before shipping:** this session already has two
known false-positive regex bugs on record (`"fee"` matching inside
"breast-**fee**ding" for TAG6, `"ultrasound"` over-matching for TAG3) —
so the three riskiest new patterns (`heart`, `depression`, `lactat`) were
each checked against the real 3,754-criterion corpus for spurious matches
before shipping. All three came back clean.

**Bug found by testing, not inspection — fixed before shipping:** running
the Playwright check surfaced a real atomization gap. A small share of
records (23/492 in the uterine fibroids corpus, ~4.7%) have no bullets or
line breaks between exclusion items at all, so `stage2_atomize` returns
the *entire* exclusion section as a single "atomic" criterion. On one
such record (`NCT07474688`), checking both "Pregnancy" and "Cancer or
other malignancy" rendered the *same* run-on block of unrelated text
twice, once under each header — worse than the underlying atomization
limitation on its own. Fixed by grouping `exclusion_keyword_flags` entries
by their verbatim text in `renderCard()` before rendering, so concepts
that resolve to the same blob (whether a genuine single compound
sentence, e.g. "pregnant or breastfeeding," or an unsplit run-on) show
one combined-label entry instead of repeating the text per concept. This
does not fix `stage2_atomize`'s underlying inability to split
bullet-less exclusion text — that's a known, pre-existing Milestone 7
limitation, still correctly scoped out until the LLM-based Stage 3
structuring this project doesn't yet have a key for.

---

## D13 — Stop mixing completed-with-results trials into the recruiting list

**Request:** "I don't want to mix completed w results and recruiting
together - the ones completed w results should be a button to press
otherwise those should be excluded."

**Finding confirming the request was right:** `tag4_status()`
(`tag_trials.py`) has always treated `COMPLETED` + `hasResults` as
*not* excluded — it's a legitimate, informative record, just answering a
different question ("what did this trial find") than the rest of the
list ("what can I join"). But `web/index.html` rendered it with the same
`.card` component in the same list, same position a recruiting trial
would get, distinguished only by one caution note ("This trial has
finished and posted results...") easy to miss while scanning. Not a TAG4
bug — TAG4's own classification was always correct — a UI problem: two
different kinds of answers, presented as one undifferentiated list.

**Fix:** `renderAll()` now splits the already-visible set (post Tier
A/TAG4-exclusion) into `active` (recruiting-shaped statuses) and
`completed` (`tag4_status.completed_with_results`) before anything else
happens — sorting, the three "Hide:" filters, and the main `#results`
list all operate on `active` only. `completed` renders into its own
`<details>` drawer, same collapsed-by-default disclosure pattern as the
existing "Trials not shown above" (R6) drawer, labeled **"Completed
trials"** with a summary reading "Show N completed trials with posted
results" — collapsed is the resting state, matching "a button to press"
exactly. The existing strip stat ("N completed with results") became a
clickable button that opens this same drawer and scrolls to it, so the
number visitors already glance at is also the door to see them.

**Why a new drawer, not the existing R6 "not shown above" one:** that
drawer's framing is specifically about eligibility ("you may not qualify
for, based on what you told us... tap to see why"), with a minimal
`.excluded-card` (title + one-line reason + a restore button) built for
that message. A completed trial isn't excluded for eligibility — nothing
about it is wrong or restored-from — so it gets the full `.card`
component (title, phase, placebo, oversight, results note, contact,
"More about this trial") like any trial in the main list, just in its own
section. Reusing the eligibility drawer's copy and card shape for a
completed trial would have been confusing in the other direction.

**Verified with Playwright:** 0 completed-with-results cards render
inside `#results`; the drawer starts collapsed (`open` attribute false)
and the strip button correctly opens it; `active.length +
completed.length` equals the full visible set, so nothing is dropped,
only re-sectioned.

---

## D14 — AI plain-language trial summaries, cached by source-text hash

**Request:** the product owner wants every trial's intimidating title and
description simplified, but explicitly does not want that to mean an LLM
call per page view — "most of these trials will remain static," with new
or sponsor-edited trials the only ones that should ever spend a credit.
Upload-a-report (a separate idea from the same conversation) stays fully
client-side and needs no privacy-architecture change: it just becomes a
second way to fill the same local `patientProfile` the manual intake form
already populates, never transmitted anywhere — covered here only to
record that it does *not* interact with the summarization work below.

**Why hash, not a calendar refresh:** the product owner's own proposal was
a 3-4/12-month recompute cadence. A hash of the trial's own `brief_title` +
`brief_summary` text (`scripts/summarize_trials.py`'s `source_hash()`) does
strictly better on both axes a calendar can't: a trial whose text never
changes is summarized exactly once, ever — not once a year — and a trial
whose sponsor *does* edit it is caught the very next pipeline run, not
whenever the next scheduled refresh happens to land. New trials (no cache
entry) always generate on first sight, which is what "new ones can use
credits" asked for. A long calendar check is still worth keeping as a
cheap safety net against a silently-skipped fetch, just not as the main
trigger.

**Architecture:** `data/ai_summaries/<slug>.json` is the durable,
checked-in cache (`{nct_id: {text, source_hash, model, generated_at}}`).
`scripts/summarize_trials.py <condition>` loads it, compares each trial's
current hash against the cached one, and only calls the API for what's
missing or changed — then merges the result into the same per-condition
`data/tagged/<slug>.json` that `tag_trials.py` already produces, as a new
`ai_summary` field (`null` until a valid, hash-matching entry exists). The
API key lives only wherever this script runs — never in `web/index.html`
or anything shipped to a browser, same boundary `tag6_cost.py`'s
`ANTHROPIC_API_KEY`-gated step already draws.

**Grounding and the generated-text rule:** the prompt is given only that
trial's own title and description and is explicitly told not to use
outside knowledge and not to offer any opinion on safety, effectiveness,
or whether to join — the same boundary that got the general "ask
questions about this trial" chatbot idea parked earlier, narrowed here to
something defensible: restating what the trial already says, not
answering new questions about it. Per `CLAUDE.md`'s P4, the result is
always marked `"generated": true` and rendered with a visible "AI" badge
(`web/index.html`'s `.ai-summary`/`.ai-badge`) directly above — never in
place of — the existing verbatim `summary_snippet`, which is untouched.

**Model choice:** the script defaults to `claude-opus-5-5`, per the
no-downgrade-without-being-asked rule — this is a simple, single-paragraph
rewrite with no multi-step reasoning, so `--model claude-haiku-5-5` is
genuinely worth considering given how explicitly cost-driven this whole
feature is, but that's the product owner's call to make via the flag, not
something to default to.

**Bug caught by testing, fixed before shipping:** the first version
unconditionally merged whatever was in the cache into the tagged JSON,
including a *stale* entry — one whose cached `source_hash` no longer
matched the trial's current text because a dry run (or a failed
generation) hadn't refreshed it yet. That would have shown an old
AI-generated summary next to text it was never actually generated from.
Fixed by re-checking the hash at merge time, not just at plan time:
`ai_summary` is only populated when the cached entry's `source_hash`
still matches, `null` otherwise — caught with a seeded cache entry holding
a deliberately wrong hash, not found by reading the code.

**Verified:** a full dry run against the real 501-record uterine fibroids
corpus (no `ANTHROPIC_API_KEY` in this sandbox, so no live call was
tested) correctly identified all 501 as needing generation; a seeded
cache entry with a matching hash was correctly treated as up to date and
its text flowed into the tagged JSON, while a seeded entry with a
mismatched hash was correctly excluded (post-fix) rather than shown as
current. Playwright confirmed the "AI" badge and summary render on a card
carrying a (test-seeded) `ai_summary` and don't render on any other card,
with the verbatim snippet still present either way; the test data was
reverted before committing — both corpora's committed tagged JSON carry
`ai_summary: null` for every trial, since no real generation has run yet.

---

## D15 — Removed the "private sponsor" oversight criterion

**Finding:** a competitive-positioning brief reviewed against the actual
codebase (not just the UI) stated a principle our own rubric violated:
"do not automatically favor large pharmaceutical companies or academic
institutions over smaller research organizations." `tag5_oversight()`'s
`private_sponsor` criterion (`leadSponsor.class in {OTHER, INDIV}`)
scored exactly that — and checking it against real sponsor names, not
just the enum, showed it wasn't even measuring what its own label
claimed. `OTHER` is ClinicalTrials.gov's catch-all: a random sample of
"OTHER"-class sponsors in this corpus turned up UCSF, Brigham and
Women's Hospital, the Cleveland Clinic, Istanbul University, and Samsung
Medical Center — not solo operators. The criterion's real meaning was
"not NIH/FED/INDUSTRY/NETWORK," which happens to be the majority class
(62% of uterine fibroids, 75% of endometriosis).

**Measured impact, not estimated:** before removal, 501-record uterine
fibroids had 138 trials flagged, with `private_sponsor` contributing to
126 of them (91%) and solely responsible for 72 (52% of all flagged
trials). Endometriosis: 483 flagged, 451 (93%) with the criterion
contributing, 268 (55%) solely because of it. After removal: 66 and 215
flagged respectively — confirmed by rerunning the real pipeline, not
projected from the "solely responsible" count alone, though the two
numbers matched exactly.

**Fix:** removed outright, not down-weighted or replaced with a smarter
heuristic. A name-pattern heuristic ("University"/"Hospital" in the
sponsor name) was considered and rejected — it would have been exactly
the kind of invented, unverified behavior `CLAUDE.md`'s working agreement
prohibits, and it would still misclassify a legitimately small
non-institutional sponsor whose name doesn't happen to contain those
words. `sponsor_class` stays in the always-shown facts panel (real,
true, just not a reliable oversight signal alone) — removed only from
the scored criteria. Rubric is now 7 criteria (was 8), same absolute
threshold of 4 — the spec is explicit this was a conscious choice, not a
proportional rescale: dropping one possible point can only make the
threshold harder to reach, never easier, so this change could only ever
remove false flags, never add new ones. See `TAGGING_SPEC_v0.5.md` TAG 5
and `reports/milestone_11_status.md` for the full before/after.

**Scope boundary:** did not touch `CLAUDE.md`'s "do not simplify safety
rules without asking" threshold protection — the 4-criteria bar itself
is untouched; only an input that didn't measure what it claimed to was
removed. Did not attempt sections of the same brief that ask for
sponsor-verification or publication-history enrichment (`TAGGING_SPEC_v0.5.md`
§9 already named that as a known, deliberately deferred Phase 2 gap,
unrelated to this fix).

---

## D16 — Scroll-driven Mission/About page, scoped narrowly on purpose

**Source:** a much larger "Master Product, Design & Development Brief"
proposes a full platform (accounts, Premium, a Research Portal, Research
Connections, Appointment Booking, medical report management) plus an
immersive scroll-story Mission/About page. Confirmed with the product
owner before building anything: build the Mission page only, now; the
account/portal/premium architecture needs its own backend/auth/payments
decision first and is explicitly not started here. This entry covers
only that one page.

**What was built:** `web/mission.html`, a standalone, self-contained
static page (no dependency on the trial data pipeline) — seven chapters
(Curiosity → Abundance of Knowledge → Our Belief → The Human Reality →
Frustration → Possibility → Our Mission), each revealed via
`IntersectionObserver` as it scrolls into view: oversized Literata
headlines, an animated underline under emphasized phrases, fade/slide-in
stat blocks and fragment lists, and — for the brief's named emotional
climax — a calm italic quote followed by an oversized "BUT HOW?" burst
on a delayed, bouncier transition. A thin scroll-progress rail, a quiet
text-only link back to the main app (no built-out nav bar for pages that
don't exist yet), and a gradual mood shift (the last two chapters pick up
the existing `--accent-soft` background) carry the brief's "gradually
calmer and more hopeful" direction. Same font pairing and color tokens as
`web/index.html` (Literata/Atkinson Hyperlegible, the warm-cream/forest
palette) for cross-page consistency, pushed much larger per the brief's
"typography should be the primary visual medium."

**Content as data, separate from the animation mechanics:** every
chapter's copy lives in one `CHAPTERS` array at the top of the page's
script, exactly as the brief asked ("keep all content easily configurable
and independent of the animation architecture") since it says this copy
will keep being edited. The reveal/observer code never branches on
chapter identity except for the one-off "resolve the scattered dots into
a grid" visual in Chapter 3, gated on that chapter's `id`.

**Stats are hedged, not fabricated.** Chapters 2 and 4 ask for integrated
statistics; the brief gives none. Rather than invent precise-sounding
numbers, used widely-cited, rounded public figures (clinicaltrials.gov's
own registration count, commonly-cited biomedical-publication and
diagnostic-error estimates), phrased approximately ("500,000+," "an
estimated 1 in 20," "by some estimates") and flagged in a code comment as
needing a real citation pass before this ships — consistent with this
project's own "never fabricate" rule (`CLAUDE.md`, and this brief's own
Core Product Principle 7: "Unknown information must never be
fabricated").

**Stopped at Chapter 7.** The brief's manifesto text ends mid-sentence
after Chapter 7 ("Chapter" with nothing following) — built exactly what
was given and no further, rather than inventing an eighth chapter's
content to fill the apparent gap.

**Accessibility:** respects `prefers-reduced-motion` (fades in place,
no transform/scale), has no horizontal overflow at phone width, and
every reveal still fires under reduced motion — confirmed with
Playwright under both settings, not just read over.

---

## D17 — AI summary replaces the verbatim snippet on the card, not alongside it

**Finding:** the product owner's actual goal for the AI-summary feature
(D14) was simplicity — "I want to make it simpler." D14 shipped the AI
summary stacked directly above the existing verbatim snippet, so a card
with both showed two descriptions of the same trial back to back: one
plain-language, one still jargon-heavy. That's the opposite of simpler.

**Fix:** `renderCard()` now shows the verbatim snippet only when no
`ai_summary` exists for that trial (the fallback case, unchanged). When
one does exist, it replaces the snippet rather than sitting above it.
The full verbatim `brief_summary` was already shown in "More about this
trial" before this change, so nothing is lost — CLAUDE.md P4's
"original text available alongside it" still holds; it means one tap
away, not duplicated on every card.

**Verified with Playwright:** a card carrying an `ai_summary` shows zero
`.snippet` elements; its "More about this trial" section still contains
the full verbatim text; a card with no `ai_summary` still shows its
snippet exactly as before (fallback untouched).

---

## D18 — Target a plainer reading level than the product brief's own bar

**Request:** make the AI summaries plainer than competitor sites, not
just "plain language" in the generic sense.

**Fix:** sharpened `scripts/summarize_trials.py`'s `SYSTEM_PROMPT` from a
general "plain language, one or two sentences" instruction to explicit,
checkable constraints: target a 4th-5th grade reading level (the product
brief itself only asks for 6th-8th), sentences under 15 words, and -
critically - replace clinical terms found in the source with concrete
everyday equivalents ("myomectomy" → "surgery to remove the fibroid",
"randomized" → "by chance, like a coin flip") rather than keeping the
term and defining it, which was the old failure mode risk. Still grounded
only in that trial's own title/description, still no opinion on
safety/effectiveness - those constraints are unchanged from D14.

**Not yet run for real.** Generating actual summaries needs an
`ANTHROPIC_API_KEY`, which can't be provisioned for `api.anthropic.com`
through this environment's usual secure-credential flow (that only
covers third-party hosts) - it has to be added as an environment
variable in the cloud environment's own settings. Plan once it's set: a
small validation batch (5-10 trials) first to confirm tone before
spending real credits summarizing the full corpus.

---

## D19 — Structured, patient-facing summaries (category, goal, why it matters)

**Source:** "Product Brief V2" — a detailed spec with a 7-category
patient-experience taxonomy, exact field structure (category/subcategory,
a short patient-friendly title, a one-sentence goal, a "why it matters"
paragraph, an optional significance line), and 12 fully-written reference
examples to calibrate tone and depth against. This supersedes D14's
single-paragraph `ai_summary` with a structured one.

**What changed in `scripts/summarize_trials.py`:** `ai_summary` is now
`{category, subcategory, patient_title, goal, why_important,
significance, generated, model, generated_at}` instead of `{text, ...}`.
The prompt encodes the brief's own disambiguation rules directly rather
than paraphrasing them — Medicine vs. Surgery by what the participant
experiences (an implanted/transplanted biologic is Surgery, not Medicine,
even though it's technically a drug or biologic), Supplement as its own
category never a Medicine subcategory, Testing never implying an
individual diagnosis, subcategories optional and explicitly `null` when
forced or vague. Uses the Messages API's structured-output JSON schema
(`output_config.format`) rather than free-text parsing, so a malformed
response is a clean, loud failure (caught by the existing per-record
try/except, left for the next run) instead of a silent parsing guess.

**What changed in `web/index.html`:** the card heading becomes "Category
— Subcategory: patient title" (one string, exactly the reference
examples' own format, e.g. "Surgery: Comparing a non-surgical ultrasound
treatment to surgery for uterine fibroids"), still the clickable link to
the registry. The official trial title moves to a small italic subtitle
line directly underneath — per the brief's own "Subtitle: exact official
study title" requirement, and consistent with this project's existing
rule that technical/official terminology stays reachable, just not the
primary thing a scanning reader sees first. Below that: the Goal (bolded,
AI-badged) and the "why it matters" paragraph as two separate lines (not
concatenated), with the optional significance line bolded at the end only
when the model supplies one. Everything from D17 still holds unchanged:
no structured summary means the old verbatim-snippet fallback, and the
full verbatim `brief_title`/`brief_summary` stay in "More about this
trial" either way.

**Known gap against the brief, left for later (its own "don't overengineer
the MVP" instruction):** sec. 8's enrichment beyond ClinicalTrials.gov
(academic/sponsor sites, recruitment pages) isn't built — grounding is
still only the trial's own title+description, so `why_important` can't
yet reach the depth of the brief's own Parkinson's example, which needed
outside context to explain why replacing dopamine-producing cells
matters. Sec. 2's oncology/MSK-MIND referral, and sec. 10/11's structured
international-eligibility and participation-burden fields, are also not
built — neither current condition is oncology, and burden/eligibility
are a separate data-model change from this summary-generation step.

**Verified:** JS syntax check; Playwright against two real trials from
the uterine fibroids corpus with hand-seeded structured summaries
(reverted before committing, same pattern as D14/D17): heading, subtitle,
goal, and why-important all render in the right places with the right
styling; the full verbatim text is still present in "More about this
trial"; a trial with no `ai_summary` is completely unaffected (still
shows the old snippet fallback). Not yet verified against a real API
call — same `ANTHROPIC_API_KEY` blocker as D14/D18.

---

## D20 — D19 follow-ups: readability, a categorization gap, and dropping the "AI" badge

Three fixes made against D19's structured summaries after seeing them
rendered on a real card, all in the same uncommitted pass.

**Readability — one consistent body size, not four competing treatments.**
The card stacked a serif heading, an italic subtitle, a bolded Goal line,
and a separate why-it-matters paragraph in its first ~150px — reported as
genuinely hard to read, not a style nitpick. Fixed by dropping the italic
from `.official-subtitle`, merging `goal` and `why_important` into one
paragraph at one size/weight (no bold — they're one continuous thought:
what's being tested, and why it matters), and keeping `significance` at
the same body size, bold only because it's the rare exception. The old
`.ai-why` class is gone; `.ai-summary` and `.ai-significance` now share
one font-size.

**A real categorization gap: non-invasive options mislabeled "Surgery."**
A hand-seeded test card (MR-Guided Focused Ultrasound vs. myomectomy for
uterine fibroids) was categorized plain "Surgery" with no subcategory.
MRgFUS itself is non-invasive — no incision — so a patient scrolling past
a card headed "Surgery" might skip it specifically to avoid an operation,
never realizing the experimental option being tested is the one that
*avoids* surgery. That's exactly the false-negative this platform exists
not to cause (same "never hide, never cause a patient to skip something
that could help them" principle behind TAG 2/3 in `TAGGING_SPEC_v0.5.md`).
Fixed in `scripts/summarize_trials.py`'s `SYSTEM_PROMPT`: when a trial
compares a non-invasive option against actual surgery, the model must
make that explicit in `subcategory` (e.g. "Surgery — Non-invasive
alternative") and in `patient_title`, instead of defaulting to a bare
"Surgery" label. None of the brief's 12 reference examples covered this
case, so the rule is new, not a restatement of the brief.

**Dropped the per-card "AI" badge — explain once elsewhere, not on every
card, and not now.** D19 put an `.ai-badge` span on the Goal line; a first
pass moved it onto the heading instead, since the heading (category +
patient_title) is equally AI-composed and a badge on just the Goal line
made it look like only that one sentence was generated. But the real
objection was more basic: when literally every summary on the page is
AI-generated, badging each card is pure repeated noise, not useful
disclosure. The badge is gone entirely now — from both the heading and
the paragraph — and `.ai-badge`'s CSS is deleted as dead code. CLAUDE.md's
P4 ("generated text must be marked as generated") still has to be
satisfied, but by a one-time explanation elsewhere (e.g. the About/Mission
page), not a per-card marker — out of scope for this pass, left for
whenever that content is next worked on.

**Verified:** JS syntax check; Playwright against the same hand-seeded
uterine-fibroids test card, corrected to the new subcategory/patient_title
(reverted before committing): confirms zero `.ai-badge` elements anywhere
in the DOM, the merged paragraph reads as one block, and the heading
states the non-invasive nature plainly rather than defaulting to bare
"Surgery."

---

## D21 — Card facts: destyling the placebo sentence, dropping the "undetermined" oversight note

Two more fixes from the same round of reviewing a real rendered card,
unrelated to D19/D20's `ai_summary` work — these touch TAG 2 (placebo
exposure) and TAG 5 (oversight) display instead.

**The placebo-exposure fact was styled as a pill regardless of length.**
`.pill` (bold, rounded, colored) is built for a short tag like "Phase
III." TAG 2's own spec allows a full sentence — the active-comparator
case is `"All participants receive an active treatment (you may receive
the standard treatment rather than the new one)"`, 109 characters,
occurring in ~20% of the uterine fibroids corpus (101 of 501 records; a
second, rarer wording runs 99 characters). Forcing that into pill chrome
is what made cards read as oversized "bubbles" eating vertical space.
Fixed by giving it its own `<p class="placebo-line">` — plain text, same
ink color as body copy, no bubble — directly under the (now two-pill)
facts row. No label text changed, and nothing moved out of the facts row
that still fits it: phase and intervention-category stay real pills.

**Dropped the "undetermined" oversight note from the card preview
entirely — it's noise, not signal, at its actual frequency.** TAG 5's
rubric is deliberately asymmetric (`scripts/tag_trials.py`'s
`met_count`/`max_possible` logic): one criterion (unrelated-conditions)
is always uncomputable, so a trial can essentially never be confirmed
"not_flagged" unless the other six are all resolved favorably. Counted
against the uterine fibroids corpus: 423 of 501 trials (84%) land in
"undetermined." Showing a yellow `.note.caution` box on 84% of all cards
made it background noise rather than a meaningful signal, and diluted
the one status that's actually actionable — "flagged" (this trial meets
4+ of 7 criteria, worth asking the trial team about). Per the product
owner: pull the "undetermined" note until there's been more work on
flagging the right trials in yellow specifically — not a permanent
call, just not worth displaying as-is right now. "Flagged" is unchanged
and still shows directly on the card (not gated behind a tap — the D11
lesson still applies to it). Nothing is hidden: the underlying facts
(FDA-regulated, safety committee, sponsor type, locations) are exactly
as reachable as before, in "More about this trial"'s always-rendered
facts panel, for both "flagged" and "undetermined" trials alike.

**Verified:** JS syntax check; Playwright against the real corpus (no
hand-seeding needed — both of these are real, common cases): confirms a
long placebo sentence renders as plain text (not a pill) with the facts
row still showing two real pills; confirms zero `.note.caution` oversight
boxes remain anywhere on the page while `.note.flag` boxes still appear
for actually-flagged trials; confirms "More about this trial" still
renders the full facts panel on a non-flagged (undetermined) card.

---

## D22 — Bug: "Our Mission" link 404s on the deployed site (Vercel rewrite + relative link)

**Reported:** clicking "Our Mission" on the live Vercel preview said the
page doesn't exist, even though `web/mission.html` is committed and the
same link worked fine against the local test server.

**Root cause:** `vercel.json` rewrites `/` to `/web/index.html` -
Vercel serves `web/index.html`'s content at the root path, but (unlike a
redirect) the browser's address bar still shows `/`, not
`/web/index.html`. `index.html`'s "Our Mission" link was a *relative*
`href="mission.html"`, which resolves against whatever the browser
currently shows - so from `/` it requests `/mission.html`, a path that
doesn't exist (the real file is at `/web/mission.html`). This never
showed up against the local test server, because that server is always
addressed directly as `http://localhost:PORT/web/index.html` - no
rewrite, so the browser's visible path already matches the file's real
location and the same relative link happens to resolve correctly there.

**Fix:** changed all three internal nav links to root-absolute paths -
`index.html`'s "Our Mission" link to `/web/mission.html`, and
`mission.html`'s two links back ("← Clinical Trial Finder" and "Start
searching trials →") to `/web/index.html`. The latter two weren't
actually broken today (nothing rewrites a path to land on
`/web/mission.html` the way `/` rewrites to `/web/index.html`), but
they're the same fragile pattern and cost nothing to fix alongside it.

**Verified:** wrote a small local server that replicates Vercel's exact
rewrite (serves `web/index.html`'s bytes for a request to `/`, without
changing the visible path - what a rewrite does and a redirect doesn't),
then used Playwright to load `/` and click "Our Mission": before the
fix this 404s on `/mission.html`; after the fix it correctly navigates
to `/web/mission.html` with a 200.

---
