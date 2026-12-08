# Review batch: 20 trials, everything a user would see

**Date:** 2026-12-08 · **Spec:** v0.5 · **Persona:** same as Milestones 5–7 (30F, no prior surgery, wants children in the future, moderate anemia, BMI 20)

**How the 20 were picked:** a seeded random sample (seed `20261208`) from the 456 trials that (a) split cleanly in Stage 1, (b) have at least one exclusion criterion, and (c) are not mentioned anywhere in `reports/`, `docs/`, `scripts/`, `web/` or the Stage 3 cache. It is random, not curated, so it reflects the corpus. That also means most of these trials are old and closed.

**What each section shows.** For every trial:

1. **What the page shows today.** This is `web/index.html` as built, reproduced field for field by `scripts/render_trial_review.py`. It covers whether the trial is in the main list or the *Excluded trials* drawer, then the card: title, snippet, pills, notes, and the "More about this trial" section.
2. **Eligibility section, per spec §5, not on the page yet.** These are the Tier B/C display strings exactly as the spec mandates, plus the Tier D criteria. Stage 3 structuring was done by hand (Claude, this session). There is still no `ANTHROPIC_API_KEY`. The data is in `data/llm_cache/eligibility_structuring.json`.

Re-run with:

```bash
python3 scripts/render_trial_review.py NCT00332033 NCT00496067 NCT00702702 NCT00995878 NCT01140555 NCT01239641 NCT01280045 NCT01539187 NCT02123069 NCT03103087 NCT03219385 NCT03369600 NCT04068766 NCT04426760 NCT05025410 NCT05108597 NCT05761418 NCT06828419 NCT06882824 NCT06924437
```

## At a glance

| | Count |
|---|---:|
| Shown in the main list | **3** (NCT03103087, NCT06828419, NCT06882824) |
| Hidden: Tier A (age) | 2 |
| Hidden: status (terminated, completed without results, status unknown) | 15 |
| Exclusion criteria structured | 216 |
| → Tier B (downranked) | 3 |
| → Tier C (flagged) | 21 |
| → Tier D (no penalty) | 178 |
| → **pending: no spec tier exists** (see finding E1) | 14 |

## Findings to review

### On the live page today

- **L1. University hospitals are labelled "a private clinic or individual". This tips 2 of the 3 visible trials into "Worth a closer look".** NCT06828419 (Second Affiliated Hospital of Wenzhou Medical University) and NCT06882824 (University Hospital, Clermont-Ferrand) both have sponsor class `OTHER`. The spec maps `OTHER` to the "private sponsor" criterion (§3 TAG 5, criterion 2). Milestone 4 already noted that `OTHER` covers both. What's new here is the user-facing effect. The first "What we found" line on both cards is a false statement, and each trial reaches exactly 4 of 8 *only* because of it. Without it they score 3 and are not flagged. → **Spec decision needed.**
- **L2. Missing arm data is shown as "Everyone gets the new treatment — nothing to compare it against".** Spec TAG 5 criterion 6 says a trial meets "no control group" when *no arm type is in the control set*. A record with no arm data at all meets that literally. NCT00332033 has no arm groups, yet its own summary says it randomizes women to pirfenidone *vs. placebo*. The card states the opposite. NCT02123069, NCT04426760 and NCT06924437 (arm types all null) are also counted as met, and all three are flagged. This conflicts with P5 (missing ≠ fact). The code follows the spec as written. → **Spec fix needed** (probably "unknown" when there are no arm types, the same way TAG 2 already reports a gap).
- **L3. "you told us 30.0."** The Tier A age reason prints the age as a float (NCT00332033, NCT01280045). This is a code fix with no spec impact.
- **L4. "Sponsor type:" shows raw registry codes** (`NIH`, `INDUSTRY`, `OTHER`) in the facts grid. This breaks "plain language is the product". It needs display strings, which per the working agreement belong in the spec first.
- **L5. Placebo pill "Not stated" for `EXPERIMENTAL` + `NO_INTERVENTION`** (NCT05108597, NCT05761418). This is a very common design, "treatment vs. nothing", that TAG 2's table doesn't cover. It's the correct fallback, but it is a coverage gap worth closing.

### Eligibility (not live yet)

- **E1. The spec has no tier for "the user answered, and the answer rules this criterion out".** Tier B is for criteria that "clearly match user-provided information". Read literally, that means the user *meets* the exclusion, and that's how this batch treats it. But criteria like *"BMI greater than 33"* (persona BMI 20) or *"history of caesarean delivery"* (persona: no prior surgery) are clearly *not* met, and §5 doesn't say what happens to them. In this batch they're marked `pending` and not displayed (14 criteria). **Inconsistency with the earlier 10-trial sample:** it tiered two such criteria as **B**, which means downrank (NCT01504308: *"Extensive scarring…"* and *"Surgical clips…"* for a persona with no prior surgery). Those would push a trial down the list over a criterion that doesn't apply to her. They are left unchanged until you decide. Suggested rule: treat as Tier D (show, no penalty), or don't show at all.
- **E2. "You told us: (not asked)" appears in user-facing text** for 14 of the 21 Tier C criteria (mostly investigator-discretion and compound criteria). The §5 display rule assumes there's an answer to quote. It needs a variant for criteria we never asked about.
- **E3. Proposed rule for compound "or" criteria** (the open question from Milestone 7). If the user meets **any** part they were asked about, it's Tier B, because one met part is enough to exclude. This applies to 3 trials here: *"…or wish to become pregnant"*, *"…or design of pregnancy"*, and *"Desire for current or future fertility"*. If the parts they were asked about are *not* met but other parts weren't asked, it's Tier C. Same for prior-procedure lists: "no prior surgery" doesn't clearly cover UAE, endometrial ablation or MRgFUS, which are radiology or ablation procedures, not surgery. Those are tiered C. Confirm or correct.
- **E4. Anemia: "moderate" vs. numeric thresholds.** These are all tiered C, as in the earlier sample. Note how much they vary: Hb < 6 g/dL (moderate almost certainly *not* met) vs. Hb < 10 g/dL (moderate *likely* met). An intake question asking for a number, or "has a doctor called it severe?", would resolve most of these.
- **E5. Stage 2 splitting problems that reach users verbatim:**
  - A list header is split from its items and shown alone: *"Use any of the following medications:"* (NCT00332033), *"Use of prohibited concomitant medications:"* (NCT00702702), *"…certain MRI characteristics including:"* (NCT03219385).
  - A sub-item loses its parent: NCT00702702 shows *"Prior hysterectomy, or"* on its own. It was actually one way of *defining* "post-menopausal".
  - About 10 criteria arrive as one unsplit semicolon list (NCT01239641).
  - Two unrelated criteria are merged into one (NCT04068766: bupivacaine allergy + planned extra surgery).
- **E6. An inclusion criterion is misfiled as an exclusion** (NCT05108597: *"No other systemic or metabolic disease"* listed under Exclusion). As written, it reads as though healthy patients are excluded. Showing it verbatim under "This trial's exclusion criteria include" would confuse people. This is a registrant error that Stage 1/2 can't detect.
- **E7. Tier D is 82% of criteria (178/216), and the spec doesn't say how to show them.** Several are things only found during the procedure, which no patient can know in advance (*"No ureteral jets observed on ultrasound prior to clamping"*, *"Inadequate ultrasound image quality during … treatment delivery"*). Worth deciding whether those are shown at all.

---

# Per trial
---

## 1. NCT00332033

### What the page shows today

**Where:** hidden from the main list, shown only in the *Excluded trials* drawer.

> **Development of a Non-Invasive Treatment for Uterine Leiomyoma (Fibroids)**  
> Age outside range: trial requires at least 35 Years; you told us 30.0.  
> [This doesn't apply to me — show it anyway]

_If restored, the user sees the full card below._

> ### [Development of a Non-Invasive Treatment for Uterine Leiomyoma (Fibroids)](https://clinicaltrials.gov/study/NCT00332033)
> Uterine leiomyomas (fibroids) represent a major public health problem with few effective therapies. Currently, the only definitive treatment is hysterectomy and women are demanding alternative…
>
> `Testing whether it works` `Not stated` `Drug`
>
> ⚠️ We don't have enough information yet to fully check this trial against our oversight checklist. [What should I look out for?]
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> Uterine leiomyomas (fibroids) represent a major public health problem with few effective therapies. Currently, the only definitive treatment is hysterectomy and women are demanding alternative therapies to surgery. We have developed a new approach to the treatment of uterine fibroids based on collaborative laboratory research into the molecular, ultra-structural, and histopathologic changes that occur with the transformation of normal uterine myocytes into abnormal myocytes comprising uterine fibroids. We have confirmed that excessive, dysregulated collagen production (fibrosis) and abnormal collagen deposition is an underlying etiology in the pathogenesis of leiomyoma. We will test the hypothesis that an anti-tumor drug (Pirfenidone) will decrease the size of clinically relevant leiomyomas by 30%. The specific aim is to compare the effects of pirfenidone with placebo on uterine leiomyoma volume. Thirty-two (32) women will be randomized in a double-blinded treatment design. Inclusion criteria include women that have completed child-bearing, who are candidates for hysterectomy, are using effective contraceptive, and have at least one uterine leiomyoma greater than 4 cm diameter confirmed by ultrasound. Women will be excluded if they have a body mass index greater than 33 kg/m(2), other gynecological diseases, and history of cardiovascular disease or smoking. Response in each treatment group will be assessed by T-2 weighted magnetic resonance imaging (MRI) and 3-D ultrasound imaging studies during the enrollment period. To our knowledge, this will be the first study to document the response of large fibroids to a short-term trial of an anti-tumor drug. The data will be used to further define the role of fibrosis in leiomyoma and establish other clinical trials to thoroughly evaluate such therapeutic approaches for uterine leiomyomas.
>
> **What's involved:** Pirfenidone
>
> **What we found:**
> - Takes place at only one location
> - Everyone gets the new treatment — nothing to compare it against
>
> **FDA-regulated:** Not stated · **Safety committee:** Not stated · **Sponsor type:** NIH · **Locations:** 1

<sub>Computed but not displayed: burden rank 3 (sort key only) · cost: not_stated · oversight status: undetermined (2 met, max possible 7)</sub>

### Eligibility section: per spec §5, not on the page yet

Tally: 0 Tier B, 1 Tier C, 1 pending, 13 Tier D

**Tier C: shown, flagged**

> **This trial's exclusion criteria include:**  
> *"Severe anemia (hct. Less than 30). Mild anemia is common in women with fibroids."*  
> You told us: Moderate anemia. If this doesn't describe your situation, this trial may still be an option.

<sub>concept: anemia severity · qualifier: severe; user said 'moderate'; unresolved against this record's numeric threshold · threshold: hct <30</sub>

**Pending: no spec tier (the persona's answer rules these out). Not shown until the spec decides.**

- *"BMI greater than 33kg/m(2)"* (concept: BMI)

**Tier D: shown with no special framing** (the spec doesn't say *how* yet; the demo shows only a count):

- *"Inability to comply with study visits and requirements."*
- *"History of a serious adverse reaction to study medication."*
- *"Inability to tolerate MRI and 3D ultrasound procedures (i.e. presence of an intra-uterine device (IUD), pacemakers, aneurismal clips or other metallic devices that are not compatible with magnetic resonance imaging)."*
- *"Medical problems including: genetic diseases that cause fibroids, history of thromboembolic (blood clot) events or need for anticoagulation (Coumadin, Heparin, etc.)."*
- *"A history of cancer within the past 5 years."*
- *"Abnormal liver function tests (typically, will be greater than 20% elevation). Mild elevations will be at the discretion of the investigators, but undiagnosed liver conditions will represent an exclusion criterion."*
- *"Pregnancy or lactation. Pregnancy will be evaluated by (Beta)hCG test every 30 days. Patients will be asked to use non-hormonal contraception methods while on study drug."*
- *"Recent rapid growth of fibroids (i.e. doubling in size within one-six months)."*
- *"Use any of the following medications:"* ⚙️ stage-2 artifact: list header split from its items (items 11-13)
- *"Oral, injectable, or inhaled steroids or megesterol within the past year"*
- *"Estrogen or progesterone-containing compounds (including oral contraceptives, hormone replacement therapy, transdermal/injectable/vaginal/oral preparations, herbal medications with estrogenic or anti-estrogenic effects) within the past 8-12 weeks; or GnRH analogs (Danazol) or other compounds that affect menstrual cyclicity"*
- *"Agents like Imidazoles, due to possible interference with metabolism."*
- *"Unevaluated gynecologic abnormalities (unexplained vaginal bleeding, cervical dysplasia, or abnormal adnexal/ovarian mass)."*

---

## 2. NCT00496067

### What the page shows today

**Where:** hidden from the main list, shown only in the *Excluded trials* drawer.

> **Uterine Artery Occlusion for Fibroid Related Bleeding**  
> This trial's status is Terminated.  
> [This doesn't apply to me — show it anyway]

_If restored, the user sees the full card below._

> ### [Uterine Artery Occlusion for Fibroid Related Bleeding](https://clinicaltrials.gov/study/NCT00496067)
> The primary objective of this study is to evaluate the safety and effectiveness of Doppler guided Uterine Artery Occlusion (D-UAO) as treatment for the reduction of fibroid-associated symptoms.
>
> `No FDA phase` `Everyone receives the treatment` `Device`
>
> ⚠️ We don't have enough information yet to fully check this trial against our oversight checklist. [What should I look out for?]
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> The primary objective of this study is to evaluate the safety and effectiveness of Doppler guided Uterine Artery Occlusion (D-UAO) as treatment for the reduction of fibroid-associated symptoms.
>
> **What's involved:** For bilateral occlusion of the uterine arteries
>
> **What we found:**
> - Everyone gets the new treatment — nothing to compare it against
>
> **FDA-regulated:** Not stated · **Safety committee:** Yes · **Sponsor type:** INDUSTRY · **Locations:** 14

<sub>Computed but not displayed: burden rank 2 (sort key only) · cost: not_stated · oversight status: undetermined (1 met, max possible 5)</sub>

### Eligibility section: per spec §5, not on the page yet

Tally: 0 Tier B, 2 Tier C, 0 pending, 13 Tier D

**Tier C: shown, flagged**

> **This trial's exclusion criteria include:**  
> *"Prior endometrial ablation, uterine artery embolization, or uterine artery ligation"*  
> You told us: (not asked). If this doesn't describe your situation, this trial may still be an option.

<sub>concept: compound: prior endometrial ablation OR UAE OR uterine artery ligation · qualifier: persona's 'no prior surgery' covers the surgical part; whether it covers non-surgical procedures (UAE, ablation, MRgFUS) is unresolved · threshold: None</sub>

> **This trial's exclusion criteria include:**  
> *"Poor procedural candidate due to medical conditions as determined by the investigator (e.g. anesthesia class, renal insufficiency, heart disease);"*  
> You told us: (not asked). If this doesn't describe your situation, this trial may still be an option.

<sub>concept: investigator-discretion catch-all · qualifier: as determined by the investigator (inherently subjective) · threshold: None</sub>

**Tier D: shown with no special framing** (the spec doesn't say *how* yet; the demo shows only a count):

- *"Pregnancy as confirmed by positive urine or blood pregnancy test"*
- *"Menopausal as defined by elevated follicle-stimulating hormone (FSH) and decreased oestradiol hormone levels as determined by the hospital local laboratory reference range criteria"*
- *"Presence of any pedunculated sub-mucosal or pedunculated sub-serosal fibroid(s) as determined by MRI, ultrasound or hysteroscopy"*
- *"Presence of an intra-uterine device (IUD)"*
- *"Any hydronephrosis as determined on renal ultrasound prior to the procedure"*
- *"Clinical history of any thrombo-embolic disease or known thrombophilia"*
- *"Blood Urine Nitrogen (BUN) greater than 7.2mmol/L\* and/or serum creatinine greater than 106μmol/L\* unresolved with change in diet or hydration"*
- *"History or current evidence of gynecologic malignancy (confirmed by hysteroscopy or endometrial biopsy), atypical endometrial hyperplasia, or chronic pelvic inflammatory disease"*
- *"Pelvic mass outside the uterus other than uterine fibroids"*
- *"Any current acute or chronic systemic infection or localized pelvic infection, including a urinary tract infection"*
- *"Use of Gonadotropin-Releasing Hormone (GnRH) agonist, danozol or mifepristone within 6-months prior to the start of the study procedure"*
- *"Using anticoagulation therapy (except over the counter treatments (e.g. aspirin)), or have an underlying bleeding disorder"*
- *"Unsuitable for MRI examination (e.g. severe claustrophobia, non-MRI-compatible implanted metalloid devices)"*

---

## 3. NCT00702702

### What the page shows today

**Where:** hidden from the main list, shown only in the *Excluded trials* drawer.

> **Safety and Efficacy of Proellex in Pre-menopausal Anemic Women With Symptomatic Uterine Fibroids**  
> This trial's status is Terminated.  
> [This doesn't apply to me — show it anyway]

_If restored, the user sees the full card below._

> ### [Safety and Efficacy of Proellex in Pre-menopausal Anemic Women With Symptomatic Uterine Fibroids](https://clinicaltrials.gov/study/NCT00702702)
> Eligible female subjects will be randomly assigned to one of the three treatment groups. Subjects will receive 325 mg (65 mg elemental iron) iron supplements to be taken twice daily during study drug…
>
> `Large-scale confirmation` `You may receive a placebo (about 33%)` `Drug`
>
> ⚠️ We don't have enough information yet to fully check this trial against our oversight checklist. [What should I look out for?]
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> Eligible female subjects will be randomly assigned to one of the three treatment groups. Subjects will receive 325 mg (65 mg elemental iron) iron supplements to be taken twice daily during study drug treatment. The study duration is approximately six months, which is comprised of a 4 - 6 week screening period, a three-month drug treatment period, and a one-month follow-up period.
>
> **What's involved:** Proellex 25 mg, 1 - 25 mg capsule and 1 placebo capsule daily for 3 months
>
> **FDA-regulated:** Not stated · **Safety committee:** Yes · **Sponsor type:** INDUSTRY · **Locations:** 30

<sub>Computed but not displayed: burden rank 3 (sort key only) · cost: not_stated · oversight status: undetermined (0 met, max possible 4)</sub>

### Eligibility section: per spec §5, not on the page yet

Tally: 0 Tier B, 1 Tier C, 2 pending, 9 Tier D

**Tier C: shown, flagged**

> **This trial's exclusion criteria include:**  
> *"Females who have undergone a uterine arterial embolization, or endometrial ablation therapy (previous myomectomy is acceptable) for any cause;"*  
> You told us: (not asked). If this doesn't describe your situation, this trial may still be an option.

<sub>concept: compound: prior UAE OR endometrial ablation · qualifier: persona's 'no prior surgery' covers the surgical part; whether it covers non-surgical procedures (UAE, ablation, MRgFUS) is unresolved; prior myomectomy explicitly allowed · threshold: None</sub>

**Pending: no spec tier (the persona's answer rules these out). Not shown until the spec decides.**

- *"Prior hysterectomy, or"* (concept: prior hysterectomy (child of item 0; parent context lost in Stage 2))
- *"Prior bilateral oophorectomy (unilateral oophorectomy is not exclusionary if regular menstruation is occurring);"* (concept: prior bilateral oophorectomy (child of item 0))

**Tier D: shown with no special framing** (the spec doesn't say *how* yet; the demo shows only a count):

- *"Post-menopausal women or women likely to become post-menopausal during the study, defined as one or more of the following:"*
- *"Six months or more (immediately prior to Screening Visit) without a menstrual period, or"*
- *"Documented endometriosis or active pelvic inflammatory disease (PID);"*
- *"Having a diagnosis, or suspected diagnosis, of carcinoma of the breast or reproductive organs;"*
- *"Known active infection with HIV, Hepatitis A, B or C, Gonorrhea, or Chlamydia;"*
- *"Use of prohibited concomitant medications:"* ⚙️ stage-2 artifact: list header split from its items (items 9-11)
- *"Depo-Provera use must cease ten months prior to first dose of study drug, or"*
- *"GnRH agonists use (e.g. Lupron Depot) must cease six months prior to first dose of study drug, or"*
- *"Oral contraceptive or other hormonal treatments use must cease for 30 days prior to the start of the study"*

---

## 4. NCT00995878

### What the page shows today

**Where:** hidden from the main list, shown only in the *Excluded trials* drawer.

> **The FIRSTT: Comparing MRgFUS(MR-guided Focused Ultrasound) Versus UAE (Uterine Artery Embolization)for Uterine Fibroids.**  
> This trial is completed and has no results posted.  
> [This doesn't apply to me — show it anyway]

_If restored, the user sees the full card below._

> ### [The FIRSTT: Comparing MRgFUS(MR-guided Focused Ultrasound) Versus UAE (Uterine Artery Embolization)for Uterine Fibroids.](https://clinicaltrials.gov/study/NCT00995878)
> The primary goal of this study is to compare the safety and effectiveness of two standard fibroid treatments: MRI guided ultrasound surgery (MRgFUS) and uterine artery embolization (UAE). Both…
>
> `Already approved` `All participants receive an active treatment (you may receive the standard treatment rather than the new one)` `Procedure`
>
> ⚠️ We don't have enough information yet to fully check this trial against our oversight checklist. [What should I look out for?]
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> The primary goal of this study is to compare the safety and effectiveness of two standard fibroid treatments: MRI guided ultrasound surgery (MRgFUS) and uterine artery embolization (UAE). Both treatments are approved by the Food and Drug Administration (FDA) for women who do not plan to become pregnant.  A second goal of this study is to better understand which symptoms bother women with fibroids the most. Understanding and addressing the symptoms of clinically-significant uterine fibroids is important in order to optimize treatment outcomes and control health care costs.  Women who are eligible to participate in the study, are randomized to one of two treatment arms (UAE or MRgFUS). Women in both arms will receive treatment but will not be able to choose which treatment she will receive.  A comprehensive assessment of symptoms-including experienced pain- will take place at baseline, 6 weeks, and at 6, 12, 24, and 36 months following treatment with UAE and MRgFUS.
>
> **What's involved:** MRgFUS treatment will take place in a MRI machine and powerful ultrasound waves go through the abdominal wall to destroy the fibroid or fibroids. No incision is made during this treatment and light sedation is required. There are certain fibroids that may not be treated with this technique and there is no treatment of normal uterine tissue.ough the abdominal wall to destroy the fibroid.
>
> **What we found:**
> - Run by a private clinic or individual, not a university, hospital, or government agency
>
> **FDA-regulated:** Not stated · **Safety committee:** Yes · **Sponsor type:** OTHER · **Locations:** 3

<sub>Computed but not displayed: burden rank 5 (sort key only) · cost: not_stated · oversight status: undetermined (1 met, max possible 5)</sub>

### Eligibility section: per spec §5, not on the page yet

Tally: 0 Tier B, 3 Tier C, 1 pending, 13 Tier D

**Tier C: shown, flagged**

> **This trial's exclusion criteria include:**  
> *"Women actively trying for pregnancy or currently pregnant"*  
> You told us: (not asked). If this doesn't describe your situation, this trial may still be an option.

<sub>concept: compound: actively trying to conceive OR currently pregnant · qualifier: 'actively trying' - persona wants children in the future but did not say whether she is trying now · threshold: None</sub>

> **This trial's exclusion criteria include:**  
> *"Prior myomectomy, UAE, or MRgFUS. Previous hysteroscopic or laparoscopic myomectomy for the removal of only pedunculated leiomyomas (as described in #17, below) will be allowed and evaluated on an individual basis to determine eligibility for treatment."*  
> You told us: (not asked). If this doesn't describe your situation, this trial may still be an option.

<sub>concept: compound: prior myomectomy OR UAE OR MRgFUS · qualifier: persona's 'no prior surgery' covers the surgical part; whether it covers non-surgical procedures (UAE, ablation, MRgFUS) is unresolved · threshold: None</sub>

> **This trial's exclusion criteria include:**  
> *"BMI which prohibits subject from fitting in MRI device"*  
> You told us: (not asked). If this doesn't describe your situation, this trial may still be an option.

<sub>concept: BMI / body size vs MRI bore · qualifier: no numeric threshold given · threshold: None</sub>

**Pending: no spec tier (the persona's answer rules these out). Not shown until the spec decides.**

- *"Severe abdominal scarring precluding safe MRgFUS treatment"* (concept: abdominal surgical scarring)

**Tier D: shown with no special framing** (the spec doesn't say *how* yet; the demo shows only a count):

- *"Uterine size \> 20 weeks"*
- *"More than 6 fibroids \> than 3 centimeters in maximal diameter"*
- *"Allergy to either gadolinium or iodinated contrast"*
- *"Implanted metallic device prohibiting MRI"*
- *"Severe claustrophobia"*
- *"Active pelvic infection"*
- *"Intrauterine contraceptive device in place at the time of treatment"*
- *"Current use of GnRH agonists or antagonists"*
- *"Unstable medical conditions requiring additional monitoring during the procedure"*
- *"Bleeding diathesis requiring medical treatment"*
- *"Imaging suggestive of malignant disease of uterus, ovary, or cervix"*
- *"Imaging suggestive of only adenomyosis"*
- *"Pedunculated submucosal or subserosal myoma with a stalk less than 25% of the maximal fibroid diameter"*

---

## 5. NCT01140555

### What the page shows today

**Where:** hidden from the main list, shown only in the *Excluded trials* drawer.

> **A Pilot Study to Determine Optimal Procedure Steps to Obtain and Maintain Uterine Artery Occlusion With the D-UAO Device**  
> This trial's status is Terminated.  
> [This doesn't apply to me — show it anyway]

_If restored, the user sees the full card below._

> ### [A Pilot Study to Determine Optimal Procedure Steps to Obtain and Maintain Uterine Artery Occlusion With the D-UAO Device](https://clinicaltrials.gov/study/NCT01140555)
> This pilot study has a sequential design involving three groups to ensure appropriate development and evaluation of the optimal procedural steps of the D-UAO device and to confirm that those steps…
>
> `No FDA phase` `Everyone receives the treatment` `Device`
>
> ⚠️ We don't have enough information yet to fully check this trial against our oversight checklist. [What should I look out for?]
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> This pilot study has a sequential design involving three groups to ensure appropriate development and evaluation of the optimal procedural steps of the D-UAO device and to confirm that those steps are reproducible in the hands of multiple surgeons.
>
> **What's involved:** GYNECARE GYNOCCLUDE™ Doppler Guided Uterine Artery Occlusion Device
>
> **What we found:**
> - No independent committee watching over participant safety
> - Everyone gets the new treatment — nothing to compare it against
>
> **FDA-regulated:** Not stated · **Safety committee:** No · **Sponsor type:** INDUSTRY · **Locations:** 4

<sub>Computed but not displayed: burden rank 2 (sort key only) · cost: not_stated · oversight status: undetermined (2 met, max possible 6)</sub>

### Eligibility section: per spec §5, not on the page yet

Tally: 0 Tier B, 2 Tier C, 0 pending, 12 Tier D

**Tier C: shown, flagged**

> **This trial's exclusion criteria include:**  
> *"Prior endometrial ablation, uterine artery embolization, or uterine artery ligation."*  
> You told us: (not asked). If this doesn't describe your situation, this trial may still be an option.

<sub>concept: compound: prior endometrial ablation OR UAE OR uterine artery ligation · qualifier: persona's 'no prior surgery' covers the surgical part; whether it covers non-surgical procedures (UAE, ablation, MRgFUS) is unresolved · threshold: None</sub>

> **This trial's exclusion criteria include:**  
> *"In the investigator's opinion, any medical condition or psychiatric illness that could potentially be life threatening or affect their ability to complete the study visits according to this protocol."*  
> You told us: (not asked). If this doesn't describe your situation, this trial may still be an option.

<sub>concept: investigator-discretion catch-all · qualifier: in the investigator's opinion (inherently subjective) · threshold: None</sub>

**Tier D: shown with no special framing** (the spec doesn't say *how* yet; the demo shows only a count):

- *"Pregnancy (As confirmed by a urine pregnancy test at screening and immediately prior to procedure)."*
- *"One or more lower uterine segment fibroids determined through pelvic exam which in the examiner's opinion would prevent proper clamp application."*
- *"Any known contraindications to the contrast agent to be used for the CE-MRI as determined by the study radiologist (for Group 2 and 3 patients only)."*
- *"Pelvic mass outside the uterus suggesting other disease processes."*
- *"An intrauterine device (IUD) in place during the day of procedure."*
- *"Hydronephrosis as determined by interpretation of a pre-procedure renal ultrasound."*
- *"No ureteral jets observed on ultrasound prior to clamping."*
- *"Presence of a pedunculated fibroid determined by ultrasound, hysteroscopy, or saline infused sonography or CE MRI."*
- *"Any current acute or chronic systemic infection or localized pelvic infection, including an unresolved urinary tract infection."*
- *"Clinical history of any thromboembolic disease."*
- *"History of gynecologic malignancy, atypical endometrial hyperplasia, or pelvic inflammatory disease."*
- *"Using anticoagulation therapy (except OTC treatments, e.g. aspirin), or has a known underlying bleeding disorder."*

---

## 6. NCT01239641

### What the page shows today

**Where:** hidden from the main list, shown only in the *Excluded trials* drawer.

> **High Intensity Focused Ultrasound Ablation Virus Myomectomy to Treat Uterine Fibroids**  
> ClinicalTrials.gov could not confirm this trial is still active (status unknown since 2010-11). Last known status before this became unclear: RECRUITING.  
> [This doesn't apply to me — show it anyway]

_If restored, the user sees the full card below._

> ### [High Intensity Focused Ultrasound Ablation Virus Myomectomy to Treat Uterine Fibroids](https://clinicaltrials.gov/study/NCT01239641)
> The purpose of this study is to determine whether HIFU has superiority over traditional surgery on satisfaction and adverse impact.
>
> `Already approved` `Not stated` `Procedure`
>
> ⚠️ We don't have enough information yet to fully check this trial against our oversight checklist. [What should I look out for?]
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> The purpose of this study is to determine whether HIFU has superiority over traditional surgery on satisfaction and adverse impact.
>
> **What's involved:** The term 'high intensity focused ultrasound' means using ultrasound to causes coagulation necrosis to destroy the targeted tissue, in this case, uterine fibroids.
>
> **What we found:**
> - Run by a private clinic or individual, not a university, hospital, or government agency
> - Takes place at only one location
> - Everyone gets the new treatment — nothing to compare it against
>
> **FDA-regulated:** Not stated · **Safety committee:** Yes · **Sponsor type:** OTHER · **Locations:** 1

<sub>Computed but not displayed: burden rank 5 (sort key only) · cost: not_stated · oversight status: undetermined (3 met, max possible 7)</sub>

### Eligibility section: per spec §5, not on the page yet

Tally: 0 Tier B, 0 Tier C, 0 pending, 1 Tier D

**Tier D: shown with no special framing** (the spec doesn't say *how* yet; the demo shows only a count):

- *"Cervical fibroids; Subserosal fibroids with pedicle, the width of pedicle≤ 2cm; Type 0 submucosal fibroids according to European Gynecologic Endoscopy classification; Combined with acute reproductive inflammation, or other benign and malignant gynecological diseases such as endometriosis, ovarian cancer; Pregnant (pregnancy test is positive), and lactating women; Allergy to MRI contrast agent; The history of collagen connective tissue, radiotherapy, especially abdominal radiotherapy; Surgical and anesthetic contraindications such as serious cardiac, vascular and other systemic diseases; Poor compliance; Patients who are not subject to experimental design."* ⚙️ stage-2 artifact: ~10 separate criteria in one unsplit semicolon list

---

## 7. NCT01280045

### What the page shows today

**Where:** hidden from the main list, shown only in the *Excluded trials* drawer.

> **Influence of Aromatase Inhibitors and GnRH Analogs to Treat Uterine Leiomyoma by Vaginal Hysterectomy**  
> Age outside range: trial requires at least 40 Years; you told us 30.0.  
> [This doesn't apply to me — show it anyway]

_If restored, the user sees the full card below._

> ### [Influence of Aromatase Inhibitors and GnRH Analogs to Treat Uterine Leiomyoma by Vaginal Hysterectomy](https://clinicaltrials.gov/study/NCT01280045)
> The investigators aimed to assess if use of aromatase inhibitors could decrease volume of uterine leiomyoma and cause same percentage of adverse effects during its use compared to GnRH analogs.
>
> `No FDA phase` `All participants receive an active treatment (you may receive the standard treatment rather than the new one)` `Procedure`
>
> ⚠️ We don't have enough information yet to fully check this trial against our oversight checklist. [What should I look out for?]
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> The investigators aimed to assess if use of aromatase inhibitors could decrease volume of uterine leiomyoma and cause same percentage of adverse effects during its use compared to GnRH analogs.
>
> **What's involved:** GOSERELINE ACETATE 10.8 MG FOR THREE MONTHS; ANASTROZOL ACETATE FOR THREE MONTHS
>
> **What we found:**
> - Run by a private clinic or individual, not a university, hospital, or government agency
> - No independent committee watching over participant safety
>
> **FDA-regulated:** Not stated · **Safety committee:** No · **Sponsor type:** OTHER · **Locations:** 0

<sub>Computed but not displayed: burden rank 5 (sort key only) · cost: not_stated · oversight status: undetermined (2 met, max possible 6)</sub>

### Eligibility section: per spec §5, not on the page yet

Tally: 0 Tier B, 0 Tier C, 0 pending, 1 Tier D

**Tier D: shown with no special framing** (the spec doesn't say *how* yet; the demo shows only a count):

- *"ACTIVE GYNECOLOGIC MALIGNANCY"*

---

## 8. NCT01539187

### What the page shows today

**Where:** hidden from the main list, shown only in the *Excluded trials* drawer.

> **Fibroid Ablation Study - Large Fibroids**  
> This trial's status is Terminated.  
> [This doesn't apply to me — show it anyway]

_If restored, the user sees the full card below._

> ### [Fibroid Ablation Study - Large Fibroids](https://clinicaltrials.gov/study/NCT01539187)
> The purpose of this study is to establish the effectiveness and confirm the safety of the VizAblate System in the ablation of large (\> 5 cm) symptomatic uterine fibroids.
>
> `No FDA phase` `Everyone receives the treatment` `Device`
>
> ⚠️ We don't have enough information yet to fully check this trial against our oversight checklist. [What should I look out for?]
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> The purpose of this study is to establish the effectiveness and confirm the safety of the VizAblate System in the ablation of large (\> 5 cm) symptomatic uterine fibroids.
>
> **What's involved:** VizAblate enables a minimally invasive procedure to visualize, target, and ablate uterine fibroids using intrauterine ultrasound and radiofrequency (RF) energy
>
> **What we found:**
> - No independent committee watching over participant safety
> - Everyone gets the new treatment — nothing to compare it against
>
> **FDA-regulated:** Not stated · **Safety committee:** No · **Sponsor type:** INDUSTRY · **Locations:** 10

<sub>Computed but not displayed: burden rank 1 (sort key only) · cost: not_stated · oversight status: undetermined (2 met, max possible 6)</sub>

### Eligibility section: per spec §5, not on the page yet

Tally: 1 Tier B, 3 Tier C, 0 pending, 21 Tier D

**Tier B: downranked, shown inline**

> **This trial's exclusion criteria include:**  
> *"Desire for current or future fertility"*  
> You told us: I want to have children in the future. If this doesn't describe your situation, this trial may still be an option.

<sub>concept: fertility/future pregnancy intent · qualifier: current or future · threshold: None</sub>

**Tier C: shown, flagged**

> **This trial's exclusion criteria include:**  
> *"Hemoglobin \< 6 g/dl"*  
> You told us: Moderate anemia. If this doesn't describe your situation, this trial may still be an option.

<sub>concept: anemia severity · qualifier: user said 'moderate'; unresolved against this record's numeric threshold (WHO 'moderate' is roughly 8-10.9 g/dL, so likely not met) · threshold: Hb <6 g/dL</sub>

> **This trial's exclusion criteria include:**  
> *"Previous uterine artery embolization"*  
> You told us: (not asked). If this doesn't describe your situation, this trial may still be an option.

<sub>concept: prior UAE · qualifier: UAE is a radiology procedure; unclear whether 'no prior surgery' covers it · threshold: None</sub>

> **This trial's exclusion criteria include:**  
> *"Previous surgical or ablative treatment for fibroids or menorrhagia within 12 months prior to screening"*  
> You told us: No prior surgery. If this doesn't describe your situation, this trial may still be an option.

<sub>concept: compound: prior surgical OR ablative fibroid/bleeding treatment · qualifier: persona's 'no prior surgery' covers the surgical part; whether it covers non-surgical procedures (UAE, ablation, MRgFUS) is unresolved · threshold: within 12 months</sub>

**Tier D: shown with no special framing** (the spec doesn't say *how* yet; the demo shows only a count):

- *"Presence of type 0 intracavitary fibroids"*
- *"Target fibroid \> 10cm in maximum diameter"*
- *"Abnormality of the endometrial cavity that obstructs access of the treatment device"*
- *"Postmenopausal"*
- *"Evidence of disorders of hemostasis"*
- *"Use of GnRH agonist or depomedroxyprogesterone acetate or other implantable or injectable progestin and/or estrogen, SERM or SPRM within the last 6 months prior to screening"*
- *"Evidence for current cervical dysplasia (CIN II or greater)"*
- *"Endometrial hyperplasia"*
- *"Confirmed abdominal / pelvic malignancy within previous five years"*
- *"Active pelvic infection or positive screen for pelvic gonorrhea or chlamydia"*
- *"Clinically significant adenomyosis"*
- *"Current use of anticoagulant therapy"*
- *"Major medical or psychiatric illness affecting general health or ability to adhere to follow-up"*
- *"Contraindication to MRI"*
- *"Renal insufficiency"*
- *"Uncontrolled hypertension lasting 2 years or more"*
- *"Calcified fibroids"*
- *"Presence of extrauterine pelvic mass"*
- *"Presence of tubal implant for sterilization"*
- *"Previous pelvic irradiation"*
- *"Endometrial cavity length \< 4.5 cm"*

---

## 9. NCT02123069

### What the page shows today

**Where:** hidden from the main list, shown only in the *Excluded trials* drawer.

> **Vascular Function and Uterine Fibroids**  
> This trial is completed and has no results posted.  
> [This doesn't apply to me — show it anyway]

_If restored, the user sees the full card below._

> ### [Vascular Function and Uterine Fibroids](https://clinicaltrials.gov/study/NCT02123069)
> The purpose of this study is to learn how uterine fibroids may be connected to heart disease and high blood pressure. It is not known what causes fibroids, but they frequently occur in women who also…
>
> `No FDA phase` `Not stated` `No treatment given`
>
> 🚩 **Worth a closer look:** this trial meets 4 of 8 factors on our oversight checklist. Most of these are normal on their own for small academic studies — together, they're worth asking the trial team about before you decide. [What should I look out for?]
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> The purpose of this study is to learn how uterine fibroids may be connected to heart disease and high blood pressure. It is not known what causes fibroids, but they frequently occur in women who also have high blood pressure, heart disease, and stroke. The investigators of this study want to learn if certain changes in the blood vessels or nerve activity can put women at risk for these diseases and for fibroids.
>
> **What we found:**
> - Run by a private clinic or individual, not a university, hospital, or government agency
> - Takes place at only one location
> - No independent committee watching over participant safety
> - Everyone gets the new treatment — nothing to compare it against
>
> **FDA-regulated:** Not stated · **Safety committee:** No · **Sponsor type:** OTHER · **Locations:** 1

<sub>Computed but not displayed: burden rank 0 (sort key only) · cost: not_stated · oversight status: flagged (4 met, max possible 8)</sub>

### Eligibility section: per spec §5, not on the page yet

Tally: 0 Tier B, 0 Tier C, 1 pending, 9 Tier D

**Pending: no spec tier (the persona's answer rules these out). Not shown until the spec decides.**

- *"BMI higher than 30"* (concept: BMI)

**Tier D: shown with no special framing** (the spec doesn't say *how* yet; the demo shows only a count):

- *"Postmenopausal"*
- *"Pregnant or currently breastfeeding"*
- *"Using blood pressure medications or anti-depression medications"*
- *"High blood pressure"*
- *"Diabetes"*
- *"Disease in the kidneys, lungs, or blood vessels"*
- *"Chronic diseases (for example: Crohn's disease, rheumatoid arthritis, bipolar mood disorder, etc.)"*
- *"Smoker"*
- *"High cholesterol"*

---

## 10. NCT03103087

### What the page shows today

**Where:** main list.

> ### [LIBERTY 2: Efficacy & Safety Study of Relugolix in Women With Heavy Menstrual Bleeding Associated With Uterine Fibroids](https://clinicaltrials.gov/study/NCT03103087)
> The purpose of this study is to determine the benefit of relugolix 40 milligrams (mg) once a day co-administered with estradiol (E2) 1 mg and norethindrone acetate (NETA) 0.5 mg compared with placebo…
>
> `Large-scale confirmation` `You may receive a placebo (about 33%)` `Drug`
>
> ⚠️ This trial has finished and posted results. See the full results on its registry page.
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> The purpose of this study is to determine the benefit of relugolix 40 milligrams (mg) once a day co-administered with estradiol (E2) 1 mg and norethindrone acetate (NETA) 0.5 mg compared with placebo for 24 weeks on heavy menstrual bleeding associated with uterine fibroids.
>
> **What's involved:** Relugolix (40 mg) tablet administered orally once daily.
>

<sub>Computed but not displayed: burden rank 3 (sort key only) · cost: not_stated · oversight status: not_flagged (0 met, max possible 3)</sub>

### Eligibility section: per spec §5, not on the page yet

Tally: 0 Tier B, 1 Tier C, 0 pending, 5 Tier D

**Tier C: shown, flagged**

> **This trial's exclusion criteria include:**  
> *"Has a weight that exceeds the weight limit of the DXA scanner or has a condition that precludes an adequate DXA measurement at the lumbar spine and proximal femur."*  
> You told us: (not asked). If this doesn't describe your situation, this trial may still be an option.

<sub>concept: body weight vs DXA scanner limit · qualifier: scanner-specific limit, no number; persona gave BMI not weight · threshold: None</sub>

**Tier D: shown with no special framing** (the spec doesn't say *how* yet; the demo shows only a count):

- *"Has transvaginal and/or transabdominal ultrasound during the screening period demonstrating pathology other than uterine fibroids that could be responsible for or contributing to the participant's heavy menstrual bleeding."*
- *"Has known rapidly enlarging uterine fibroids in the opinion of the investigator."*
- *"Has a history of or currently has osteoporosis, or other metabolic bone disease, hyperparathyroidism, hyperprolactinemia, hyperthyroidism, anorexia nervosa, or low traumatic (from the standing position) or atraumatic fracture (toe, finger, skull, face and ankle fractures are allowed). A history of successfully treated hyperparathyroidism, hyperprolactinemia, or hyperthyroidism is allowed if the participant's bone mineral density is within normal limits."*
- *"Has a history of the use of bisphosphonates, calcitonin, calcitriol, ipriflavone, teriparatide, denosumab, or any medication other than calcium and vitamin D preparations to treat bone mineral density loss."*
- *"Has been a participant in an investigational drug or device study within the 1 month prior to the first screening visit."*

---

## 11. NCT03219385

### What the page shows today

**Where:** hidden from the main list, shown only in the *Excluded trials* drawer.

> **Directed Ablation of Uterine Fibroids Using a Noninvasive Approach**  
> ClinicalTrials.gov could not confirm this trial is still active (status unknown since 2018-03). Last known status before this became unclear: NOT_YET_RECRUITING.  
> [This doesn't apply to me — show it anyway]

_If restored, the user sees the full card below._

> ### [Directed Ablation of Uterine Fibroids Using a Noninvasive Approach](https://clinicaltrials.gov/study/NCT03219385)
> The purpose of this clinical study is to assess the safety and effectiveness of the Mirabilis System for treating uterine fibroids in women who are seeking relief from fibroid-related abnormal…
>
> `No FDA phase` `Everyone receives the treatment` `Device`
>
> ⚠️ We don't have enough information yet to fully check this trial against our oversight checklist. [What should I look out for?]
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> The purpose of this clinical study is to assess the safety and effectiveness of the Mirabilis System for treating uterine fibroids in women who are seeking relief from fibroid-related abnormal uterine bleeding but want to avoid hysterectomies or other surgical procedures. The Mirabilis System is an investigational device that delivers high-intensity focused ultrasound (HIFU) to the uterus using integrated ultrasound imaging guidance to offer noninvasive treatment for uterine fibroids. With the Mirabilis System, HIFU is applied noninvasively through the skin using an applicator that is placed against the abdomen. No incisions or surgical procedures are required. During this study, eligible patients will have one or more fibroids treated with the Mirabilis System and will then remain in the study for a total of 36 months after treatment to monitor the occurrence of adverse events. Primary endpoints will be assessed at 12 months after treatment, while secondary endpoints will be assessed at variable times ranging from immediately after treatment up to 36 months after treatment.
>
> **What's involved:** The intervention is a transabdominal treatment performed with the Mirabilis System, during which high-intensity focused ultrasound (HIFU) is applied noninvasively through the skin using an applicator placed against the abdomen. One or more appropriately selected uterine fibroids will be treated with HIFU using integrated ultrasound imaging to guide the treatment. HIFU causes localized heating and mechanical effects to develop in the targeted fibroid(s) that result in therapeutic destruction of the fibroid tissue, leading to improvement in related symptoms.
>
> **What we found:**
> - No independent committee watching over participant safety
> - Everyone gets the new treatment — nothing to compare it against
> - Uses a device that hasn't been FDA-approved
>
> **FDA-regulated:** Yes · **Safety committee:** No · **Sponsor type:** INDUSTRY · **Locations:** 0

<sub>Computed but not displayed: burden rank 4 (sort key only) · cost: not_stated · oversight status: undetermined (3 met, max possible 5)</sub>

### Eligibility section: per spec §5, not on the page yet

Tally: 1 Tier B, 4 Tier C, 2 pending, 32 Tier D

**Tier B: downranked, shown inline**

> **This trial's exclusion criteria include:**  
> *"Patients who are pregnant, suspected to be pregnant, or wish to become pregnant."*  
> You told us: (not asked). If this doesn't describe your situation, this trial may still be an option.

<sub>concept: compound: pregnant OR suspected pregnant OR wish to become pregnant · qualifier: persona meets the 'wish to become pregnant' part - one met part is enough · threshold: None</sub>

**Tier C: shown, flagged**

> **This trial's exclusion criteria include:**  
> *"Patients who within 6 months prior to enrollment had procedures or surgery for the fibroid(s) to be treated as part of this clinical study."*  
> You told us: No prior surgery. If this doesn't describe your situation, this trial may still be an option.

<sub>concept: compound: recent fibroid procedure OR surgery · qualifier: persona's 'no prior surgery' covers the surgical part; whether it covers non-surgical procedures (UAE, ablation, MRgFUS) is unresolved · threshold: within 6 months</sub>

> **This trial's exclusion criteria include:**  
> *"Patients with anemia (hematocrit \< 30)."*  
> You told us: Moderate anemia. If this doesn't describe your situation, this trial may still be an option.

<sub>concept: anemia severity · qualifier: user said 'moderate'; unresolved against this record's numeric threshold · threshold: hct <30</sub>

> **This trial's exclusion criteria include:**  
> *"Patients with known or suspected adhesions in the HIFU beam path. This includes patients who have had abdominoplasty, multiple abdominal surgeries, documented abdominal or pelvic adhesions observed during any prior laparotomy or laparoscopy, surgical mesh placement in the lower abdomen, abdominal abscess such as ruptured appendicitis and tubo-ovarian abscess, or multiple liposuction procedures of the lower abdomen."*  
> You told us: No prior surgery. If this doesn't describe your situation, this trial may still be an option.

<sub>concept: compound: adhesions in beam path (multiple surgeries OR documented adhesions OR mesh OR abdominal abscess OR liposuction) · qualifier: surgical parts not met per persona; abscess-related adhesions not asked · threshold: None</sub>

> **This trial's exclusion criteria include:**  
> *"Any other reason for which the individual patient is not appropriate or suitable for participation."*  
> You told us: (not asked). If this doesn't describe your situation, this trial may still be an option.

<sub>concept: investigator-discretion catch-all · qualifier: 'any other reason' (inherently subjective) · threshold: None</sub>

**Pending: no spec tier (the persona's answer rules these out). Not shown until the spec decides.**

- *"Patients with visible or suspected scars that are likely to be in the potential HIFU beam path."* (concept: abdominal surgical scarring in beam path)
- *"Patients with a history of abdominoplasty or liposuction in the potential HIFU beam path."* (concept: prior abdominoplasty or liposuction in beam path (cosmetic surgery))

**Tier D: shown with no special framing** (the spec doesn't say *how* yet; the demo shows only a count):

- *"Patients unable or unwilling to use only the sanitary products provided by Sponsor during their participation in the study."*
- *"Patients with fibroids that are deeper than the maximal treatment depth of the Mirabilis System."*
- *"Patients with fibroids that have certain MRI characteristics including:"* ⚙️ stage-2 artifact: list header split from its items (items 4-7)
- *"A hyper-intense appearance on T2-weighted MRI where the fibroid tissue appears brighter than surrounding myometrium"*
- *"Features consistent with high perfusion, low perfusion, non-perfusion, infarct, or ischemia on gadolinium-enhanced MRI"*
- *"Features consistent with extensive degeneration"*
- *"Fibroids are not quantifiable on MRI"*
- *"Any endometrial polyp 1 cm or larger"*
- *"Type 0 fibroids (pedunculated intracavitary)"*
- *"Patients with known endometrial hyperplasia."*
- *"Patients planning or seeking additional therapies for the treatment of fibroids and/or abnormal uterine bleeding."*
- *"Patients with other pelvic masses of unknown etiology."*
- *"Patients who are postmenopausal."*
- *"Patients with an active diagnosis of cancer of any type."*
- *"Patients on hormone therapy such as Depo-Provera, Lupron, etc."*
- *"Patients with known or suspected bleeding disorders."*
- *"Patients currently taking anticoagulant therapy."*
- *"Patients with known or suspected endometriosis, adenomyosis, endometrial hyperplasia, and/or active pelvic infection."*
- *"Patients with an IUD or other implants that cannot be removed from the potential HIFU beam path prior to treatment."*
- *"Patients who have sensory loss or dysesthesia in the area to be treated."*
- *"Patients who currently use illicit drug(s) or abuse alcohol (defined as regular consumption of ≥ 4 alcoholic drinks per day)."*
- *"Patients participating in other clinical studies, except observational or registry studies."*
- *"Patients unable to tolerate gadolinium enhanced MRI procedures."*
- *"Patients with significant systemic disease."*
- *"Patients who cannot or are unlikely to adhere to the study schedule."*
- *"Patients with a significant psychiatric condition."*
- *"Patients who lack the capacity to self-consent."*
- *"Patients with chronic steroid use."*
- *"Patients on immunosuppressive therapy."*
- *"Inadequate ultrasound image quality during pre-treatment planning or treatment delivery."*
- *"The uterus size does not allow the Safety Margin to fit entirely within the uterus while the Target Volume is positioned on the fibroid to be treated."*
- *"Bowel, bladder, bone, or other sensitive tissue cannot be removed from or avoided by the HIFU beam path."*

---

## 12. NCT03369600

### What the page shows today

**Where:** hidden from the main list, shown only in the *Excluded trials* drawer.

> **Characterisation of Uterine Fibroid Tissue Stiffness**  
> ClinicalTrials.gov could not confirm this trial is still active (status unknown since 2023-05). Last known status before this became unclear: ENROLLING_BY_INVITATION.  
> [This doesn't apply to me — show it anyway]

_If restored, the user sees the full card below._

> ### [Characterisation of Uterine Fibroid Tissue Stiffness](https://clinicaltrials.gov/study/NCT03369600)
> Uterine fibroids (leiomyomas, myomas, fibroids) are benign tumors of the uterus that can cause heavy menstrual bleeding, pain, and/or infertility. Fibroids can be managed with medication, surgery, or…
>
> `No FDA phase` `Everyone receives the treatment` `Device`
>
> 🚩 **Worth a closer look:** this trial meets 5 of 8 factors on our oversight checklist. Most of these are normal on their own for small academic studies — together, they're worth asking the trial team about before you decide. [What should I look out for?]
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> Uterine fibroids (leiomyomas, myomas, fibroids) are benign tumors of the uterus that can cause heavy menstrual bleeding, pain, and/or infertility. Fibroids can be managed with medication, surgery, or interventional radiology. While conservative methods that avoid surgical risks and complications are becoming more common, there are limitations to medical therapies including side effects, short durations of use, and incomplete response to treatment. To optimize patient outcomes, it is imperative clinicians and researchers better understand which patients may benefit from medical therapies and which may not. Fibroids with less blood supply can degenerate and take on a variety of histological characteristics (e.g. cystic, red, fatty, calcific) which may decrease response to medical management. These histological characteristics in degenerated fibroids correspond to altered mechanical properties, ranging from very soft to very hard. There is currently no guidance on how to predict medical responsiveness based on such fibroid characteristics. As a result, physicians treat patients empirically with medications, without the ability to counsel on effectiveness or failure rates. Our research goal is to understand if and how uterine fibroid tissue stiffness can predict response to medical therapies. To achieve this, the investigators will use a new ultrasound technology, called shear wave elastography (SWE), that non-invasively measures tissue stiffness and is currently used in practice for staging of chronic liver diseases; however, given that this technology is very new, evidence of its clinical application in gynecology is limited. Through implementing an innovative and multidisciplinary approach, the investigators will (1) systematically establish SWE as a feasible and reliable tool for measuring non-neoplastic myometrial and uterine fibroid tissue stiffness, and (2) use SWE to classify and monitor fibroid tissue properties in pre-menopausal women undergoing medical intervention for symptomatic uterine fibroids. Understanding the connection between pathological tissue properties and the success of medical therapies is essential to streamline assessment and intervention planning and improve overall patient outcomes for the many Canadian women who suffer from uterine fibroids.
>
> **What's involved:** Consented women will attend 2+ sessions where they will be imaged using the Supersonic Imagine Aixplorer for Shear Wave Elastography imaging.
>
> **What we found:**
> - Run by a private clinic or individual, not a university, hospital, or government agency
> - Not regulated by the FDA
> - Takes place at only one location
> - No independent committee watching over participant safety
> - Everyone gets the new treatment — nothing to compare it against
>
> **FDA-regulated:** No · **Safety committee:** No · **Sponsor type:** OTHER · **Locations:** 1

<sub>Computed but not displayed: burden rank 1 (sort key only) · cost: not_stated · oversight status: flagged (5 met, max possible 8)</sub>

### Eligibility section: per spec §5, not on the page yet

Tally: 0 Tier B, 0 Tier C, 2 pending, 3 Tier D

**Pending: no spec tier (the persona's answer rules these out). Not shown until the spec decides.**

- *"history of caesarean delivery"* (concept: prior caesarean delivery (surgery))
- *"previous uterine surgery"* (concept: prior uterine surgery)

**Tier D: shown with no special framing** (the spec doesn't say *how* yet; the demo shows only a count):

- *"confirmed or suspected uterine cancer"*
- *"pregnancy"*
- *"\<6months post-partum"*

---

## 13. NCT04068766

### What the page shows today

**Where:** hidden from the main list, shown only in the *Excluded trials* drawer.

> **Efficacy of Paracervical Block in Laparoscopic Myomectomy: a Randomized Controlled Trial (PALM)**  
> ClinicalTrials.gov could not confirm this trial is still active (status unknown since 2019-08). Last known status before this became unclear: RECRUITING.  
> [This doesn't apply to me — show it anyway]

_If restored, the user sees the full card below._

> ### [Efficacy of Paracervical Block in Laparoscopic Myomectomy: a Randomized Controlled Trial (PALM)](https://clinicaltrials.gov/study/NCT04068766)
> It remains controversial whether paracervical block should be performed as a powerful strategy for pain relief in laparoscopic myomectomy (LM), because convincing conclusions are difficult to draw…
>
> `No FDA phase` `You may receive a placebo (about 50%)` `Device + Drug`
>
> ⚠️ We don't have enough information yet to fully check this trial against our oversight checklist. [What should I look out for?]
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> It remains controversial whether paracervical block should be performed as a powerful strategy for pain relief in laparoscopic myomectomy (LM), because convincing conclusions are difficult to draw because of the heterogeneous and contradictory nature of the literature. Therefore, the aim of this study was to evaluate the efficacy of paracervical blocks using with 0.5% bupivacaine prior to LM for benign gynecologic conditions on postoperative pain relief.
>
> **What's involved:** The paracervical injection with 10 mL of 0.5% bupivacaine plus 1:200,000 epinephrine or normal saline was administrated by the second assistant surgeon into the cervicovaginal junction at 3 and 9 o'clock with a depth of 1 cm after intubation but before fixation of uterine manipulator onto the cervix.
>
> **What we found:**
> - Run by a private clinic or individual, not a university, hospital, or government agency
> - Not regulated by the FDA
> - No independent committee watching over participant safety
>
> **FDA-regulated:** No · **Safety committee:** No · **Sponsor type:** OTHER · **Locations:** 2

<sub>Computed but not displayed: burden rank 3 (sort key only) · cost: not_stated · oversight status: undetermined (3 met, max possible 6)</sub>

### Eligibility section: per spec §5, not on the page yet

Tally: 0 Tier B, 0 Tier C, 1 pending, 5 Tier D

**Pending: no spec tier (the persona's answer rules these out). Not shown until the spec decides.**

- *"history of cervical surgery such as conization or cerclage"* (concept: prior cervical surgery (conization, cerclage))

**Tier D: shown with no special framing** (the spec doesn't say *how* yet; the demo shows only a count):

- *"inability to perform the paracervical block due to anatomical abnormalities (i.e., very atrophic or small cervix)"*
- *"allergy to bupivacaine, planned concomitant surgical procedures involving extensive additional tissue manipulation such as pelvic lymph node dissection"* ⚙️ stage-2 artifact: two criteria merged - bupivacaine allergy, planned extensive concomitant surgery
- *"any concomitant surgery of pelvic floor repair (uterosacral ligament suspension or sacrocolpopexy) or vaginal procedure (anterior or posterior colporrhaphy or mid-urethral slings)"*
- *"previously taking opioids for chronic pain"*
- *"inability to accurately express their pain"*

---

## 14. NCT04426760

### What the page shows today

**Where:** hidden from the main list, shown only in the *Excluded trials* drawer.

> **Fibroids and Infertility - a Study of the Significance of Removal of Fibroids With Regard to Endometrial Receptivity**  
> ClinicalTrials.gov could not confirm this trial is still active (status unknown since 2020-06). Last known status before this became unclear: RECRUITING.  
> [This doesn't apply to me — show it anyway]

_If restored, the user sees the full card below._

> ### [Fibroids and Infertility - a Study of the Significance of Removal of Fibroids With Regard to Endometrial Receptivity](https://clinicaltrials.gov/study/NCT04426760)
> We aim to explore some of the molecular factors that reduce fertility for women with leiomyomas, taking into account leiomyoma location, size, number and vascularity. Tissue samples from the…
>
> `No FDA phase` `Not stated` `No treatment given`
>
> 🚩 **Worth a closer look:** this trial meets 5 of 8 factors on our oversight checklist. Most of these are normal on their own for small academic studies — together, they're worth asking the trial team about before you decide. [What should I look out for?]
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> We aim to explore some of the molecular factors that reduce fertility for women with leiomyomas, taking into account leiomyoma location, size, number and vascularity. Tissue samples from the endometrium and leiomyomas will be obtained during the mid secretory phase before and 3-6 months after surgical excision for a comprehensive search for key molecular derangements.
>
> **What we found:**
> - Run by a private clinic or individual, not a university, hospital, or government agency
> - Not regulated by the FDA
> - Takes place at only one location
> - No independent committee watching over participant safety
> - Everyone gets the new treatment — nothing to compare it against
>
> **FDA-regulated:** No · **Safety committee:** No · **Sponsor type:** OTHER · **Locations:** 1

<sub>Computed but not displayed: burden rank 0 (sort key only) · cost: not_stated · oversight status: flagged (5 met, max possible 8)</sub>

### Eligibility section: per spec §5, not on the page yet

Tally: 0 Tier B, 1 Tier C, 0 pending, 10 Tier D

**Tier C: shown, flagged**

> **This trial's exclusion criteria include:**  
> *"No treatment indication (no symptoms and/or no desire for fertility)"*  
> You told us: I want to have children in the future. If this doesn't describe your situation, this trial may still be an option.

<sub>concept: compound: no treatment indication - no symptoms AND/OR no desire for fertility · qualifier: persona wants fertility so that part is not met; symptoms not asked; 'and/or' makes the logic ambiguous · threshold: None</sub>

**Tier D: shown with no special framing** (the spec doesn't say *how* yet; the demo shows only a count):

- *"Contraindication for surgery"*
- *"Known endometriosis"*
- *"Known PCOS"*
- *"Untreated hydrosalpinx"*
- *"Malignancy; gynaecological or other location"*
- *"Pre-malignant or malignant pap smear or endometrial biopsy"*
- *"Hormonal treatment including ulipristal acetat and levonorgestrel intrauterine device last three months before inclusion in the study"*
- *"Ongoing treatment with GnRH analogue"*
- *"Pregnancy last 3 months"*
- *"Ongoing lactation"*

---

## 15. NCT05025410

### What the page shows today

**Where:** hidden from the main list, shown only in the *Excluded trials* drawer.

> **Remimazolam and Remifentanil Without Neuromuscular Blocking Agent**  
> This trial is completed and has no results posted.  
> [This doesn't apply to me — show it anyway]

_If restored, the user sees the full card below._

> ### [Remimazolam and Remifentanil Without Neuromuscular Blocking Agent](https://clinicaltrials.gov/study/NCT05025410)
> Remimazolam is a novel drug approved for induction and maintenance of general anesthesia. This study aims to check the appropriate dose and patient response by administering remimazolam and…
>
> `No FDA phase` `Everyone receives the treatment` `No treatment given`
>
> 🚩 **Worth a closer look:** this trial meets 5 of 8 factors on our oversight checklist. Most of these are normal on their own for small academic studies — together, they're worth asking the trial team about before you decide. [What should I look out for?]
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> Remimazolam is a novel drug approved for induction and maintenance of general anesthesia. This study aims to check the appropriate dose and patient response by administering remimazolam and remifentanil in surgery that does not require a neuromuscular blocking agents.
>
> **What we found:**
> - Run by a private clinic or individual, not a university, hospital, or government agency
> - Not regulated by the FDA
> - Takes place at only one location
> - No independent committee watching over participant safety
> - Everyone gets the new treatment — nothing to compare it against
>
> **FDA-regulated:** No · **Safety committee:** No · **Sponsor type:** OTHER · **Locations:** 1

<sub>Computed but not displayed: burden rank 0 (sort key only) · cost: not_stated · oversight status: flagged (5 met, max possible 8)</sub>

### Eligibility section: per spec §5, not on the page yet

Tally: 0 Tier B, 0 Tier C, 1 pending, 7 Tier D

**Pending: no spec tier (the persona's answer rules these out). Not shown until the spec decides.**

- *"Patients with BMI greater than 30 and less than 18.5"* (concept: BMI)

**Tier D: shown with no special framing** (the spec doesn't say *how* yet; the demo shows only a count):

- *"Underlying diseases: liver, kidney, brain nervous system, glaucoma"*
- *"Patients diagnosed with sleep apnea"*
- *"Alcohol or drug dependent patients"*
- *"Patients with severe or acute respiratory failure"*
- *"Lactose intolerance"*
- *"Dextran 40 hypersensitivity"*
- *"Patients in shock or coma"*

---

## 16. NCT05108597

### What the page shows today

**Where:** hidden from the main list, shown only in the *Excluded trials* drawer.

> **Effect of Rectal Misoprostol in Reducing Intra-operative Blood Loss During Myomectomy**  
> This trial is completed and has no results posted.  
> [This doesn't apply to me — show it anyway]

_If restored, the user sees the full card below._

> ### [Effect of Rectal Misoprostol in Reducing Intra-operative Blood Loss During Myomectomy](https://clinicaltrials.gov/study/NCT05108597)
> A total of 200 women for elective abdominal myomectomy were randomly allocated into two groups.

100 women in experimental group were administered 400ug Misoprostol (2 tablets of Prosotec®) through…
>
> `Large-scale confirmation` `Not stated` `Drug`
>
> 🚩 **Worth a closer look:** this trial meets 4 of 8 factors on our oversight checklist. Most of these are normal on their own for small academic studies — together, they're worth asking the trial team about before you decide. [What should I look out for?]
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> A total of 200 women for elective abdominal myomectomy were randomly allocated into two groups.  100 women in experimental group were administered 400ug Misoprostol (2 tablets of Prosotec®) through the rectal route prior to surgery and 100 were in control group, in which no drug was administered.
>
> **What's involved:** 400ug misoprostol will be administered through rectal route, 1 hour before surgery to assess its effect on intra-operative blood loss during myomectomy
>
> **What we found:**
> - Run by a private clinic or individual, not a university, hospital, or government agency
> - Not regulated by the FDA
> - Takes place at only one location
> - No independent committee watching over participant safety
>
> **FDA-regulated:** No · **Safety committee:** No · **Sponsor type:** OTHER · **Locations:** 1

<sub>Computed but not displayed: burden rank 3 (sort key only) · cost: not_stated · oversight status: flagged (4 met, max possible 7)</sub>

### Eligibility section: per spec §5, not on the page yet

Tally: 0 Tier B, 1 Tier C, 0 pending, 2 Tier D

**Tier C: shown, flagged**

> **This trial's exclusion criteria include:**  
> *"Pre-operative Hemoglobin \< 10 g/dl"*  
> You told us: Moderate anemia. If this doesn't describe your situation, this trial may still be an option.

<sub>concept: anemia severity · qualifier: user said 'moderate'; unresolved against this record's numeric threshold (WHO 'moderate' ~8-10.9 g/dL overlaps this threshold - likely met) · threshold: Hb <10 g/dL</sub>

**Tier D: shown with no special framing** (the spec doesn't say *how* yet; the demo shows only a count):

- *"Patient who received Danazol or GnRH analogues before surgery"*
- *"No other systemic or metabolic disease"* ⚙️ misfiled criterion: 'No other systemic or metabolic disease' reads as an inclusion criterion

---

## 17. NCT05761418

### What the page shows today

**Where:** hidden from the main list, shown only in the *Excluded trials* drawer.

> **Preoperative Vaginal Dinoprostone Versus Misoprostone in Abdominal Myomectomy**  
> This trial is completed and has no results posted.  
> [This doesn't apply to me — show it anyway]

_If restored, the user sees the full card below._

> ### [Preoperative Vaginal Dinoprostone Versus Misoprostone in Abdominal Myomectomy](https://clinicaltrials.gov/study/NCT05761418)
> Aim and objectives; To compare the efficacy of preoperative administration of dinoprostone 20 mg versus 400 ug misoprostol vaginally in decreasing the amount of bleeding during abdominal myomectomy
>
> `Large-scale confirmation` `Not stated` `Drug`
>
> ⚠️ We don't have enough information yet to fully check this trial against our oversight checklist. [What should I look out for?]
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> Aim and objectives; To compare the efficacy of preoperative administration of dinoprostone 20 mg versus 400 ug misoprostol vaginally in decreasing the amount of bleeding during abdominal myomectomy
>
> **What's involved:** prostaglandin (PG) E2 analog
>
> **What we found:**
> - Run by a private clinic or individual, not a university, hospital, or government agency
> - Not regulated by the FDA
> - Takes place at only one location
>
> **FDA-regulated:** No · **Safety committee:** Not stated · **Sponsor type:** OTHER · **Locations:** 1

<sub>Computed but not displayed: burden rank 3 (sort key only) · cost: not_stated · oversight status: undetermined (3 met, max possible 7)</sub>

### Eligibility section: per spec §5, not on the page yet

Tally: 0 Tier B, 1 Tier C, 0 pending, 3 Tier D

**Tier C: shown, flagged**

> **This trial's exclusion criteria include:**  
> *"females who had pre-operative mifepristone, GnRH analog or orally contraception drugs, earlier myomectomy."*  
> You told us: (not asked). If this doesn't describe your situation, this trial may still be an option.

<sub>concept: compound: pre-op mifepristone OR GnRH analog OR oral contraceptive OR earlier myomectomy · qualifier: myomectomy part not met per persona; medication parts not asked · threshold: None</sub>

**Tier D: shown with no special framing** (the spec doesn't say *how* yet; the demo shows only a count):

- *"contraindications to dinoprostone or misoprostol,"*
- *"active PID,"*
- *"history of pelvic/ ovarian endometriosis,"*

---

## 18. NCT06828419

### What the page shows today

**Where:** main list.

> ### [A Clinical Study on the Feasibility and Safety of Abdominal Endoscopic Single-port Surgery System to Assist Gynecological Day Surgery](https://clinicaltrials.gov/study/NCT06828419)
> In this study, a prospective study is used to select patients who will undergo intra-abdominal endoscopic single-port surgery system for benign gynecological diseases from February 2025 to December…
>
> `No FDA phase` `Everyone receives the treatment` `Device`
>
> 🚩 **Worth a closer look:** this trial meets 4 of 8 factors on our oversight checklist. Most of these are normal on their own for small academic studies — together, they're worth asking the trial team about before you decide. [What should I look out for?]
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> In this study, a prospective study is used to select patients who will undergo intra-abdominal endoscopic single-port surgery system for benign gynecological diseases from February 2025 to December 2026 in the Second Affiliated Hospital of Wenzhou Medical University, including hysterectomy, myomectomy, ovarian cyst removal and adnexectomy. The study will perform statistical analysis to evaluate the feasibility and the main factors affecting the safety of intra-abdominal endoscopic single-port surgery system(SR-ENS-600) used in gynecological day surgery.
>
> **What's involved:** The minimum distance of the single-port surgical system from the port is 5-7cm to obtain the instrument bending space. The load capacity of surgical tools is increased from 2N to 5N, which greatly improves the structural reliability. At the same time, it can realize 6 degrees of freedom movement。
>
> **What we found:**
> - Run by a private clinic or individual, not a university, hospital, or government agency
> - Not regulated by the FDA
> - Takes place at only one location
> - Everyone gets the new treatment — nothing to compare it against
>
> **FDA-regulated:** No · **Safety committee:** Not stated · **Sponsor type:** OTHER · **Locations:** 1

<sub>Computed but not displayed: burden rank 2 (sort key only) · cost: not_stated · oversight status: flagged (4 met, max possible 8)</sub>

### Eligibility section: per spec §5, not on the page yet

Tally: 0 Tier B, 1 Tier C, 0 pending, 7 Tier D

**Tier C: shown, flagged**

> **This trial's exclusion criteria include:**  
> *"A history of abdominal or diaphragmatic hernia, abnormal umbilical cord development, or umbilical surgery;"*  
> You told us: No prior surgery. If this doesn't describe your situation, this trial may still be an option.

<sub>concept: compound: hernia history OR abnormal umbilical development OR umbilical surgery · qualifier: surgery part not met per persona; other parts not asked · threshold: None</sub>

**Tier D: shown with no special framing** (the spec doesn't say *how* yet; the demo shows only a count):

- *"Moderate and high-risk patients will be excluded based on ANGEL adhesion risk scoring system;"*
- *"Subjects with hemorrhagic rupture of ectopic pregnancy and unstable vital signs;"*
- *"Genital tract infection or in the acute phase of systemic infection;"*
- *"Subjects on long-term anticoagulant therapy or with coagulation dysfunction;"*
- *"Subjects have severe heart and lung disease, liver and kidney dysfunction, and cannot tolerate anesthesia;"*
- *"Not willing to undergo endoscopic surgery;"*
- *"Participated in other drug and device clinical trials within 3 months before surgery."*

---

## 19. NCT06882824

### What the page shows today

**Where:** main list.

> ### [Prevention of HEMOrhagic Risk in Upper MYOmeCTomy by Use of Misoprostol.](https://clinicaltrials.gov/study/NCT06882824)
> In France, uterine fibroids or leiomyomas are the most common benign tumour in women of childbearing age.

In 30% of cases, fibroids are symptomatic (menorrhagia, anaemia, pain), in which case…
>
> `No FDA phase` `You may receive a placebo (about 50%)` `Procedure`
>
> 🚩 **Worth a closer look:** this trial meets 4 of 8 factors on our oversight checklist. Most of these are normal on their own for small academic studies — together, they're worth asking the trial team about before you decide. [What should I look out for?]
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> In France, uterine fibroids or leiomyomas are the most common benign tumour in women of childbearing age.  In 30% of cases, fibroids are symptomatic (menorrhagia, anaemia, pain), in which case surgical management is indicated. This is known as myomectomy, and can be performed by hysteroscopy, laparoscopy (laparoscopy) or laparotomy, depending on the number, size and position of the fibroids.  Intraoperative bleeding is the main surgical difficulty. For this reason, a number of studies have focused on ways of minimizing the risk of bleeding.  A good surgical indication, prevention of anaemia (iron deficiency) and transient occlusion of the uterine arteries during surgery help to reduce this risk. There are also drugs available to reduce intraoperative bleeding, but few studies have been carried out to assess their real effectiveness. One such product is Misoprostol, commonly used in gynecology. Its muscle-contracting properties suggest that it could have a beneficial effect on bleeding during surgery. What's more, this treatment has been used for many years and is reputed to be very well tolerated. The most frequent side effects are digestive, with a risk of abdominal pain in the form of cramps, nausea or vomiting.  The investigators therefore decided to set up the HEMOMYOC study to demonstrate a significant reduction in bleeding during laparotomy or laparoscopic myomectomy after taking oral misoprostol in combination with transient occlusion of the uterine arteries, compared with placebo. It would seem that the ease of use and good tolerance of misoprostol, in combination with transient occlusion of the uterine arteries, could be of real benefit in preventing intraoperative morbidity in myomectomies, whatever the surgical approach. To date, no studies have been carried out in this area.
>
> **What's involved:** myomectomy after administration of placebo (control group)
>
> **What we found:**
> - Run by a private clinic or individual, not a university, hospital, or government agency
> - Not regulated by the FDA
> - Takes place at only one location
> - No independent committee watching over participant safety
>
> **FDA-regulated:** No · **Safety committee:** No · **Sponsor type:** OTHER · **Locations:** 1

<sub>Computed but not displayed: burden rank 5 (sort key only) · cost: not_stated · oversight status: flagged (4 met, max possible 7)</sub>

### Eligibility section: per spec §5, not on the page yet

Tally: 0 Tier B, 0 Tier C, 2 pending, 8 Tier D

**Pending: no spec tier (the persona's answer rules these out). Not shown until the spec decides.**

- *"History of major uterine surgery or myomectomy (excluding hysteroscopic myomectomy)"* (concept: prior major uterine surgery or myomectomy)
- *"Minors"* (concept: age under 18 (text duplicate of structured age field, Tier A))

**Tier D: shown with no special framing** (the spec doesn't say *how* yet; the demo shows only a count):

- *"Allergy to misoprostol and lactose"*
- *"Patients with hypersensitivity to misoprostol and/or other prostaglandins or to any of the product's excipients."*
- *"Patients taking aspirin or anti-coagulants"*
- *"Patients with haemostasis disorders"*
- *"Malnourished patients"*
- *"Patients with hepatic or renal insufficiency"*
- *"Pregnancy, suspected ectopic pregnancy and breast-feeding women."*
- *"Guardianship, curatorship, deprived of liberty, safeguard of justice"*

---

## 20. NCT06924437

### What the page shows today

**Where:** hidden from the main list, shown only in the *Excluded trials* drawer.

> **Evaluation of the Uterine Cavity After Operative Hysteroscopy**  
> This trial is completed and has no results posted.  
> [This doesn't apply to me — show it anyway]

_If restored, the user sees the full card below._

> ### [Evaluation of the Uterine Cavity After Operative Hysteroscopy](https://clinicaltrials.gov/study/NCT06924437)
> This study will focus on evaluation of the uterine cavity after operative hysteroscopy using three dimensional transvaginal ultrasonography and office hysteroscopy to detect and residual or recurrent…
>
> `No FDA phase` `Not stated` `No treatment given`
>
> 🚩 **Worth a closer look:** this trial meets 4 of 8 factors on our oversight checklist. Most of these are normal on their own for small academic studies — together, they're worth asking the trial team about before you decide. [What should I look out for?]
>
> ▸ *More about this trial* (collapsed by default; expands to:)
>
> This study will focus on evaluation of the uterine cavity after operative hysteroscopy using three dimensional transvaginal ultrasonography and office hysteroscopy to detect and residual or recurrent abnormalities or intrauterine adhesions to optimize the results of operative hysteroscopy in different uterine pathologies such as uterine polyps, fibroids, adhesions in addition to mullerian anomalies especially uterine septum .
>
> **What we found:**
> - Run by a private clinic or individual, not a university, hospital, or government agency
> - Not regulated by the FDA
> - Takes place at only one location
> - Everyone gets the new treatment — nothing to compare it against
>
> **FDA-regulated:** No · **Safety committee:** Not stated · **Sponsor type:** OTHER · **Locations:** 1

<sub>Computed but not displayed: burden rank 0 (sort key only) · cost: not_stated · oversight status: flagged (4 met, max possible 8)</sub>

### Eligibility section: per spec §5, not on the page yet

Tally: 1 Tier B, 0 Tier C, 1 pending, 4 Tier D

**Tier B: downranked, shown inline**

> **This trial's exclusion criteria include:**  
> *"pregnancy or design of pregnancy"*  
> You told us: (not asked). If this doesn't describe your situation, this trial may still be an option.

<sub>concept: compound: pregnancy OR planning pregnancy ('design of pregnancy') · qualifier: persona meets the 'planning pregnancy' part · threshold: None</sub>

**Pending: no spec tier (the persona's answer rules these out). Not shown until the spec decides.**

- *"Patients outside the age of reproduction"* (concept: outside reproductive age (text duplicate of structured age field))

**Tier D: shown with no special framing** (the spec doesn't say *how* yet; the demo shows only a count):

- *"Patients with negative findings at operative hysteroscopy"*
- *"Patients refused to share in the study"*
- *"Patients not available for follow up"*
- *"Infection"*

