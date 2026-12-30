# Patient profile: draft pick-list (DRAFT, not a decision)

Drafted 2026-12-30 from counts over 3,656 recruiting trials across 40 conditions (keyword match, rough; cancer trials mostly absent). Owner to edit. Not wired into anything.

## Principles (from D16 and the spec)
- Purpose: narrow results more accurately against complex inclusion and exclusion criteria. Every item is optional and allows "I don't know".
- **Hide with an unhide button (owner decision 2026-12-30, supersedes move-down):** a trial whose exclusion criterion clearly matches a profile answer is hidden from the main list. A small red blurb on the hidden trial says why in plain words (for example "Doesn't allow pregnant patients", "Doesn't allow patients with a mental health condition"). If several reasons apply, only the **first** is shown. A button unhides it. The count of hidden trials is always visible. See D17 in UI_DECISIONS.md for the safeguards I recommend.
- Temporary profiles live in the browser session; saved profiles stay on the device. Nothing is sent to a server (spec §7 correction).
- For a caregiver, wording switches to the person being searched for ("Are they ...").
- Never shown the whole list at once: group them and reveal a few at a time. No per-question reason line (owner decision 2026-12-30).

## Always asked first
1. Who is this for? Me / Someone I care for
2. Diagnosis: type the name, or "Not sure"
3. Age and sex (both optional filters, not required)
4. Location: radius and/or cities (optional)

## Health pick-list (ordered by how often trials exclude on it)
Each is a yes / no / I don't know toggle unless noted.

| # | Question (plain words) | Share of trials that exclude on it |
|---|---|---|
| 1 | Pregnant, breastfeeding, or planning a pregnancy? (three separate choices) | 43% |
| 2 | Heart disease? | 28% |
| 3 | A mental health condition? | 27% |
| 4 | Had cancer in the past? | 24% |
| 5 | Kidney disease? Liver disease? (two toggles) | 22% / 20% |
| 6 | An infection such as HIV or hepatitis? | 26% |
| 7 | An autoimmune condition, or a weakened immune system? | 20% |
| 8 | Diabetes? | 13% |
| 9 | Lung disease, such as asthma or COPD? | 16% |
| 10 | Allergies to medicines? (free text for which) | 22% |
| 11 | Alcohol, tobacco or drug use? | 20% |
| 12 | A pacemaker or metal implant? | 15% |
| 13 | Currently in another research study? | 33% |
| 14+ | Anything else: free text | |

## Deliberately left out
- Lab values and scores (blood counts, HbA1c, kidney numbers, performance status): patients rarely know them. Shown as a note on the trial instead.
- Ability to give consent, language, travel to visits: shown as a note on the trial, not asked.
- Names, addresses, insurance, medication lists beyond free text.

## Open
- Whether "I'd rather not say" is separate from "I don't know".
- Whether a profile shows what it was used for (for example "moved 12 trials down").
- Whether items 9 to 12 are asked only when they apply to the diagnosis.
- Cancer trials are out of scope at launch, so items such as performance status are not needed yet.
