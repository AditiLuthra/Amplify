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

## D6 — Exclusion tiers are internal, not shown (raised 2026-12-08)

**Question:** Spec §5 defines four exclusion tiers (A definite, B probable,
C ambiguous, D unknown). Reviewing the 20-trial batch
(`reports/eligibility_review_batch_20.md`) raised whether users should ever
see the tiers.

**Decision: no.** Tiers decide sorting and which note a card gets; the words
never reach the user. Confirmed directly with the product owner.

**What the user does see**, in plain words (exact strings in spec §5):

- Hidden trials (A): the Excluded trials drawer, a one-sentence reason, and
  the "show it anyway" button.
- Pushed-down trials (B): a "This trial may not be open to you" note quoting
  the trial's sentence and the user's answer. **Kept deliberately** —
  ranking a trial lower without saying why would be the opposite of what this
  product is for.
- Unclear ones (C): a "Worth checking" line quoting the trial's sentence.
- D: nothing on the card; the full verbatim criteria list lives under "More
  about this trial".

---

## D7 — Card headline: category first, generated short title, real title as subtitle (raised 2026-12-08)

**Decision (product owner):** each card leads with the patient-friendly
category, then a short plain-language title, with the trial's real registry
title as the subtitle. Under it: **Goal** and **Description**
(why the research matters; first drafted as "Why is this trial important?") Twelve hand-written examples are pinned as fixtures in
`data/fixtures/display_examples.json` and are the target for generated
output.

**State the researchers' hope, framed as a hope.** No trial *knows* it
will work, but patients need to know what it's aiming for in order to judge
whether it's worth their time. So "why important" may say what researchers
hope for, always attributed and conditional ("Researchers hope this could
restore lost movement, rather than only manage symptoms"), never as a
fact or a promise ("this restores lost function"). This is how Non-goal §4.2
(no implied benefit) applies here.

**Constraints from the working agreement:** title, goal and why-important
are generated text, so they are marked as generated, and the real title
(subtitle) and the sponsor's own summary stay available. Category labels
stay separate from credibility (TAG 5), eligibility and status.

**Open, for the spec (TAG 7):**
- Final category list. Examples use "Supplement", "Therapy" and "Observational study" as top-level labels; see `reports/taxonomy_audit.md` §6.
- Which category leads when a trial has several (the Parkinson's stem-cell example leads with "Surgery": the patient's experience).
- ~~Subtitle from `briefTitle` or `officialTitle`.~~ Decided 2026-12-08: subtitle is the full formal title (`officialTitle`); fall back to `briefTitle` only when officialTitle is missing. Shown in smaller text under the short title (official titles can run ~50 words); shown in full, not truncated.

---

## D8 — Category list and subcategories (decided 2026-12-08)

Category is chosen by what the patient primarily experiences, even when a trial fits two (stem cells implanted by brain surgery = Surgery).

| Category | Subcategories (only when one fits; never forced) |
|---|---|
| Medicine | Psychedelic, Vaccine, Immunotherapy, Hormone therapy, Gene therapy, Cell therapy, Stem cell therapy (only without surgery), Antibiotic, Antiviral. Plain or repurposed drug = just "Medicine". |
| Surgery | Only when the surgery delivers a treatment: Gene therapy, Stem cell therapy, Cell therapy (e.g. Surgery - Stem cell therapy). None when the operation itself is tested. |
| Procedure | optional: the specific procedure name when it is recognizable and helps discovery (e.g. "Procedure - Dialysis", "Procedure - IVF"); otherwise just "Procedure". Treated like Medicine: broad category, optional specificity. Examples: fecal transplant, IVF, dialysis, plasma exchange, cardioversion, nerve block |
| Supplement | the recognizable supplement name (e.g. Melatonin) |
| Therapy | Physical therapy, Virtual reality, Talk therapy, Occupational therapy, Acupuncture |
| Lifestyle | Nutrition, Exercise, Sleep, Meditation. Brain-training practice counts as Lifestyle, not Therapy. |
| Diagnostic research | Blood test, Genetic testing, Imaging. Developing/evaluating a test or device with no new insight about the participant. Was "Testing" (renamed: felt strange to patients). |
| Observational study | none (titles are specific enough; a subcategory would describe study design, not help the patient). Collecting measurements to understand a disease belongs here, not Diagnostic research. |

Revisions (2026-12-08): brain stimulation (TMS etc.) moved from Therapy to Procedure (felt unnecessarily scary under Therapy; display wording open). Gene therapy = Surgery only when surgery is needed to deliver it, else Medicine - Gene therapy. Category reflects what is tested, never the target population (rehab for dialysis patients = Therapy - Physical therapy); but a new way of giving a procedure, tested inside rehab, is that procedure (NCT07413315 = Procedure - Dialysis). TMS displays as "Procedure - Transcranial magnetic stimulation (TMS)".

Implemented in scripts/generate_card_text.py (TAXONOMY). Open: whether to add "Lifestyle - Brain training".

## D9 — Card "Goal" and "Description" writing rules (decided 2026-12-08)

**Goal** says exactly what researchers are trying to determine, in words an ordinary patient understands. After reading it a patient knows: what is studied (treatment, intervention, program or research activity); in which condition/population; what researchers hope to improve, measure or understand; the specific question. Usually one sentence, two only for clarity. Flexible shape: objective + intervention/approach + intended outcome + population.

Openings: Investigate whether (potential treatment/intervention) · Determine whether (specific question or comparison) · Evaluate whether (safety, effectiveness, feasibility, usability) · Understand how (mechanisms, progression) · Understand why (differences between patients/outcomes) · Develop (diagnostic method or tool) · Compare (two distinct treatments/approaches) · Identify (risk factors, markers, predictors). Avoid jargon such as "assess the efficacy", "characterize the tolerability profile", "elucidate the mechanisms".

**Description** (formerly "why important"; the field is now named description) is separate from the Goal: why the research matters and why a patient might be interested. The problem patients face today, then what researchers hope, stated as a hope. No study logistics (participant numbers, phase, blinding, control group, study length).

Goal is a broad summary, not every aim: big-picture question and general hoped-for benefit; drop secondary aims, feasibility questions and full outcome lists; Revised same day to option A: short and broad, ~10-18 words, what is tried + for whom + general hope (e.g. "Investigate whether virtual reality can help older adults with depression."); owner's fixture goals are the upper limit on detail. Earlier model: "Investigate whether taking melatonin can improve sleep and recovery in teenagers undergoing major musculoskeletal surgery." Also: name treatments by what they are, not code/brand names; list at most three parts of a program or sum it up. Short title: when surgery delivers a treatment, say what the treatment is and that it is given during surgery (owner's example: "Gene therapy injected into the brain during surgery for advanced Parkinson's disease").

Implemented in scripts/generate_card_text.py (PROMPT).

## D10 — Scope, cost and contacting researchers (decided 2026-12-08)

- **Contact:** messages go straight to the researcher (the registry's listed contact), not relayed through Amplify, for now. Contact details come only from ClinicalTrials.gov; many completed trials have none.
- **Plain-language cards:** recruiting and not-yet-recruiting trials. Terminated, withdrawn and completed-with-results trials show registry text with a "summaries coming soon" note. Cancer trials show registry text plus an NCI link (and OncoKB for known mutations; check its license first).
- **Geography:** international audience (US and India); default filter by the user's location. Indian trials are often only in CTRI, not ClinicalTrials.gov.
- **Also gets cards:** "active, not recruiting" and "enrolling by invitation" trials.
- **Open:** model routing by trial type (Haiku for observational/supplement, Sonnet otherwise; measuring deferred by owner 2026-12-08, a quality difference is expected, so not worth paying to confirm yet); bulk vs on-demand generation; prompt caching.

Pipeline built (scripts/build_cards.py): per trial, cancer -> registry text + NCI link; non-card status -> registry text + "coming soon"; otherwise a generated card. Models by registry fields: observational or supplement-only -> Haiku, else Sonnet. Shared prompt is cached; cards cached per trial in data/cards/ (git-ignored), regenerated only if the prompt or the registry update date changes; every card keeps the verbatim source and `generated_by_ai: true`. `--batch` uses the Batch API for bulk runs; `--dry-run` shows counts first. Known gaps: cancer detection is a keyword match on any listed condition (mixed multi-condition trials get flagged); a trial registered as observational can still get a non-observational label (kept on Haiku).

## D11 — Model routing, quality checks and benchmark gate (decided 2026-12-08)

- Cheap tier (Haiku) is the default; clearly complex trials go straight to the strong tier (Sonnet). Complexity comes from registry fields only (arms, interventions, mechanism terms, design markers, mixed ages, conflicting sources); category is never an input. Thresholds are first guesses, to be tuned from the benchmark (card_pipeline.STRONG_AT).
- Same prompt and schema for both tiers. Official title is copied programmatically. "Relevant patient benefits" folds into the Description. Sources = registry record only; anything not in it is left out or marked unknown, never filled by a stronger model.
- Checks: deterministic first (free), then an independent cheap-tier check against the record; escalate to the strong tier on a hard flag or checker issue; escalation that changes the category is held for human review; 5% random audit of cheap-tier cards that passed.
- Stored per card under `internal` (never shown to patients): model, routing decision and reasons, signals, prompt version, check results, escalation history, tokens, cost, review status, date.
- Model-agnostic: tiers and prices live in scripts/model_config.json; vendors plug in through card_pipeline.PROVIDERS.
- **Gate:** no bulk run until the benchmark (reports/benchmark_cheap_vs_strong.md) is reviewed, thresholds are set and the cost estimate is approved. Plan: round 1 = 40 trials, both models, owner reviews each pair; round 2 = fresh 60-100 with the routing rule on, review only flagged plus a random sample. 40 clean trials only show the error rate is below roughly 7%, so thresholds wait for round 2.
- Open policy: does "unsupported claim" cover general medical background in the Description (as in the approved examples), or only trial-specific facts?

## D12 — Round-1 benchmark rulings and website messaging (2026-12-09)

Decided: a VR/headset exposure study with no treatment (NCT07451093) is **Observational study** (definition widened to "measures what happens, no treatment given"; the interventional-called-observational check should use the registry's stated purpose, not study type). A drug injected into muscle (NCT06937385) is **Medicine**: Procedure is generally less invasive and does not involve medicine. Subcategory never repeats a category name. Several correct Medicine subcategories: use the one describing what is given, not its mechanism; if none is clearly better, Medicine alone (CAR-T = Cell therapy). Observational descriptions: what is measured and in whom, no "researchers hope". No claims about how well current treatments work, how common or hard to treat a condition is, or care recommendations unless the record says so. Say when a trial tests a specific named program, not the whole approach. Define title jargon in plain words.

Also decided (2026-12-09): herbal and traditional medicines are **Supplement - Herbal medicine** even when the registry calls them drugs (category follows the patient's experience). A tested item used during or around an operation patients are already having (a dye, a nerve block) is **Procedure**; **Surgery** only when the operation itself (technique, device, approach) is what is tested. Descriptions say when participants are already having the surgery or treatment. Implemented in generate_card_text.py and card_checks.py; rerun in reports/benchmark_round1_rerun.md.

**Website messaging (required):** cards are written to be simple, for browsing and for saving trials of interest. Some trials are more complex, span several categories and have more to say; the card gives the essence, and there is more reading to do once the list is narrowed, which the site helps with. Cards are AI-assisted, written to be easier to understand, and may contain small inconsistencies, so check the original registry text (always one click away). Emailing a trial's contact is not a commitment.

## D13 — Default result order: later stage first (decided 2026-12-30)

- **Filters come first.** Anything the patient enters (condition, location, eligibility, status) filters the results; distance is a filter, not a sort key. If an early-stage trial is the only one that fits, it is the only one shown.
- **Default order within the results:** later stage first. Phase 3 (including Phase 2/3), then Phase 2, then Phase 1 and Early Phase 1. Phase 4 (an already-approved treatment) sits with Phase 3 unless the owner says otherwise.
- **Trials with no phase** (behavioral, device, diet, observational) get a middle score: not pushed up or down. Other factors (fit, status) decide their order within a tier.
- **Sponsor track record** demotes suspect sponsors within their stage tier. No "well-rated" badge; only plain facts are shown (for example years active, trials completed). Trials on the internal review list are demoted, never hidden.
- **Wording:** describe the sort as "Later-stage first", because later phases carry more accumulated evidence. Never use "better" or "best". This reconciles the order with the spec's statement that phases are not labelled better or worse while also stating that later phases have more evidence behind them.
- Owner's reasoning: later-stage trials are generally more promising even though they more often include a placebo group.

## D14 — Placebo information is not part of the card summary (decided 2026-12-30)

- The placebo statement (TAG 2) is **not** shown on the card face or in the summary. It is covered in the trial's study-design section and in the educational "about clinical trials" pages. Owner's reasoning: it makes the summary confusing and is not essential to discovery.
- The stage pill (TAG 1) stays on the card face as its short plain label.
- **This departs from** the TAGGING_SPEC_v0.5 display rule that TAG 1 and TAG 2 must render adjacent to each other. The owner made this decision knowingly after the rule was raised. The spec text has not been edited yet; this decision supersedes it for the card summary.
- Consequence to remember: because D13 ranks later stages first, and later stages more often include a placebo group, the study-design section and the educational pages must explain placebo clearly.

## D15 — High-risk product list for the oversight flag (decided 2026-12-30)

The oversight rubric's "high-risk product class" factor (factor A) matches registry intervention text against product types the FDA has publicly warned about. Owner decided to include all of the following. This list reads registry fields only; it never uses the card category.

- Human cell and tissue products: umbilical cord, Wharton's jelly, amniotic, placental, cord blood, stromal vascular fraction; exosomes; "regenerative" products. Sources: FDA, "Patient and Consumer Warning about Potential Serious Risks of Harm following Use of Unapproved Products from Human Cells or Tissues"; FDA, "Important Patient and Consumer Information About Regenerative Medicine Therapies".
- Unapproved injectables: fat-dissolving injections; botulinum toxin products; homeopathic injectables. Sources: FDA, "Using Fat-Dissolving Injections That Are Not FDA Approved Can Be Harmful"; FDA warning letters on botulinum toxin and homeopathic injectables.
- Products claimed for serious or incurable diseases: chelation products (autism, heart disease); Alzheimer's, diabetes and cancer products; cannabis-derived cancer products; ayurvedic products with heavy metals; bodybuilding products. Sources: FDA, "Questions and Answers on Unapproved Chelation Products"; FDA, "Unproven Alzheimer's Disease Products"; FDA, "Beware of Illegally Marketed Diabetes Treatments"; FDA press announcement on cannabis-derived cancer claims; FDA "Fraudulent Products" page.

Notes and caveats:
- Most of the second and third groups are consumer marketing warnings, not trials; few registered trials will match. Included at the owner's request, as pattern matches only.
- Matching a product type is never enough alone: the patient label needs the core/supporting combination (see oversight rubric work). Wording stays neutral ("Worth a closer look"), never "predatory" or "questionable".
- Several source pages are 4 to 6 years old: check dates and re-read the full pages before citing them in published criteria. Only search-result summaries were read so far.
- Related research: Turner 2017 (pay-to-participate listings); Gill 2012, Miller 2015, Kendall 2025 show late registration and missing results are common in legitimate research, so those stay supporting signals only.

## D16 — Search: exact diagnosis first, at most two follow-up questions, profile does the narrowing (decided 2026-12-30)

- **First screen:** one large, simple search bar for the condition name. Not an upfront form.
- **The patient enters a diagnosis**, and at most **two** follow-up questions are asked after it (owner's estimate of what patients will answer). Patients often will not enter an exact diagnosis, so the questions do one of two jobs: if the term is **broad** (for example "blindness"), they narrow it down in a simple way; if it is **specific**, they help meet inclusion and exclusion criteria. Every question allows **"I don't know"**, which is a fine answer and never blocks results. They are not an upfront form. (Revised 2026-12-30 twice: questions are not only for narrowing, and not only for eligibility.)
- **A comprehensive patient profile** (temporary or saved) is the main way to narrow results and exclude trials the patient does not meet the criteria for. The profile does the heavy lifting so the search itself stays light.
- **Layout like Google:** a single centered search bar first; once a search is run, the bar moves to the top and a results page follows.
- **Optional filters** (not follow-up questions, not required to search, not the focus): age, sex, location as a desired radius and/or desired cities, and **common inclusion/exclusion criteria** such as "has diabetes", offered in a short, non-overwhelming form (for example a few common choices, not a long checklist). The same answers can come from the saved profile. Open: how a chosen criterion affects results (see below).
- **Profile:** a patient or caregiver can make a profile, temporary or saved. A caregiver says whose details are being entered. Saved profiles stay on the device in the first version (see TAGGING_SPEC §7 correction).
- **Few results:** if a search returns **3 or fewer** trials, widen it. When a location filter was set, include trials farther away and highlight them as outside the area. When widening, also show the **most promising trial worldwide regardless of distance**. "Most promising" follows the D13 order (later stage first, plain facts only, never "best"); exact tie-breaking is still open.
- Healthy-volunteer check: Tier A only when the person says they do not have the condition and the trial does not accept healthy volunteers. A trial that says it accepts healthy volunteers is never hidden for a patient.
- **Decided (2026-12-30): criterion filters move trials down, never hide.** A filter such as "has diabetes" is matched against the trial's free-text exclusion criteria. Matching trials move down with the exact quoted criterion shown on the card; only structured fields (age, sex, healthy-volunteer) may hide, as in TAGGING_SPEC §5 and CLAUDE.md. No change to the safety rule.
- **Question prompt wording (decided 2026-12-30):** the intake panel says what answering buys as a **percentage**, for example "2 questions could narrow down these trials by 40%", not "could rule out 40 trials". This replaces the example in TAGGING_SPEC §7 for display. Decided: the percentage counts trials the answers would **move down or remove** (text-matched trials are moved down, not removed; see the open item above), so the wording should say the questions help sort the list, for example "could help sort these trials, moving about 40% down". The number must be computed from real data for that search and never shown as a guess.
- **Broad-diagnosis note (decided 2026-12-30):** if the search is still broad after the two questions (the term is still a parent term in the registry's condition hierarchy, or still returns a large number of trials; threshold to be tuned on real searches), show a **dismissible inline note** on the results page, not a pop-up. It says the term covers many conditions, asks the patient to add the specific diagnosis name (for example from their medical records) to the search or profile for closer matching, and offers [Add details] and [Keep browsing]. Choosing "Keep browsing" hides it for that search. It does not appear for a specific diagnosis or when the profile already names one. No medical advice: it never tells someone to get diagnosed or see a doctor (PRD non-goal 3), unless the owner later adds such a line. Draft wording: "These results are broad. \"Blindness\" covers many conditions, so we can't tell which trials fit best. If you know the specific diagnosis, such as the name on your medical records, add it to your search or profile and we'll match more closely. Not sure? That's fine, you can keep browsing."

## Roadmap idea (not decided): paid conflict check on shortlisted trials (2026-12-30)

Owner's idea: once someone shortlists trials, a **paid feature** where AI or a person checks their health information against each trial's criteria and flags possible conflicts. Not scheduled, not designed. Things to settle before it is built:
- **Boundary with PRD non-goal 1** ("we do not tell users whether they qualify"): flags must read as "possible conflicts to ask the study team about", never "you qualify" or "you do not". The trial site still decides.
- **Privacy:** it needs health information to leave the device, which the spec says is Phase 2 and needs the privacy architecture decided first (state consumer health privacy law such as Washington My Health My Data, not HIPAA). Consent, storage, retention and deletion must be defined.
- **Who checks:** AI only, a person, or both; accuracy and liability if a conflict is missed.
- **Revenue:** user-paid fits PRD non-goal 5 (no sponsor-paid placement or per-referral revenue), but the model must be disclosed and must not depend on enrollment.

## D17 — Profile and filter matches hide trials, with a reason and an unhide button (decided 2026-12-30)

- **Owner decision, replacing the earlier "move down, never hide" rule in D16 for criterion filters and profile answers.** A trial whose exclusion criterion matches a profile answer or a chosen criterion filter (for example pregnant, mental health condition, diabetes) is **hidden** from the main results. Reason: moving them down leaves too many results and is overwhelming.
- **Shown on the hidden trial:** a small red blurb with the reason in plain words ("Doesn't allow pregnant patients", "Doesn't allow patients with a mental health condition"). If more than one reason applies, only the **first** is shown. A button **unhides** the trial.
- **Departs from** TAGGING_SPEC_v0.5 §5 and CLAUDE.md ("text-derived exclusions downrank, never hide; only structured fields may hide"). The owner made this decision knowingly after the rule was raised; the spec text is not yet edited, and this supersedes it for profile and filter matches. Safeguards recommended by Claude. **Owner confirmed (2026-12-30): hide clear matches only; qualified criteria stay visible.** The four safeguards: (1) hide only when the criterion clearly matches with no qualifier; criteria with a qualifier such as "uncontrolled", "severe", "within 5 years" stay visible with a "Worth checking" note (spec Tier C); (2) always show how many trials are hidden and where to see them; (3) the verbatim criterion is available when the blurb is opened; (4) log unhides anonymously to measure false hides.
- **Percentage prompt wording** (D16) still counts trials moved down or removed; with hiding it can say "hidden".

## D18 — Phase explainer on hover; "Take caution" label with legal notices (decided 2026-12-30)

- **Phase explainer:** the stage pill carries a small "i". Hover (desktop) or focus/tap (mobile) shows the plain explanation from TAGGING_SPEC TAG 1 (for example Phase 3: "Large-scale confirmation..."). Combined phases use the later phase's label with "Early-to-mid" or "Mid-to-late".
- **Oversight label wording:** "Take caution" replaces "Worth a closer look" (owner decision; supersedes the TAG 5 prototype wording). It appears at the **bottom of the card**, not in the top pill row, with its basis (which factors the trial met) and a link to the criteria. The spec's rule stands: it must cite its basis and never be used without the published rubric.
- **Legal notices (owner's sister's concern: defamation risk):** (1) on every "Take caution" block: it comes from our own analysis against criteria that are still in development; we don't always get this right; it is not a finding or statement of fact about the study or its sponsor; check the registry record and ask the study team. (2) A page-level note under the results repeating this, plus that summaries are written with AI and this is not medical advice. Draft wording only: **a lawyer should review the final wording and where it appears** before launch. Prototype: the results-page mockup artifact (sample data).

## D19 — Category follows the patient experience; Medicine is never the fallback (decided 2026-12-30)

- **Medicine** only when the patient's experience is taking or getting a medicine that acts on their body. "Treats, prevents or relieves something" is not the test, since every category does that.
- **Nerve block is Medicine** (medicine to numb). This replaces the 2026-12-09 ruling that a nerve block is Procedure.
- **A dye used to help the surgeon see is Procedure,** for now. Owner note: it is almost better blank; revisit if a card may have no category.
- **Procedure is the catch-all** when nothing else fits and the patient is not taking a medicine.
- **The AI check only flags category disagreements.** It never changes a category; a person decides. A rewrite keeps the first draft's category unless that category broke a structural rule.

## D20 — Normal care that a study only watches is an Observational study (decided 2026-12-31)

- If the person's doctor chooses the treatment as normal care and the study only watches or measures, the category is **Observational study**, even if the registry calls it interventional. The card also shows "Observational" in place of a phase.
- The automatic check for an interventional record labelled Observational now flags for review and no longer holds the card back.
- Seven BPH cards were relabelled by hand on this rule (NCT06001619, NCT06656689, NCT07538622, NCT07723378, NCT07255508, NCT05768776, NCT07377929). Left unchanged pending review: NCT05719220, NCT07016620.

## D21 — Ask about surgery, and put the questions that narrow most first (decided 2026-12-31)

- Profile asks both "have you had prostate surgery" and "are you scheduled for it". A trial that **requires** either is hidden on a clear "No" (this extends D17 from exclusions to requirements). "Needs surgery" or "candidate" wording only adds a "Worth checking" note.
- Questions are ordered by the share of the condition's trials that an answer would hide, computed at build time, and show it as a percentage (D16).

## D22 — No location filter; profile applies on "Save & search" (decided 2027-01-01)

- The results page has no city or distance filter. Cards still name the study sites. This replaces the location filter in D13 and D16 for this version.
- Profile answers apply, and are saved on the device, when the person presses **Save & search**.

## D23 — Follow-up question after a BPH search (decided 2027-01-01)

- After searching BPH and before results, ask "Should we also show you trials about BPH surgery?" (Yes, No, I don't know). "No" hides them, with a reason and an unhide button. The answer can be changed in the profile. "I don't know" shows everything.
- "About surgery" means the trial tests an operation or happens before, during or after one. Office-based treatments do not count on their own. This list was chosen by hand for BPH.

## D24: Test page also searches the stage 1 trials (owner, 2027-01-01)

The test page includes the stage 1 cards for other conditions that are open to join. BPH questions, hide lists and the surgery follow-up apply to BPH only; other conditions hide on age and sex only. Cards marked needs_review show registry text only. The stage 1 cards have not had an owner review.
