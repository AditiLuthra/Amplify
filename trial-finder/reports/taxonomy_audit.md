# Taxonomy addendum: implementation audit

**Date:** 2026-12-08 · **Against:** spec v0.6, PRD v0.9, `web/index.html` as built
**Scope:** section 10 of the "Clinical Trial Categories, Classification & Discovery" addendum. This audit is read-only: nothing has been built yet. Per `CLAUDE.md`, the spec changes first.

## 1. Audit answers (addendum §10)

| Question | Answer today | Where |
|---|---|---|
| Does a category taxonomy exist? | **Partly.** TAG 3 Layer A shows the registry's intervention type (`DRUG`, `DEVICE`, `PROCEDURE`, …) as a plain-language pill. It is factual, but it is the registry's taxonomy, not a patient one. There are no "Lifestyle & Wellness" or "Psychological" groupings. | spec §3 TAG 3; `tag_trials.py`; `index.html` `INTERVENTION_LABELS` |
| Can a trial have multiple categories? | **Yes, at Layer A.** `layer_a_categories` is a list, and the card joins them ("Drug + Procedure"). | same |
| Are scientific-approach tags supported? | **No.** "Stem cell", "gene therapy" and "monoclonal antibody" are not extracted. The raw records carry registry-assigned medical terms for interventions (`derivedSection`, on 100% of records), which the pipeline doesn't read yet. | — |
| Are research objectives classified independently? | **No.** The registry's own `primaryPurpose` field (TREATMENT, PREVENTION, DIAGNOSTIC, SUPPORTIVE_CARE, SCREENING, …) is fetched but unused. It is filled in on almost every interventional trial; observational trials don't carry it. | raw data only |
| Are classifications persisted? | **Yes, in Phase 1's form.** Every tag is computed once at ingest and written to `data/tagged/<condition>.json` with `spec_version` and `computed_at`. There is no database; the stack is static by decision (`UI_DECISIONS.md` D2). | `tag_trials.py` |
| Does natural-language search understand these distinctions? | **No search exists.** The page shows one condition that was pre-fetched offline. There is no query box, no condition search, and no query-time language understanding. | `index.html` |
| Can filters and newsletters reuse the same data? | **Filters:** the spec already says "all filtering operates on Layer A", but no filter UI is built (only two sort modes). **Newsletters:** none exist. They are parked as G9, gated on the Phase 2 privacy decision (Non-goal §4.7). | spec TAG 3; PRD G9, §4.7, §10.9 |

## 2. How much can be classified without AI

Primary category (Dimension B) from registry fields alone, i.e. intervention type plus study type:

| | Fibroids (501) | ALS (1,025) |
|---|---:|---:|
| Fully from structured fields | 468 (93%) | 858 (84%) |
| Partly (one clear type plus one ambiguous type) | 17 | 43 |
| Needs text or AI (only `OTHER`, `BEHAVIORAL`, `GENETIC`, `DIETARY_SUPPLEMENT`, `RADIATION`) | 16 | 110 |
| Expanded access (already its own tag, 4b) | 0 | 14 |

So addendum §8 ("new trials searchable before AI classification, with preliminary categories") is achievable for most trials. The ambiguous types are ambiguous because they are, for example:

- `GENETIC` can be gene *therapy* (Medicine) or genetic *testing* (Testing & Diagnosis).
- `BEHAVIORAL` can be exercise (Lifestyle) or CBT (Psychological).

Dimensions C (scientific approach) and E (innovation type) mostly can't come from structured fields. A `DRUG` doesn't say whether it is repurposed, a monoclonal antibody, or a psychedelic.

## 3. Integrating without a second classification system

The addendum asks not to create redundant systems. TAG 3 Layer A already *is* the category layer, and the spec already routes all filtering through it. Proposal:

- **Dimension B (7 patient categories)** is a new layer *on top of* Layer A: a published mapping from intervention type (plus text where the type is ambiguous) to the seven categories. Layer A stays as the factual source.
- **Dimension C (scientific approach)** is new. Its source is the registry's intervention terms (`derivedSection`) first, then text. It's an open, extensible vocabulary, like the §6 concept vocabulary.
- **Dimension D (research objective)** comes from `primaryPurpose`, nearly 1:1, with text only for the finer objectives ("quality of life", "rehabilitation").
- **Dimension E (innovation type)** is the riskiest. See conflict 4 below.
- **Dimension A (condition)** already exists as the fetch query and `conditions[]`.

TAG 3 Layer C (burden) overlaps with "Surgery & Medical Procedures" and with implants, but answers a different question (how much it asks of you). It stays separate.

## 4. Conflicts with existing decisions (need owner calls)

1. **Following categories, newsletters and alerts (addendum §9)** conflict with PRD Non-goal §4.7. Alerts need a server holding *which condition and which research a person follows*, which is health data under state consumer health privacy law. This is the same reason G9 and §10.10 are parked. Phase 1 can't do it as written. A Phase-1-compatible option: a "copy this search link" the user saves themselves.
2. **Natural-language search (addendum §5)** has two prerequisites that don't exist: search itself (a condition box and a live or cached fetch), and query-time language understanding. The second needs an LLM (no API key yet), or a keyword parser mapped to the taxonomy, which covers the examples given but not arbitrary phrasing.
3. **"Persist in the database" (addendum §7)** maps onto the existing per-trial JSON. The fields asked for are mostly already in the record format (`nct_id`, `spec_version` ≈ taxonomy version, `computed_at` ≈ last updated). New fields needed: supporting evidence, confidence, and source record version (the registry's `lastUpdatePostDate`). No database is needed until Phase 2.
4. **Innovation type (Dimension E)** has three problems:
   - "Existing treatment for a new indication" and "repurposed" need to know what a drug is *already approved for*. The registry doesn't say; that needs an outside source (e.g. FDA labels).
   - Guessing it from text risks the overclaiming the addendum itself warns against, and runs into PRD Non-goal §4.2 (no implied benefit).
   - Suggestion: only "Observational research" and "Comparison of existing approaches" (from arm types) in v1. Everything else waits for evidence-backed sources.
5. **"TL;DR and other enrichment tasks" (addendum §8)**: there is no TL;DR step in this codebase or PRD. Is it in the master brief I don't have?
6. **Category labels with sensitive framing.** "Psychedelic-assisted" and "stem cell" are exactly the areas where TAG 5 and the D5 tips warn about unproven clinics. The addendum's "keep category labels distinct from credibility" is right, but the plain-language explanation must not read as endorsement. Spec wording for each explanation should be reviewed like other user-facing strings.

## 5. Suggested build order (fits the existing "verify before the next" rule)

1. **Spec first:** a new TAG 7 "Research category" covering dimensions B, C and D, with the B mapping table, the C vocabulary rules, the D mapping from `primaryPurpose`, display strings and explanations. Plus a PRD requirement for category browsing.
2. **Deterministic B and D** on fibroids and ALS. Check by hand on fixtures, like every milestone.
3. **Category counts and multi-select filter** on the page (addendum §4), with advanced filters collapsed.
4. **Dimension C** from registry intervention terms, then AI for the rest once a key exists.
5. **Search:** condition search first, then plain-English parsing.
6. **Following and newsletters:** after the Phase 2 privacy decision.

## 6. What the seven categories miss (from real trials)

These come from reading the intervention names in the fibroids and ALS corpora, focusing on the types the registry files as `OTHER`, `BEHAVIORAL`, `DIETARY_SUPPLEMENT`, `RADIATION` and `GENETIC`, plus `primaryPurpose`. Each gap is something real trials test that has no obvious home.

| Gap | Real examples | Options |
|---|---|---|
| **Rehabilitation & therapies** (physio, speech, occupational) | ALS speech-motor studies, "Clear Speech", treadmill exercise for function | New category, or widen Lifestyle. Today "rehabilitation" sits awkwardly under Surgery. |
| **Palliative, end-of-life & advance care planning** | "Palliative Care consultation", "Respecting Choices", "Five Wishes Form" | New category ("Comfort & care planning"). Not psychological therapy. |
| **Caregiver & family support** | "Resilient Together ALS", virtual peer-to-peer support | New category, or a tag under Psychological. These trials often enroll the *caregiver*, not the patient. |
| **Decision support & patient education** | "Uterine Fibroid Option Grid", educational videos, iPad counseling | New category ("Information & decision support"). |
| **Pain relief & anesthesia around surgery** | TAP block, spinal vs general anesthesia, misoprostol before myomectomy | A sub-tag of Surgery ("Recovery & pain relief"). Patients see these as easing surgery, not as surgery. |
| **Nutrition support & supplements** | Jevity, Calogen, high-calorie diets in ALS, EGCG/green tea, vitamin D, probiotics | Decide: supplements go under Lifestyle or Medicine? Medical nutrition (tube feeds) is neither "wellness" nor a drug. |
| **Complementary / integrative medicine** | "Holistic Medicine", self-hypnosis, acupuncture, herbal products | New category, or tags under Lifestyle. Sensitive: needs neutral wording. |
| **Radiation therapy** | None in these two conditions (the `RADIATION` entries here are PET imaging and infrared heat), but core in cancer | Add under Medicine or Surgery & Procedures before adding a cancer condition. |
| **Care delivery & health services** | Nurse respiratory coaching, telehealth models (`HEALTH_SERVICES_RESEARCH`: 16) | New category ("How care is delivered"), or leave untagged. |
| **Basic science / mechanism studies** | `BASIC_SCIENCE`: 33. Biopsies, tear samples and corneal exams done only for research | Not Observational (something is done to you) and not Testing (no diagnosis for you). Maybe "Research procedures (no treatment)". |
| **Expanded access** (14 in ALS) | Single-patient access to an unapproved drug | Not a trial category. It already has TAG 4b and PRD open question 10.6. Keep it separate. |

**Pipeline note, not a category:** `Placebo`, `Sham stimulation`, `Saline`, `Diluent` and `Standard of care` appear as interventions. They must be ignored when assigning categories, or every placebo-controlled drug trial also gets tagged with whatever "Placebo" maps to.
