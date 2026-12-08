# PRD — Clinical Trial Finder

**Version:** 0.14
**Owner:** Aditi Luthra (Product)
**Status:** Draft — pre-validation
**Related:** `TAGGING_SPEC_v0.5.md` (implementation detail)

---

## 1. Problem

ClinicalTrials.gov is not a bad product. It is a **compliance registry**, and it
is very good at being one. Sponsors are legally required to post under FDAAA
801, so the registry optimizes for completeness and transparency. Its design
follows from that mandate, and so do its failures for patients.

**The root barrier is health literacy.** Using the registry effectively requires
reading investigator-facing eligibility criteria, interpreting trial design,
and extracting meaning from dense results tables. Most patients cannot do this.
Today that translation work is done manually, by someone who can — which is
exactly why the owner of this product has run these searches on behalf of
others. **The product is a translation layer for work that currently has no
scalable form.**

Concretely, the registry fails patients in five ways:

1. **Input is too coarse.** A user can barely describe their disease or current
   condition, so queries return broad, unsorted result sets.
2. **Eligibility must be deciphered by hand.** Criteria are a free-text blob
   written for research staff, mixing structured facts with clinical qualifiers.
3. **No sorting on what matters.** No filter or rank by burden, placebo
   probability, cost, safety oversight, or results.
4. **Results are dense and unread.** Where a trial has posted findings, they sit
   in outcome tables that require training to interpret. There is no way to ask
   the simpler question: *where does treatment for my disease actually stand?*
5. **Stale and irrelevant records persist.** Terminated, withdrawn, and
   unverified trials appear alongside actively recruiting ones.

None of this will be fixed by the registry, because fixing it would conflict
with its purpose. Transparency requires showing everything. Usefulness requires
showing the right things.

**One failure is more serious than friction.** There is no way to distinguish a
rigorous NIH-funded trial from a single-site clinic charging patients for an
unapproved intervention. Both appear in the registry. Both look equally
official.

---

## 2. Primary user

**A patient who is dissatisfied with their current treatment options and
willing to do research — or a caregiver acting on their behalf.**

The defining traits are dissatisfaction and research-willingness, not
desperation. This spans patients who have exhausted standard care and patients
whose condition is poorly controlled on existing treatment.

Characteristics:

- Actively unhappy with current options; motivated to look further
- Willing to accept **some** burden and risk, but weighing it — not accepting
  anything at any cost
- Often lacks the health literacy to navigate primary sources unaided
- **Targeted by pay-to-participate operations**, which market directly to people
  looking beyond standard care

**Who this is not.** Patients living normally on a treatment that works are not
in market. Interview evidence from prior work with chronic-disease patients
found they were consistently unwilling to leave a proven medication while
functioning well. Burden and risk tolerance is conditional, not absolute — which
is why burden tagging matters rather than being decoration.

Secondary users (not designed for first, likely heavy users): caregivers
searching for someone else, and clinicians doing a quick scan for a patient.

---

## 3. Goals

**G1. Assemble a shortlist worth acting on.** Trials the user can bring to their
physician, or take directly to a trial coordinator or study medical team.

**G2. Produce an exportable file for the physician conversation.** The output of
a session is a document the user can hand to a clinician, not just a saved list
inside our product.

**G3. Enable direct contact with the trial team.** Provide copy-and-paste
templates so a user can email a trial contact themselves — either to ask whether
they might be a fit, or to ask to be notified when a study reopens or reports
results.

**G4. Make each trial's real commitment legible.** What's involved, odds of
receiving the treatment, what it costs, how far along it is — in plain language.

**G5. Surface oversight concerns** so the user can distinguish rigorous research
from pay-to-participate operations.

**G6. Show where treatment for a disease actually stands.** Many users are not
ready for a trial today but want to follow what is developing so they can act
later. This is a distinct job to be done: *staying informed*, not *enrolling*.

**G7. Never hide a trial the user might qualify for.**

**G8. Surface non-trial pathways for ultra-rare, single-patient-variant
conditions (new, under consideration — not scoped for implementation).**
For some patients there is no trial to find at all. The concrete case:
Partaap, a 6-year-old in Wolverhampton with an ultra-rare gene variant of
juvenile ALS/MND, whose family is raising roughly £1M to commission a
bespoke antisense oligonucleotide (ASO) therapy in the US, because nothing
exists yet for his specific mutation ([Same Difference, 2026-09-21](https://samedifference1.com/2026/09/21/race-against-time-for-partaap-6-youngest-person-in-uk-with-mnd/);
[Asia Samachar, 2026-09-21](https://asiasamachar.com/2026/09/21/uk-family-seeks-1m-for-experimental-treatment-for-six-year-old-partaap/)).
ClinicalTrials.gov has nothing for a family like his to search, because the
path isn't a registered trial — it's a bespoke research collaboration.
Organizations exist specifically for this (e.g. the n-Lorem Foundation,
which designs individualized ASOs for single patients); this product
currently has no way to point a family toward that different kind of
pathway, or toward the researchers who do it.

This may be more tractable than a generic "researchers browse for patients"
feature: the researchers who take on n-of-1 cases often *want* to hear about
eligible ultra-rare patients, since finding them is the bottleneck for their
own work — this is closer to a directory than an open marketplace. Still a
**bidirectional** flow, unlike every other goal above (patient-initiated,
one-directional, §4, R10), and still needs its own consent and privacy model
before any design work starts — see Non-goals §4.6, Assumption A10, and Open
question §10.7.

**G9. Keep a user informed of changes to trials or a condition they care
about, without requiring a return visit (new, under consideration — not
scoped for implementation).** Raised directly during Milestone 6 UI work:
once a user has looked at a trial, learning later that it changed phase,
started recruiting, or posted results is valuable — and today requires
them to come back and search again. Two distinct shapes were proposed,
with different costs:

- *Per-trial alerts* — notify when a specific bookmarked trial's status or
  phase changes. Requires a durable, identifiable list of "trials this
  person cares about" tied to a way to reach them.
- *Periodic condition digest* — a monthly summary of what's changed for a
  condition, not tied to specific saved trials. Lower-resolution, but
  needs less identity-linkage: "notify this address about condition X" is
  a smaller data footprint than "this specific person saved these specific
  trials."

Neither is scoped for implementation. See Non-goal §4.7 for why not yet,
and Open question §10.9 for the shape question itself.

---

## 4. Non-goals

Explicit scope boundaries, not oversights.

1. **We do not tell users whether they qualify.** Eligibility determination
   belongs to the trial site.
2. **We do not rank trials by likelihood of benefit.** We cannot know this.
   *(Reaffirmed 2026-10-20 — see `UI_DECISIONS.md` D4: requested directly
   during Milestone 6, declined, evidence-level sort built in its place.)*
3. **We do not provide medical advice.**
4. **We do not attempt deep eligibility matching in Phase 1.**
5. **We do not take sponsor-paid placement or per-referral revenue in Phase 1.**
   A tool paid per enrollment, serving users looking beyond standard care, is
   structurally incentivized to encourage enrollment. Scope decision and
   integrity decision. Revisit only with a disclosed model.
6. **We do not build researcher-facing discovery (G8) in Phase 1 or Phase 2
   without a separate consent and privacy review.** G8 is a different kind of
   feature from everything else in this document — it means a researcher
   seeing something about a patient, not a patient reading something about a
   trial — and is not the same concern as #5 (this is not paid placement; it
   could be entirely free and still need its own review). No design or build
   work starts on it before that review happens.

7. **We do not build status-change notifications (G9) before the Phase 2
   privacy architecture is decided (Open question §10.3).** Either shape of
   G9 requires persisting a user's interest (a bookmark, an email address, a
   condition subscription) *and transmitting it off-device* to send a
   notification later — which is precisely the Phase 1/Phase 2 boundary
   R1b already draws ("nothing leaves the device"), not a UI decision. The
   Washington My Health My Data Act consideration that gates Phase 2
   generally (§10.3) applies in full here, arguably more sharply: a
   notification service requires storing which specific health condition or
   trial a specific contact address cares about, which is close to the
   core of what that law regulates. No design or build work starts on G9
   before that review happens, same as G8's gate above.

---

## 5. Alternatives considered and rejected

### 5.1 Disease-specific vs. broad coverage

**Considered:** start with one disease area and encode deep specialized
eligibility logic.

**Chose:** broad coverage.

**Reasoning:** the two halves generalize differently. **Tagging** derives from
structured metadata present on all ~500,000 records, so it generalizes for free.
**Matching** requires disease-specific criteria and does not. Splitting them
lets us be broad on tagging and deliberately shallow on matching — honest,
stated as a non-goal, and still a large improvement on the incumbent.

### 5.2 Hard exclusion vs. downranking

**Considered:** filter out trials whose exclusion criteria the user appears to
meet.

**Chose:** hide only on structured-field mismatches; downrank everything derived
from text.

**Reasoning:** asymmetric error cost. A false inclusion wastes an afternoon. A
false exclusion means a patient never learns a trial existed, and never finds
out that happened. Text criteria carry qualifiers ("uncontrolled diabetes" ≠
"diabetes") that make confident exclusion unsafe.

### 5.3 Facts-only vs. judgment labels vs. published rubric

**Considered:** (a) neutral facts only; (b) evaluative labels like
"controversial."

**Chose:** a published, versioned rubric with a label naming its criteria.

**Reasoning:** facts-only under-serves a user who lacks the literacy to assemble
six data points into a conclusion — which is the same literacy gap the whole
product exists to close. Unfalsifiable adjectives are legally exposed and carry
no information. A named rubric is useful and defensible: a sponsor can check
whether we applied our own stated standard correctly.

### 5.4 Single burden score vs. layered category

**Considered:** one burden level per trial from intervention type.

**Chose:** factual category + explanation + ranking hint.

**Reasoning:** `DEVICE` covers both a wristband and a surgical implant. A single
derived score would sometimes assert "non-invasive" about an implant — a false
statement. Separating the factual category from the ranking converts a potential
lie into a sorting error.

---

## 6. Requirements

High-level only. Implementation detail in `TAGGING_SPEC_v0.5.md`.

**R1. Structured intake.** Let the user describe disease and current condition
in enough detail to sort results — progressive questions in a side panel,
ordered by how much each narrows the set. Directly addresses Problem §1.1.
**Partially built:** the Tier A fields (age, sex, healthy-volunteer status)
have a real intake panel as of `UI_DECISIONS.md` D6. Condition selection is
also partially built (D8): a fixed picker between pre-tagged conditions
(uterine fibroids, endometriosis), each really fetched and tagged, not
free-text search — that still needs a server (Phase 2) to fetch and tag a
condition on demand. The Tier B/C free-text fields (prior surgery,
fertility intent, anemia severity) remain unbuilt; they have nothing to
feed yet (Tiers B/C aren't wired into the UI — Milestone 7's Stage 3
structuring only covers 10/501 records).

**R1b. Local patient profile (optional).** Let a user who wants to save
themselves re-answering save their intake answers as a profile. **Local-only**
— stored in the browser (e.g. `localStorage`/IndexedDB), **never transmitted
to a server.** This keeps it Phase 1 (TAGGING_SPEC §7 currently reads
"nothing stored" — amend to "nothing leaves the device"), since no privacy
architecture decision is needed for data that never leaves the browser. Feeds
straight back into R1's intake and the Tier A/B/C exclusion evaluation so
repeat visits and new searches don't start from zero. Tell the user plainly
that clearing browser data or switching devices loses it — no silent
assumption of durability it doesn't have. **Built** (`UI_DECISIONS.md` D6):
`localStorage`-only, Tier A fields only, live-reevaluated client-side
against `tag_trials.py`'s new `eligibility_raw` field rather than a
pipeline-baked result.

**R2. Plain-language tag display.** Phase, placebo exposure, intervention
category with explanation, cost status, freshness. Phase and placebo render
adjacent. Every tag written for a reader without clinical training.

**R3. Parsed eligibility.** Inclusion and exclusion criteria broken into atomic,
readable items with qualifiers preserved. Addresses Problem §1.2.

**R4. Sorting and filtering** on burden, placebo probability, cost, oversight,
and recency. Addresses Problem §1.3. **Built**, minus cost
(`UI_DECISIONS.md` D10): burden/evidence as sort toggles (Milestone 6),
placebo/oversight/recency as filter checkboxes. No cost filter yet —
`tag6_cost.status` is "not_stated" on every record in both corpora, so a
cost filter would be a control that can never do anything.

**R5. Oversight rubric.** Seven published criteria; label at ≥4 with the
specific criteria met.

**R6. Excluded Trials view.** Every excluded trial visible with reason, verbatim
criterion text, and a per-trial override.

**R7. Results summaries.** Where results are posted, a neutral "What this trial
found" summary on demand. Addresses Problem §1.4.

**R8. Disease landscape view.** A high-level picture of what is being tested for
a condition and how far along it is, independent of whether the user is
currently seeking a trial. Serves G6.

**R9. Shortlist and export.** Save trials; export a physician-ready file. Serves
G1 and G2. **Built** (`UI_DECISIONS.md` D7): `localStorage`-only save list,
export as a standalone static HTML file (no app logic embedded) so it's a
real document to hand a clinician, not an export of our interface.

**R10. Contact templates.** Serves G3. Two templates, generated per trial and
prefilled with the trial's identifiers and contact address from
`contactsLocationsModule` (`centralContacts[]`, then `locations[].contacts[]`).
**Built** (`UI_DECISIONS.md` D9): a `mailto:` link plus a copy-to-clipboard
button, both opening/populating an email the visitor sends themselves —
never sent by this product. Both triggers for Template B implemented and
verified against real records, including the case where both templates
show together.

*Template A — Am I a fit?* For recruiting trials. Asks whether the study is
enrolling, what the main eligibility requirements are, where and how often
participants are seen, and whether there are costs to participants.

*Template B — Keep me posted.* Asks to be notified if enrollment reopens,
whether there are related studies to watch, and when results become
available. This converts a dead end into an ongoing thread, and is the bridge
between Job 1 and Job 2. Two triggers, not one:

- **Status trigger (original).** Trial is not currently recruiting, or
  completed. Template A doesn't apply — there's nothing to ask about fitting
  into a study that isn't open.
- **Hesitancy trigger (new).** Trial *is* recruiting but is early-phase
  (`EARLY_PHASE1`/`PHASE1`, TAG 1) or high-burden (Layer C rank ≥ 4, TAG 3) —
  offered **alongside** Template A, not instead of it. Addresses a different
  problem than the status trigger: a user who is put off by how undeveloped
  or demanding a trial is, not by its being closed. They may still want to ask
  about fit *and* ask to be kept posted for when they feel more ready.

**Constraints on R10:**

- **We never send on the user's behalf.** The user copies the text and sends it
  from their own email client. Sending would make us a recruitment intermediary,
  conflicting with §4.5, and coordinators give more weight to a message from the
  patient.
- **Templates never assert eligibility.** Phrasing is "I'd like to learn whether
  I might be a fit," never "I qualify." This is §4.1 expressed in copy.
- **Templates are not prefilled with the user's health information.** Intake
  answers are not auto-inserted. The user chooses what to add.
- **No bulk contact.** Templates are generated one trial at a time. Making it
  trivial to email twenty coordinators at once would flood them and degrade
  response rates for every user (see §8).
- **Fallback.** Where no contact is listed, say so and point to the trial's
  registry page rather than fabricating a route.

**R11. "Common signs of a predatory trial" tips content.** Serves G5,
alongside R5. A shared, static explainer linked from every trial's oversight
section (`UI_DECISIONS.md` D5) — not a standalone page — teaching patients to
recognize predatory/pay-to-participate patterns the rubric can't yet confirm
computationally (e.g. a scientifically-unvalidated therapy run with clean
structured-field oversight). Content stays procedural and financial (cost,
evidence type offered, who administers the treatment, oversight status) and
never asserts that a specific therapy modality is or isn't effective — same
boundary as Non-goal §4.2. Sourced from ISSCR's patient handbook and FDA
consumer guidance. Reviewed twice a year; a visible "last reviewed" date
keeps staleness honest rather than silently assumed-current.

---

## 7. Success metrics

The product serves two jobs, and they need different measures.

### Job 1 — Assemble a shortlist and make contact (G1, G2, G3)

**Primary: contact template copy rate** — share of sessions in which the user
copies a Template A. This is the closest observable behavior to the real
outcome, because copying a contact email is a deliberate act immediately
preceding a real-world action. It is a stronger intent signal than saving.

**Secondary: shortlist creation rate** — share of sessions producing at least
one saved trial. A leading indicator; saving requires less commitment than
contacting.

**Secondary: export rate** — share of shortlists exported for a physician
conversation.

**Still proxies.** We cannot observe whether the email was actually sent, or
whether a conversation happened. Copying is the last event inside our product on
the path to the outcome we want. Replace when better instrumentation exists.

### Job 2 — Stay informed (G6)

**Primary: return rate** — share of users who come back within 90 days without
having shortlisted anything. A user following their disease area is succeeding
even if they never save a trial. Measuring this job by shortlists alone would
misread satisfied users as failures.

**Secondary: Template B copy rate** — share of sessions copying a "keep me
posted" template. The only observable action available to a user who is
following rather than enrolling.

### Counter-metric

**Flagged-trial shortlist rate** — share of shortlisted trials meeting 4+
oversight criteria. If users routinely save flagged trials, the flagging is not
working, regardless of how good the primary metrics look. Prevents the product
from succeeding on engagement while failing on safety.

### Guardrail

**Exclusion override rate** — how often users override an exclusion. A high rate
means the matcher is too aggressive and G7 is being violated in practice.

---

## 8. Risks

| Risk | Severity | Mitigation |
|---|---|---|
| False exclusion hides a viable trial | High | Tier system; Excluded Trials view; override control; override rate as guardrail |
| False hope — product implies benefit likelihood it cannot know | High | Non-goal §4.2; neutral results framing; no ranking by benefit |
| Plain-language translation introduces clinical inaccuracy | High | Verbatim source text always available alongside any paraphrase; generated summaries marked as such |
| Oversight rubric draws sponsor dispute | Medium | Published criteria; verbatim source values; basis cited to ISSCR/FDA guidance; no adjectives |
| Device or procedure misclassification | Medium | Layered model (§5.4) — category stays factual, only ranking degrades |
| Phase 2 record upload triggers state consumer health privacy law | Medium | Phase 1 client-side only; privacy architecture decided before Phase 2 build |
| **Coordinator flooding** | Medium | If contact becomes trivial at scale, research staff are overwhelmed and stop responding — degrading the product for every user. No bulk contact (§6, R10); templates generated one trial at a time; monitor if coordinator response rates become measurable |
| **Founder-as-user bias** | Medium | Owner has personally run these searches — a sophisticated searcher whose friction points may differ from a patient's. Validate §9 before building further. |

---

## 9. Assumptions to validate

**Current evidence base:** informal conversations about trials; domain knowledge
from founding and running a clinical laboratory; the owner's direct experience
searching for trials on behalf of chronic-disease patients and patients out of
standard options; and prior structured interviews with chronic-disease patients
conducted for a related product.

**That prior interview work supports one assumption already:** chronic-disease
patients reported being unwilling to leave a proven medication while living
normally. Risk tolerance is conditional. This is evidence for A4 and for the
user definition in §2.

**No structured interviews have been conducted for this product specifically.**
Listed in priority order — the first would invalidate the product if false.

| # | Assumption | If false |
|---|---|---|
| A1 | The bottleneck is **finding** plausible trials, not **qualifying** for them | Better search doesn't help; address screening or site contact instead |
| A2 | Patients search themselves rather than relying entirely on their specialist | Primary user is the clinician; the interface changes |
| A3 | Placebo probability materially affects decisions | TAG 2 is decoration, not a differentiator |
| A4 | Burden is weighed rather than accepted unconditionally | Burden ranking is lower value than assumed. *Partially supported by prior interviews.* |
| A5 | Oversight flagging reads as protective, not as gatekeeping | Rubric may reduce trust; framing needs rework |
| A6 | Shortlisting is a behavior this user performs | Job 1 primary metric is wrong |
| A7 | A meaningful set of users want to follow developments without seeking a trial now | G6, R8, and the Job 2 metrics are unjustified |
| A8 | Patients will email a research coordinator directly if given the words | R10 is unused; contact needs a mediated route instead |
| A9 | Expanded access is relevant and wanted by this user | TAG 4b and the expanded-access surface are unjustified |
| A10 | Ultra-rare/single-patient-variant families exist in numbers worth building for, and a directory of n-of-1-capable researchers (G8) would have helped them faster than what they found on their own — Partaap's family (§3, G8) is one documented case, but reached a path (crowdfunding, direct outreach) without this product | G8 is unjustified; drop from roadmap |

**Validation plan:** 12–15 interviews. Target mix: patients or caregivers who
searched for a trial in the last 12 months, and 2–3 trial coordinators who
screen inbound inquiries. Coordinators answer A1 directly — they know how many
inbound candidates fail screening and why.

Interview question shape: *"Walk me through the last time you looked for a
trial. Where did it break down?"* Not *"would you use this?"*

---

## 10. Open questions

1. Does gene therapy outrank implants at the top of the burden ladder?
2. Is the results summary a premium feature? (Deferred until usage data exists.)
3. Phase 2 privacy architecture — client-side parsing, or server-side with
   explicit consent and retention?
4. Should sponsor-level track record enter the oversight rubric in Phase 2?
5. Is the disease landscape view (R8) a separate surface or a mode of the same
   search?
6. Should expanded access (compassionate use) be a first-class surface rather
   than a tag? It may be more relevant to our primary user than trials are.
7. What consent and privacy model would govern the ultra-rare-case directory
   (G8)? An opt-in registry a patient explicitly joins? Some anonymized
   signal? This needs its own review — not a UI decision — before any design
   work starts, per Non-goal §4.6.
8. How many n-of-1-capable organizations are there (n-Lorem Foundation and
   similar), and would they want to be discoverable this way? G8 assumes yes
   but nobody on the research side has been asked.
9. G9 (status-change notifications): per-trial alerts, a periodic condition
   digest, or both? Per-trial alerts are the more useful signal to an
   engaged Job-1 user (R9 shortlisting already implies specific trials they
   care about) but carry the larger data footprint — identifiable interest
   in specific trials, not just a condition. A digest is more defensible
   privacy-wise but a weaker signal, and overlaps with R8's disease
   landscape view and R10 Template B's existing "keep me posted" email
   (already Phase-1-compatible, since the user — not this product — holds
   and sends that request). Whether G9 should exist *in addition* to
   Template B, or whether Template B already covers the real need at a
   privacy cost this product doesn't have to take on itself, is the
   question to answer before scoping either shape.
10. **Community-sourced sponsor/trial flagging** (raised 2026-10-20,
    parked — not scoped). Idea: let users mark a trial as sketchy/shady
    (e.g. undisclosed pay-to-participate), surfaced as a warning once some
    threshold of reports accumulates — motivated by TAG 6 finding zero
    real cost-language hits on the uterine-fibroids corpus (Milestone 7),
    meaning undisclosed cost may only ever surface through patient report,
    never registry text. Real open problems before this could be designed,
    not just built: (a) a raw report count is gameable (multiple accounts,
    a competitor) in a way TAG 5's deterministic, structured-field rubric
    isn't, and a wrongly-flagged legitimate trial is a real harm (asymmetric
    error cost, §5.2); (b) anything shared across users is cross-device
    shared state, which needs a server — Phase 2 scope, same boundary as
    G9 (Non-goal §4.7); (c) *which trials a user reported* is itself
    sensitive (reveals condition), the same category of concern the
    Washington My Health My Data Act consideration already raises for G9
    (§10.3). If this moves forward, the display should stay separate from
    TAG 5's facts panel (e.g. "N people reported a concern," never merged
    into the rubric's count) rather than blending an unverified signal into
    a published, defensible standard (§5.3's reasoning for why facts-only
    wasn't chosen applies in reverse here too).

---

## 11. Versioning

| Version | Date | Change |
|---|---|---|
| 0.1 | 2026-08-26 | Initial draft |
| 0.23 | 2026-12-08 | Bug fix: "Our Mission" 404'd on the deployed site. `vercel.json` rewrites `/` to `/web/index.html` without changing the browser's visible path, so the relative `href="mission.html"` link resolved against `/` instead of `/web/` and hit a path that doesn't exist. Never caught locally, since the local test server is always addressed directly at `/web/index.html` (no rewrite involved). Fixed by making all three internal nav links root-absolute. See `UI_DECISIONS.md` D22. |
| 0.22 | 2026-12-08 | Card facts cleanup: the placebo-exposure sentence (TAG 2) no longer forced into pill styling — it's plain text now, since one real case runs 109 characters and pill chrome made cards read as oversized bubbles; phase and intervention-category stay as real pills. Dropped the "undetermined" oversight note (TAG 5) from the card preview — it showed on 84% of the uterine fibroids corpus by design (the rubric's asymmetric logic can almost never confirm "not_flagged"), which made it noise rather than signal. "Flagged" is unchanged and still shows on the card; underlying facts are still always available in "More about this trial." Pulling the undetermined note isn't permanent — revisit once there's been more work on flagging the right trials in yellow specifically. See `UI_DECISIONS.md` D21. |
| 0.21 | 2026-12-08 | Three follow-ups to v0.20's structured summaries: merged Goal + why-it-matters into one consistent-size paragraph (card was hard to read with four competing type treatments); added a `SYSTEM_PROMPT` rule so a trial comparing a non-invasive option against actual surgery (e.g. focused ultrasound vs. myomectomy) states that explicitly in subcategory/patient_title instead of defaulting to a bare "Surgery" label that could cause a patient to skip it; removed the per-card "AI" badge entirely (badging every card when every card is AI-generated is just noise) — a one-time explanation elsewhere is deferred, not built this pass. See `UI_DECISIONS.md` D20. |
| 0.20 | 2026-12-08 | `ai_summary` restructured from a single paragraph to `{category, subcategory, patient_title, goal, why_important, significance}`, per "Product Brief V2"'s 7-category patient-experience taxonomy and 12 reference examples. Card heading becomes "Category — Subcategory: patient title" (the reference examples' own format); official title moves to a subtitle line; Goal and "why it matters" render as separate lines. Structured-output JSON schema used for generation instead of free-text parsing. See `UI_DECISIONS.md` D19 and `reports/milestone_13_status.md`. Also folds in two untracked fixes from the prior session: D17 (AI summary replaces the verbatim snippet instead of stacking above it) and D18 (prompt tightened to a 4th-5th grade reading level). |
| 0.19 | 2026-12-07 | New `web/mission.html`: a standalone, scroll-driven "Our Mission" page (not part of the trial data product) built from a separate Master Product/Design brief's Part IV. Explicitly narrow scope, confirmed with the product owner first: this page only, not the same brief's much larger account/Premium/Research Portal/Appointment Booking architecture, which needs its own backend/auth/payments decision before any of it is built. See `UI_DECISIONS.md` D16. |
| 0.18 | 2026-12-04 | Removed the oversight rubric's "private sponsor" criterion (`leadSponsor.class in {OTHER, INDIV}`) - checked against real sponsor names and found it scored major academic medical centers (UCSF, Brigham and Women's, Cleveland Clinic) the same as an actual solo-operator clinic, since the registry has no distinct "academic institution" class. It was driving 91-93% of all flagged trials and was solely responsible for roughly half. Rubric is now 7 criteria (was 8), same absolute threshold of 4 - removing a false-positive-prone input can only reduce flags, never add new ones. `sponsor_class` stays visible in the facts panel, just unscored. See `UI_DECISIONS.md` D15 and `reports/milestone_11_status.md`. |
| 0.17 | 2026-12-04 | New `scripts/summarize_trials.py`: AI plain-language title/description rewrites, cached by a hash of each trial's own source text rather than a calendar schedule, so an unchanged trial is summarized exactly once, ever. Merges into `data/tagged/<slug>.json` as `ai_summary` (null until generated); `web/index.html` renders it with a visible "AI" badge above the existing verbatim snippet, never replacing it. API key lives only where the script runs, never shipped to the browser. See `UI_DECISIONS.md` D14. |
| 0.16 | 2026-10-23 | Completed-with-results trials no longer mixed into the main recruiting list - split into their own collapsed-by-default drawer ("Completed trials"), opened via the drawer itself or the existing strip stat (now a button). Main list, sorting, and the "Hide:" filters all operate on the recruiting-shaped set only. No TAG4 classification change - this was a rendering fix, not a tagging one. See `UI_DECISIONS.md` D13. |
| 0.15 | 2026-10-23 | Intake panel extended with 11 exclusion-concern checkboxes (pregnancy, diabetes, cancer, prior surgery, kidney/liver/heart disease, allergy, breastfeeding, bleeding disorder, psychiatric condition), chosen from real frequency data in Milestone 7's atomized eligibility corpus rather than guessed. New `exclusion_keyword_flags` field (reusing `parse_eligibility`'s split/atomize, not full Tier B/C structuring) surfaces a "Worth asking about" note directly on the collapsed card when a saved concern matches a trial's exclusion text - never hides the trial, per `TAGGING_SPEC_v0.5.md` §5.2. Intro paragraph removed from the UI (redundant with the existing disclaimer). See `UI_DECISIONS.md` D12. |
| 0.14 | 2026-10-23 | R4 built, minus cost: filter checkboxes for placebo risk, oversight flag, and record staleness (2+ years). No cost filter - `tag6_cost.status` is "not_stated" on every record in both corpora, so it would be a non-functional control. Real finding surfaced while building it: 73.7% of the uterine fibroids corpus (369/501) is `record_out_of_date`. See `UI_DECISIONS.md` D10. |
| 0.13 | 2026-10-23 | R10 built: contact templates (Template A "Am I a fit?", Template B "Keep me posted", both triggers) as a `mailto:` link plus copy-to-clipboard - never sent by this product. `tag_trials.py` resolves a real contact per trial (143/501 uterine fibroids records), with the spec's own fallback when none exists. See `UI_DECISIONS.md` D9. |
| 0.12 | 2026-10-23 | R1 partially built: a fixed condition picker (uterine fibroids, endometriosis) replaces the single hardcoded page - each condition really fetched and tagged, not free-text search (that needs Phase 2). R9's shortlist/export changed to store full trial snapshots instead of bare NCT IDs so a save survives switching conditions. See `UI_DECISIONS.md` D8. Also surfaced a real finding worth tracking: endometriosis's TAG 5 flagged rate (50.4%) is nearly double uterine fibroids' (27.5%) - the Milestone 4 baseline may not generalize across conditions. |
| 0.11 | 2026-10-23 | R9 built: shortlist (save/unsave per trial) and export (standalone HTML file, no app logic) - `localStorage`-only, same storage model as R1b. Also resolved `oversight_flag_brief.md`'s last open question (the confirm step before saving a flagged trial), which had been explicitly blocked on R9 not existing. See `UI_DECISIONS.md` D7. |
| 0.10 | 2026-10-23 | R1/R1b partially built: a real intake panel (age, sex, healthy-volunteer status) replaces the hardcoded example patient for Tier A exclusion, stored `localStorage`-only and re-evaluated live in the browser. See `UI_DECISIONS.md` D6. Condition search and the Tier B/C free-text intake fields remain unbuilt. |
| 0.9 | 2026-10-20 | Added R11: "common signs of a predatory trial" tips content, linked from the oversight panel (`UI_DECISIONS.md` D5) rather than a standalone page. Raised after confirming the FDA has no usable structured/searchable warning-letter data to join against trial sponsors (Open question 10.10's investigation) — this covers the same gap (a legitimate-looking trial testing an unvalidated therapy) with static, citable patient guidance instead. |
| 0.8 | 2026-10-20 | Added Open question §10.10: community-sourced sponsor/trial flagging, raised after Milestone 7's TAG 6 found zero real cost-language hits on the corpus (undisclosed cost may only ever surface via patient report). Parked, not scoped — needs the same anti-gaming/liability, Phase-2-shared-state, and condition-sensitivity review as G8/G9 before any design work. |
| 0.7 | 2026-10-20 | Reaffirmed Non-goal §4.2 ("we do not rank trials by likelihood of benefit") after it was requested directly during Milestone 6 UI work — declined for the reasons already in §5.3 and the spec's results-framing rule; built an evidence-level sort (phase progression + results-posted status) instead. See `UI_DECISIONS.md` D4. |
| 0.6 | 2026-10-20 | Added G9 (status-change notifications — per-trial alerts or a periodic condition digest), raised during Milestone 6 UI work. Not scoped for implementation: gated behind the same Phase 2 privacy-architecture decision (Open question §10.3) as G8, via new Non-goal §4.7. Added Open question §10.9 on which shape (or whether R10 Template B's existing user-sent "keep me posted" email already covers the need without the data footprint). |
| 0.5 | 2026-09-25 | **Grounded G8 in a real case.** Sharpened from a generic "researchers discover patients" framing to the specific gap it's actually named for: ultra-rare, single-patient-variant conditions where no trial exists to find at all — the concrete example is Partaap, a 6-year-old in Wolverhampton with an ultra-rare juvenile ALS/MND variant, whose family is raising ~£1M to commission a bespoke ASO therapy since none exists for his mutation. Reframed as closer to a directory of n-of-1-capable research organizations (e.g. n-Lorem Foundation) than an open marketplace. Updated Assumption A10 and added Open question §10.8 on whether such organizations would even want this. |
| 0.4 | 2026-09-25 | Added R1b (local-only patient profile — client-side storage, never transmitted; keeps Phase 1 scope). Expanded R10 Template B with a second, hesitancy-based trigger (early-phase or high-burden recruiting trials) alongside the original status-based trigger. Added G8 (researcher-facing patient discovery) as a new, explicitly not-yet-scoped goal, with a matching Non-goal §4.6 boundary, Assumption A10, and Open question §10.7 — this is a bidirectional flow, unlike every other goal, and needs its own consent/privacy review before design work starts. |
| 0.3 | 2026-08-26 | G3 (direct contact) added; goals renumbered. R10 contact templates added with constraints on sending, eligibility claims, health data, and bulk use. Job 1 primary metric changed to contact template copy rate. Template B copy rate added to Job 2. Coordinator flooding risk added. Assumption A8 added. |
| 0.2 | 2026-08-26 | Problem reframed around health literacy; five concrete failure modes named. User redefined by dissatisfaction and research-willingness rather than desperation; prior interview evidence added. Goals G2 (export) and G5 (stay informed) added. Requirements R1, R3, R4, R7, R8, R9 added. Metrics split by job; return rate added for Job 2. Assumption A7 added. |
