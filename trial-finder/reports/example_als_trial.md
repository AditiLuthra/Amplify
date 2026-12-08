# Example from a second condition: ALS (motor neurone disease)

**Date:** 2026-12-08 · **Spec:** v0.6 · **Persona:** a 55-year-old man with ALS. No intake answers yet, because ALS intake questions don't exist (see note 3).

**How it was picked.** I fetched all 1,025 ALS trials and ran the unchanged fibroids pipeline on them. It ran end to end with no errors. 173 are recruiting and visible to this persona; 106 of those are treatment trials. This one was picked at random (seed 20261208) from those 106. The raw data is not committed, so it can be fetched fresh whenever ALS becomes a real condition.

Corpus results, for comparison with fibroids:

| | ALS (n=1,025) | Fibroids (n=501) |
|---|---:|---:|
| Flagged "Worth a closer look" | 72 (7%) | 24 (5%) |
| Undetermined | 903 (88%) | 465 (93%) |
| Placebo label "Not stated" (TAG 2 gap) | 238 (23%) | 126 (25%) |
| Burden rank not computed (TAG 3 gap) | 108 (11%) | 40 (8%) |
| Hidden by age or sex | 10 | 22 |

---

## NCT06829212: wireless brain implant

### What the page shows today

**Where:** main list.

> ### [Research on Wireless Brain Implant System for General Control of External Devices](https://clinicaltrials.gov/study/NCT06829212)
> The clinical trial aims to evaluate the safety and efficacy of the minimally invasive, wireless brain-machine interface system (WRS) in enabling general brain control of external devices, such as a…
>
> `No FDA phase` `Everyone receives the treatment` `Device`
>
> 🚩 **Worth a closer look:** this trial meets 4 of 8 factors on our oversight checklist. Most of these are normal on their own for small academic studies — together, they're worth asking the trial team about before you decide. [What should I look out for?]
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> The clinical trial aims to evaluate the safety and efficacy of the minimally invasive, wireless brain-machine interface system (WRS) in enabling general brain control of external devices, such as a cursor and other assistive technologies, for paralyzed and amputee patients.  WRS integrates a high-throughput, ultra-flexible neural electrode with an extremely small cross-sectional size-approximately one-hundredth the diameter of a human hair. Moreover, the implantable component is fully embedded within the body, leaving no visible external traces.
>
> **What's involved:** WRS is a minimally invasive, wireless brain-machine interface system, consisting of a wireless implanted neural signal collector(Model: WRS64), data energy transmitter(Model: DTC01/02), and a brain function information management platform software(Model: SW01).
>
> **What we found:**
> - Not regulated by the FDA
> - Takes place at only one location
> - No independent committee watching over participant safety
> - Everyone gets the new treatment — nothing to compare it against
>
> **FDA-regulated:** No · **Safety committee:** No · **Sponsor type:** A company · **Locations:** 1

<sub>Computed but not displayed: burden rank 4 (implant) · cost: not_stated · oversight: flagged, 4 of 8</sub>

### Eligibility: per spec §5 (v0.6), not on the page yet

*Nothing on the card. No effect on sorting.* No ALS intake questions exist yet, so every criterion is "never asked" (Tier D).

*Under "More about this trial" → full exclusion criteria (verbatim):*

- Previous implantation of metal objects or devices (except dental implants or non-impacting implants).
- Long-term use of anticoagulants/antiplatelets with insufficient cessation, or abnormal coagulation test results.
- Unable to tolerate anesthesia or surgery.
- Severe neurological disorders or brain injury leading to significant dysfunction.
- Scalp conditions that may impair wound healing.
- Acute or severe infections.
- Cognitive impairment or psychiatric disorders.
- Severe dysfunction of vital organs, malignancies, or autoimmune diseases.
- Life expectancy under 1 year.
- Drug or alcohol abuse.
- Pregnant, breastfeeding, or planning pregnancy during the study.
- Other conditions deemed unsuitable by the investigator.

---

## What this example shows

1. **The flag looks right here.** This is a first-in-human brain implant at a single site, with no safety committee and no comparison group. That is the pattern the checklist is meant to catch. It is company-sponsored, so the sponsor change doesn't affect it.
2. **New issue: non-US trials always meet "Not regulated by the FDA".** This trial runs in China, so FDA oversight wouldn't apply. China has its own regulator (NMPA), and the registry can't tell us about it. Every non-US trial starts one factor closer to the warning. Fibroids hid this because most of that corpus was flagged for other reasons. It is worth a spec decision: count it as unknown outside the US, or only for US sites.
3. **Eligibility depends entirely on per-condition intake questions.** For an ALS patient, the criteria that matter most here are *"Life expectancy under 1 year"* and *"Previous implantation of metal objects or devices"*. Many people with ALS have feeding tubes or breathing-support devices. Today both are "never asked", so they get no card note. Spec §7 already says questions are derived per condition from the corpus. This shows the eligibility feature is only as good as that step.
4. **Criteria that can't apply to this user** (*"Pregnant, breastfeeding, or planning pregnancy"* for a male persona) are correctly silent. They are Tier D, so nothing appears on the card.
5. **Burden: brain surgery and a knee implant get the same rank (4).** That follows the spec ("implant or surgical device"). It's worth asking whether implanting something in the brain should rank with surgery (5).
