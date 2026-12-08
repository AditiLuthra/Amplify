# Milestone 13 status

Not part of `CLAUDE.md`'s original build order. "Product Brief V2" gave a
detailed, patient-experience-first structure for trial summaries — a
7-category taxonomy, an exact field layout (category/subcategory, a short
patient title, a one-sentence goal, a "why it matters" paragraph, an
optional significance line), and 12 fully-written reference examples.
This milestone rebuilds `scripts/summarize_trials.py` and the card layout
around that structure, superseding D14's single-paragraph version.

```bash
cd trial-finder
python3 scripts/summarize_trials.py "uterine fibroids" --dry-run
```

## What changed

**`scripts/summarize_trials.py`:** `ai_summary` is now a structured object
(`category`, `subcategory`, `patient_title`, `goal`, `why_important`,
`significance`) instead of one paragraph. The prompt encodes the brief's
disambiguation rules directly — an implanted/transplanted biologic is
Surgery, not Medicine, by what the participant experiences, not its
regulatory classification; Supplement is its own category; Testing never
implies an individual diagnosis; subcategories are explicitly `null` when
forced or vague, not guessed at. Uses the Messages API's structured-output
JSON schema instead of free-text parsing, so a malformed response fails
loudly (caught by the existing per-record try/except) instead of silently
misparsing.

**`web/index.html`:** the card heading is now "Category — Subcategory:
patient title" as one string — matching the reference examples' own
format exactly (e.g. "Surgery: Comparing a non-surgical ultrasound
treatment to surgery for uterine fibroids") — still the clickable link to
the registry. The official trial title moves to a small italic subtitle
line underneath, per the brief's "Subtitle: exact official study title."
Goal (bolded, AI-badged) and the why-it-matters paragraph render as two
separate lines; an optional significance line is bolded at the end only
when the model supplies one. D17's rule is unchanged: no structured
summary means the old verbatim-snippet fallback, never both at once; the
full verbatim title/description stay in "More about this trial" either
way.

## Known gaps against the brief (deliberate - "don't overengineer the MVP")

- Sec. 8's enrichment beyond ClinicalTrials.gov (academic/sponsor sites,
  recruitment pages) isn't built. Grounding is still only the trial's own
  title+description, so `why_important` can't reach the depth of the
  brief's own Parkinson's example, which needed outside context.
- Sec. 2's oncology/MSK-MIND referral boundary isn't implemented — neither
  of this product's two current conditions (uterine fibroids,
  endometriosis) is oncology, so it hasn't been exercised yet.
- Sec. 10/11's structured international-eligibility and
  participation-burden fields are a separate data-model change, not part
  of this summary-generation step.

## Verified

- JS syntax check on `web/index.html`.
- Playwright, with two real trials from the uterine fibroids corpus given
  hand-seeded structured summaries (reverted before committing, same
  pattern as D14/D17): heading reads "Category: patient title" and links
  out correctly; the official title shows as a subtitle; Goal and
  why-it-matters render in the right places with the right styling; the
  full verbatim registry text is still present in "More about this
  trial"; a trial with no `ai_summary` renders exactly as before (old
  snippet fallback, unaffected).
- Not yet verified against a real API call — same `ANTHROPIC_API_KEY`
  blocker as D14/D18 (can't be provisioned through this environment's
  usual secure-credential flow; needs an environment variable in the
  cloud environment's own settings instead).

## Follow-up fixes (same milestone, after seeing a real card rendered)

See `UI_DECISIONS.md` D20 for full detail. Three changes made against the
above after review:

- **Readability:** Goal + why_important now render as one paragraph at
  one consistent size/weight, not a bolded headline followed by a
  separate paragraph under an italic subtitle — the original four
  competing type treatments were reported as genuinely hard to read.
- **Categorization gap:** added a `SYSTEM_PROMPT` rule so a trial
  comparing a non-invasive option against actual surgery (e.g. focused
  ultrasound ablation vs. myomectomy) states that explicitly in
  `subcategory`/`patient_title` instead of defaulting to a bare "Surgery"
  label — caught on a hand-seeded test card, where the bare label could
  have caused a patient to skip a trial specifically because they wanted
  to avoid an operation the trial doesn't actually require.
- **Dropped the per-card "AI" badge:** every summary on the page is
  AI-generated, so a badge repeated on every card is noise, not
  disclosure. CLAUDE.md's "generated text must be marked as generated"
  still needs a one-time explanation somewhere (About/Mission page is the
  likely home) — deferred, not built this pass.

Verified the same way: JS syntax check, Playwright against the same
hand-seeded test card (reverted before committing) confirming zero
`.ai-badge` elements anywhere in the DOM.
