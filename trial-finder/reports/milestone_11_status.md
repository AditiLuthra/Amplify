# Milestone 11 status

Not part of `CLAUDE.md`'s original build order. Raised by a competitive
positioning brief reviewed against the actual codebase (not just the UI),
which stated a principle our own oversight rubric (TAG 5) was directly
violating: "do not automatically favor large pharmaceutical companies or
academic institutions over smaller research organizations."

```bash
cd trial-finder
python3 scripts/tag_trials.py "uterine fibroids" --as-of 2026-12-04
python3 scripts/tag_trials.py "endometriosis" --as-of 2026-12-04
# tag_trials.py writes a fresh tagged JSON each run and doesn't carry
# ai_summary forward - re-merge it after any tag_trials.py rerun:
python3 scripts/summarize_trials.py "uterine fibroids" --dry-run
python3 scripts/summarize_trials.py "endometriosis" --dry-run
```

## What was found

`tag5_oversight()`'s `private_sponsor` criterion
(`leadSponsor.class in {"OTHER", "INDIV"}`) was meant to flag trials run by
a private clinic or individual rather than an established institution. It
didn't do that. ClinicalTrials.gov's `leadSponsor.class` enum has no
distinct "academic institution" value — universities, hospitals, and
foundations are bucketed into the same `OTHER` catch-all as an actual
solo-operator clinic. Checked against real sponsor names in both corpora
(not inferred from the enum alone), a random sample of "OTHER"-class
sponsors in the uterine fibroids corpus included:

```
Mother and Child Clinic Saint-Petersburg
Istanbul University
Academisch Medisch Centrum - Universiteit van Amsterdam (AMC-UvA)
University Magna Graecia
Brigham and Women's Hospital
The Cleveland Clinic
University of California, San Francisco
Samsung Medical Center
```

`OTHER` is also the majority class in both corpora — 310/501 (62%) of
uterine fibroids, 714/959 (75%) of endometriosis — meaning the criterion
was never a narrow private-sponsor signal. It was "not
NIH/FED/INDUSTRY/NETWORK," which the real data shows is mostly ordinary
academic and hospital sponsors.

## Measured impact (before fix)

| Corpus | Total flagged | Flagged with `private_sponsor` contributing | Flagged *solely* because of it |
|---|---|---|---|
| Uterine fibroids (501) | 138 | 126 (91%) | 72 (52%) |
| Endometriosis (959) | 483 | 451 (93%) | 268 (55%) |

That is: mislabeling major academic medical centers as non-institutional
was the dominant driver of this rubric's output — the opposite of the
rubric's own stated calibration goal (`CLAUDE.md`: don't flag ordinary
academic research).

## Fix

Removed the criterion outright from the scored set — not down-weighted,
not replaced with a smarter heuristic. A sponsor-name pattern match
("University"/"Hospital" in the name) was considered and rejected: it
would be exactly the kind of invented, unverified behavior `CLAUDE.md`'s
working agreement prohibits, and it would still misclassify a
legitimately small, non-institutional sponsor whose name doesn't happen
to contain those words. `leadSponsor.class` stays in the always-shown
facts panel — real, true information, just not a reliable oversight
signal on its own.

Rubric is now 7 criteria (was 8). Threshold stayed at the same absolute
count (4), not rescaled proportionally: removing one possible point can
only make 4 harder to reach, never easier, so this change could only ever
remove false flags, never introduce new ones.

## Verified (measured after the fix, not estimated)

Reran the real pipeline for both corpora:

| Corpus | Flagged before | Flagged after | Drop |
|---|---|---|---|
| Uterine fibroids | 138 | 66 | 72 |
| Endometriosis | 483 | 215 | 268 |

The drop in each corpus matches exactly the "flagged solely because of
`private_sponsor`" count predicted before the fix — confirms the change
behaves exactly as intended, with no unexpected side effects on trials
that were flagged for other, legitimate reasons.

Updated everywhere the old "N of 8" / "8 criteria" / "8 factors" wording
appeared: `scripts/tag_trials.py` (criteria dict, docstrings, print
output), `web/index.html` (oversight note, save-confirm dialog, export
summary, the per-criterion "What we found" label list), `CLAUDE.md`'s own
threshold rule, `TAGGING_SPEC_v0.5.md` TAG 5 (full correction with the
measured numbers above), and a pointer note added to
`docs/oversight_flag_brief.md` (left otherwise as a historical record of
what was decided at the time).

## Scope boundary

This fix addresses one specific, verified conflict between the
competitive brief and the existing rubric. It does not attempt that
brief's larger asks (sponsor-verification enrichment, PubMed/publication
linkage, site-level data) — `TAGGING_SPEC_v0.5.md` §9 already named those
as a known, deliberately deferred Phase 2 gap before this brief existed,
unrelated to the bug fixed here.
