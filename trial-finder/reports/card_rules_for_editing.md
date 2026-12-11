# Trial card rules: full inventory for editing

Every rule the card-writing pipeline follows today, plus ideas that are proposed but not adopted. Written 2026-12-11 from the prompt, the check code, `docs/UI_DECISIONS.md` (D6–D12), the tagging spec and this conversation.

## How to read this
- **Origin:** **You** = you decided it. **Me** = I added it without a ruling from you (please confirm or cut). **ChatGPT** = suggested in its review, not adopted. **Spec** = already in the PRD or tagging spec.
- **Enforced:** **Prompt** = the writer is told. **Code** = a deterministic check flags it. **AI check** = the Haiku checker judges it. **Not built** = decided or proposed, nothing enforces it yet.
- **Status:** Live, Proposed, or Open.
- **Your call** column: write Keep / Change / Cut and your wording.

---

## 1. Principles

| ID | Rule | Origin | Enforced | Status | Your call |
|---|---|---|---|---|---|
| P1 | Plain language is the product. A non-specialist must understand every card. | You / Spec | Prompt, AI check | Live | |
| P2 | Spec governs; safety rules are never simplified for readability. | Spec | Not built | Live | |
| P3 | All generated text is marked as AI-generated, and the verbatim registry text stays one click away. | Spec | Stored as `generated_by_ai: true` and a `source` block; page notice not built | Live (storage), Not built (display) | |
| P4 | Sources are the registry record only. If the record lacks something, leave it out or mark it unknown. Never fill from general knowledge, and never ask a stronger model to speculate. | You | Prompt (one line), AI check | Live, but see conflict X1 | |
| P5 | The goal of the pipeline is the cheapest model that reliably meets quality, not the cheapest model. | You | Routing | Live | |
| P6 | Simplicity over scientific complexity: our job is to understand the complexity so the patient doesn't have to. | You (2026-12-11) | Not built | Proposed | |

## 2. Category

| ID | Rule | Origin | Enforced | Status | Your call |
|---|---|---|---|---|---|
| C1 | Exactly ONE patient-facing category per trial. | You (2026-12-11) | Not in prompt | Proposed, ready to adopt | |
| C2 | Choose it by the study's primary purpose / overarching objective, not by a smaller intervention or substudy. Mention secondary components in the description. | You (2026-12-11) | Not in prompt | Proposed | |
| C3 | Keep the registry study type separately. A mismatch between the card category and the registry type prompts a closer look, and is not an automatic error. | You (2026-12-11) | Code currently treats some mismatches as hard errors | Proposed (conflicts with code) | |
| C4 | Category = what the patient primarily experiences / what is tested, never the target population (rehab for dialysis patients is Therapy, not Procedure). | You | Prompt | Live | |
| C5 | Exception: if the new thing tested is a way of giving a procedure inside rehab, the category is that procedure (new dialysis schedule: Procedure - Dialysis). | You | Prompt | Live | |
| C6 | Categories: Medicine, Surgery, Procedure, Supplement, Therapy, Lifestyle, Diagnostic research, Observational study. | You | Prompt, code | Live | |
| C7 | New category: Device, for a device that is itself the thing tested (wearable, CPAP, oral appliance). A wearable used only to gather information stays Diagnostic research. | You said yes to the example, definition mine | Not built | Proposed | |
| C8 | Subcategory is optional. Null is better than a poor fit. | You | Prompt | Live | |
| C9 | A subcategory never repeats a category name (no "Surgery - Procedure"). | You | Prompt, code (hard) | Live | |
| C10 | Medicine subcategories: Psychedelic, Vaccine, Immunotherapy, Hormone therapy, Gene therapy, Cell therapy, Stem cell therapy (only without surgery), Antibiotic, Antiviral. A plain or repurposed drug is just "Medicine". | You | Prompt, code | Live | |
| C11 | If several Medicine subcategories fit, use the one describing the treatment given, not its mechanism (CAR-T = Cell therapy). If none is clearly better, none. | You | Prompt | Live | |
| C12 | A drug injected into muscle is Medicine. | You | Prompt | Live | |
| C13 | Antisense medicines (ASO) are NOT "Gene therapy": they act on the gene's messages and don't add or change genes. Use plain Medicine. | Me (from NCT07363603 check; you haven't ruled) | Not built | Proposed | |
| C14 | Surgery: only when the operation itself (technique, device, approach) is tested. Cells or devices implanted by an operation are Surgery. | You | Prompt | Live | |
| C15 | Surgery subcategory (Gene therapy, Stem cell therapy, Cell therapy) only when surgery delivers a treatment; none when the operation itself is tested. | You | Prompt | Live | |
| C16 | Gene therapy is Surgery only if surgery is needed to deliver it; otherwise Medicine - Gene therapy. | You | Prompt | Live | |
| C17 | A device implanted as part of the study is Surgery (nerve stimulator, NCT07087678). | You | Prompt | Live | |
| C18 | A tested item used during or around an operation patients are already having (dye, nerve block) is Procedure, not Surgery. | You | Prompt | Live | |
| C19 | Procedure: a specific non-surgical intervention that doesn't fit Medicine, Surgery or Therapy (fecal transplant, IVF, dialysis, plasma exchange, cardioversion, nerve block, brain stimulation). | You | Prompt | Live | |
| C20 | Procedure subcategory = specific procedure name only if recognizable and helpful; spell it out with the abbreviation in brackets (Transcranial magnetic stimulation (TMS)). | You | Prompt | Live | |
| C21 | TMS: Procedure when patients receive it as treatment; Device when the equipment itself is what's tested. Decided per trial. | Me (your question, undecided) | Not built | Open | |
| C22 | Tighten procedure names to ones a patient would know; otherwise no subcategory (e.g. drop "Photobiomodulation"). | Me | Not built | Proposed | |
| C23 | Supplement: subcategory = recognizable supplement name. | You | Prompt | Live | |
| C24 | Herbal and traditional medicines are Supplement - Herbal medicine even if the registry says drug or approves it elsewhere. | You | Prompt | Live | |
| C25 | Therapy: Physical therapy, Virtual reality, Talk therapy, Occupational therapy, Acupuncture. Brain stimulation is not Therapy (felt scary). | You | Prompt | Live | |
| C26 | Home exercise is Lifestyle - Exercise, not formal physical therapy. | ChatGPT, consistent with your Alzheimer's ruling | Not built | Proposed | |
| C27 | Lifestyle: Nutrition, Exercise, Sleep, Meditation. Brain-training practice is Lifestyle, not Therapy. | You | Prompt | Live | |
| C28 | Possible "Lifestyle - Brain training" subcategory. | Me | Not built | Open since earlier | |
| C29 | Diagnostic research: developing or evaluating a test, device or decision-support tool, with no new insight about the participant. Subcategories: Blood test, Genetic testing, Imaging. | You | Prompt | Live | |
| C30 | If researchers only collect measurements to understand a disease, use Observational study. | You | Prompt | Live | |
| C31 | Observational study: follow or measure participants, or measure what happens during an exposure; no treatment given. No subcategory. | You | Prompt, code | Live | |
| C32 | Do not assign the category from the registry's intervention types alone (an intervention type of DEVICE does not make it Device). | ChatGPT | Not built | Proposed | |
| C33 | Escalation that changes the category goes to a human. | You | Code | Live | |

## 3. Short title

| ID | Rule | Origin | Enforced | Status | Your call |
|---|---|---|---|---|---|
| T1 | Plain-language title, under about 14 words, saying what is tested and for whom. | You | Prompt, code (3–18 words, hard) | Live | |
| T2 | When surgery delivers a treatment, say what it is and that it's given during surgery ("Gene therapy injected into the brain during surgery for advanced Parkinson's disease"). | You | Prompt | Live | |
| T3 | Keep it to one line; carry details like "in the other eye" into the goal or description. | Me | Not built | Proposed | |
| T4 | Don't leave in unexplained abbreviations (AMD). | ChatGPT | Not built | Proposed | |

## 4. Subtitle (official title)

| ID | Rule | Origin | Enforced | Status | Your call |
|---|---|---|---|---|---|
| S1 | The subtitle is the full formal title (officialTitle), falling back to briefTitle. | You | Code | Live | |
| S2 | Shown in smaller text, in full, never truncated. | You | Not built | Decided | |
| S3 | Copied by the system. The model never writes it. | You | Code | Live | |

## 5. Goal

| ID | Rule | Origin | Enforced | Status | Your call |
|---|---|---|---|---|---|
| G1 | A short, broad summary, about 10–18 words, usually one sentence: what is tried, for whom, the general hope. | You | Prompt, code (6–35 words, hard) | Live | |
| G2 | The fixture goals are the maximum detail allowed; prefer shorter. | You | Prompt | Live | |
| G3 | A patient should understand: what is studied, in whom, what researchers hope to improve or understand, and the specific question. | You | Prompt | Live, but conflicts with G1 (X3) | |
| G4 | Approved openings: Investigate whether / Determine whether / Evaluate whether / Understand how / Understand why / Develop / Compare / Identify. | You | Prompt | Live | |
| G5 | Name a treatment by what it is, not its code or brand name. | You | Prompt | Live | |
| G6 | At most three program parts, or sum them up. | You | Prompt | Live | |
| G7 | Leave out placebo or sham, phase, dose schedule and session counts, unless the comparison is the question. | You | Prompt | Live | |
| G8 | Leave out secondary aims, lists of outcomes and "feasibility questions". | You | Prompt | Live, but see X2 | |
| G9 | If the trial tests one named or designed program, say so. If it compares two versions or formats, say that's the comparison. | You | Prompt | Live | |
| G10 | Never say why it matters in the goal; that belongs in the description. | You | Prompt, code (overlap check, soft) | Live | |
| G11 | State the primary objective: if the study is mainly a feasibility, pilot or dose-finding study, the goal says so. | ChatGPT | Not built | Proposed | |
| G12 | Do not assume equipment mentioned together is one device. | ChatGPT | Not built | Proposed | |
| G13 | Keep important defining features of the study population (e.g. wet macular degeneration in the other eye). | ChatGPT | Not built | Proposed | |

## 6. Description

| ID | Rule | Origin | Enforced | Status | Your call |
|---|---|---|---|---|---|
| D1 | Explains why the research matters and why a patient might be interested. | You | Prompt | Live | |
| D2 | Current template: "the problem patients face today, then what researchers hope", in one or two sentences, with "Researchers hope…". | You (first draft) | Prompt | Live, but see X1 and X4 | |
| D3 | Hope is framed as hope: attributed and conditional, never a fact or a promise. | You | Prompt, code (promise language soft; effect without hope soft) | Live | |
| D4 | No claims about how well current treatments work, how common or hard to treat a condition is, or what care people should get, unless the record says so. | You | Prompt, code (hard), AI check | Live | |
| D5 | A new treatment being studied is significance enough. Never justify a trial by saying current options fall short. | You (2026-12-11) | Same as D4 | Proposed to tighten | |
| D6 | Outside claims are allowed only when needed as context to understand the trial (what an intervention or condition is). | You (2026-12-11) | Not built | Proposed | |
| D7 | Don't suggest what results would mean for patients' care. | You | Prompt | Live | |
| D8 | No study logistics: participant numbers, ages, phase, blinding, control group, study length, what happens after. | You | Prompt | Live, but see X5 | |
| D9 | Say plainly when a participant group is already having the surgery or treatment ("People already having this surgery…"). | You | Prompt | Live | |
| D10 | Say plainly when the study includes an implant or operation. | You | Prompt | Live | |
| D11 | Describe a drug by what it does ("numbing medicine"), not only its name, unless the name is widely known. | You | Prompt | Live | |
| D12 | Explain jargon from the registry title (gait, prep) in plain words. | You | Prompt | Live | |
| D13 | Don't mention surgery or another option as an alternative unless the record does. | You | Prompt | Live | |
| D14 | Observational studies: no "researchers hope", no promise of benefit; say what is measured or followed, in whom, and what researchers want to learn. | You | Prompt, code (hard) | Live | |
| D15 | Mention secondary components (e.g. a smaller probiotic substudy) in the description rather than adding a category. | You (2026-12-11) | Not built | Proposed | |
| D16 | Name the intervention and what is compared; don't merely rephrase the title and goal. | ChatGPT | Code (overlap, soft) | Partly live | |
| D17 | Avoid formulaic openers ("Researchers hope…", "The study will investigate…") as a substitute for explanation. | ChatGPT | Not built | Proposed | |
| D18 | When the record is sparse, keep the description sparse. | ChatGPT | Not built | Proposed | |
| D19 | Include study duration and what participants receive or have measured, when the record states them. | ChatGPT | Not built | Proposed (reverses D8) | |
| D20 | Feasibility and pilot studies must not be written up as effectiveness studies. | ChatGPT | Code (soft) | Partly live | |
| D21 | Plain definitions of medical terms come from a controlled glossary, not model memory. | ChatGPT | Not built | Proposed, source undecided | |

## 7. Global wording rules

| ID | Rule | Origin | Enforced | Status | Your call |
|---|---|---|---|---|---|
| W1 | Complete, grammatical sentences. | You | Prompt; no check | Live | |
| W2 | Never "die"; say "deaths" or "survival". | You | Prompt, code (hard) | Live | |
| W3 | "Brain training", not "thinking training". | You | Prompt, code (hard) | Live | |
| W4 | "People who are overweight" and "people who have obesity"; never "people with overweight". | You (2026-12-10) | Not built | Proposed | |
| W5 | Avoid awkward or vague phrasing ("clinicians decide on care", "something still to be explored"). | You / ChatGPT | Not built | Proposed | |
| W6 | No hype words: breakthrough, revolutionary, cutting-edge, groundbreaking, game-changing, miracle, cure(s), first-ever, world-first, state-of-the-art, pioneering, transformative. | Me | Code (hard) | Live | |
| W7 | No jargon in the title or goal: efficacy, tolerability, pharmacokinetic, immunogenicity, elucidate, characterize, endpoint, cohort, biomarker, randomized, double-blind, placebo-controlled, sham, feasibility, acceptability, adjuvant, neoadjuvant, prophylactic, etiology, comorbid, titrate, open-label, dose-escalation, phase 1/2/3, mechanism of action, subjects. Soft in the description. | Me, based on your examples | Code | Live | |
| W8 | Promise language is soft-flagged: "will improve/cure/help/reduce/prevent/treat", guarantee, proven to, ensures. | Me | Code (soft) | Live | |
| W9 | Subjective words like "gentle", "painless", "minimally invasive" imply safety or comfort the record may not state. | ChatGPT | Not built | Proposed | |
| W10 | Strip stray characters (`}`, `</br>`, "Category note:") from generated text. | Me, found in round 2 | Not built | Proposed | |

## 8. Automatic checks (code, no model)

Hard flags trigger escalation. Soft flags are logged only. All thresholds below were chosen by me, not by you.

| Code | Severity | Fires when | Origin |
|---|---|---|---|
| category_not_on_list | hard | category not in the list | Me |
| subcategory_not_on_list | hard | subcategory not allowed for that category (Procedure and Supplement take free text) | Me |
| subcategory_repeats_category_name | hard | subcategory equals a category name | You |
| observational_has_subcategory | hard | Observational study with a subcategory | You |
| interventional_called_observational | hard | registry says interventional with real treatment types, but the card says Observational study | Me; conflicts with C3 |
| observational_registry_but_treatment_category | soft | registry observational, card says Medicine/Surgery/Procedure/Supplement | Me |
| supplement_only_but_other_category | soft | only supplement intervention, other category | Me |
| supplement_category_without_supplement_type | soft | Supplement with no supplement intervention | Me |
| jargon / jargon_in_description | hard / soft | W7 list | Me |
| hype_word | hard | W6 list | Me |
| claims_about_existing_treatments | hard | text like "current treatments do not work" | You |
| claims_condition_is_common | hard | "common, frequent, widespread, leading cause" not in the record | You |
| uses_die | hard | "die/dies/dying/died" | You |
| thinking_training_wording | hard | "thinking training" | You |
| observational_description_hopes | hard | Observational study with "hope" in description | You |
| promise_language | soft | W8 | Me |
| goal_length | hard | under 6 or over 35 words | Me |
| short_title_length | hard | under 3 or over 18 words | Me |
| description_length | hard | under 15 or over 90 words | Me |
| goal_description_overlap | soft | goal and description share over half their longer words | Me |
| effect_without_hope_framing | soft | effect words without "hope" | Me |
| number_not_in_source | hard | a number in the card not in the record | Me |
| mentions_children_but_adults_only / mentions_older_adults_but_max_age_low / mentions_adults_but_children_only | hard | the card's population contradicts the registry age limits | Me |
| mentions_women_but_male_only / mentions_men_but_female_only | hard | contradicts registry sex | Me |
| early_phase_goal_claims_effect_without_safety | hard | Phase 1 goal talks about effect, not safety | Me |
| feasibility_trial_described_as_effectiveness | soft | title says pilot/feasibility but the goal reads like effectiveness | Me |

Not checked in code yet: stray characters (W10), "people with overweight" (W4), feasibility goal wording (D20 fully), duplicated openers (D17).

## 9. AI checker (Haiku reads the card against the record)

Issue types: misleading_category, objective_misrepresented, unsupported_claim, phase_confusion, treatment_groups_wrong, too_technical, generic_or_repetitive, exaggerated_innovation, unsupported_patient_benefit, eligibility_implication_wrong. Any issue triggers escalation to Sonnet.

Known problems (round 2): flags 32% of Haiku cards and 55% of Sonnet cards; most are unsupported_claim and misleading_category; several land on cards you rated well. You said it overcorrects. See X1.

Proposals: the checker must quote the record sentence behind a claim before flagging it (Me); split into hard flags (wrong primary objective, secondary component presented as the whole trial, unsupported dose/duration/administration, wrong design, wrong device description, unsupported effectiveness or safety claim, feasibility shown as effectiveness) and soft flags (repetition, length, awkward wording, unexplained terms, generic background) (ChatGPT); soft flags don't escalate (ChatGPT).

## 10. Routing and escalation

| ID | Rule | Origin | Status |
|---|---|---|---|
| R1 | Haiku is the default. Clearly complex trials go straight to Sonnet. | You | Live |
| R2 | Complexity comes from registry fields only, never from category. | You | Live |
| R3 | Score points (me): conflicting registry information +3; 4+ arms +2 (3 arms +1); 3+ interventions +2 (2 of different kinds +1); 2+ intervention families +2; complex mechanism terms (gene or cell therapy, CAR-T, etc.) +2; complex design markers (dose-escalation, adaptive, etc.) +2; Phase 1 or combined phases +1; smaller points for mixed child and adult ages and many outcomes or conditions. Strong tier at 4 or more. Thin records stay cheap. | Me | Live, thresholds are guesses |
| R4 | Same prompt and schema for both tiers. | You | Live |
| R5 | Deterministic checks, then the AI checker, then escalate to Sonnet on a hard flag or checker issue. | You | Live |
| R6 | Escalation that changes the category goes to a human. | You | Live |
| R7 | 5% random audit of cheap cards that passed everything. | You | Live |
| R8 | Escalate for failure to understand the primary objective: multi-component studies, feasibility or pilot studies, dose-finding, sparse records. Not for counting unsupported-claim flags. | ChatGPT, I agree | Proposed |
| R9 | Don't escalate on soft editorial issues. | ChatGPT | Proposed |
| R10 | Don't use the effort setting on Sonnet (it produced stray characters). | Me, tested | Proposed |
| R11 | Models and prices live in `model_config.json`; other vendors plug in. | You | Live |
| R12 | Use Batch (half price) and prompt caching for bulk runs. | You | Live |

## 11. Stored per card, never shown to patients

Model used, routing decision and reasons, complexity signals, prompt version, check results, escalation history and the first draft, token counts and cost, review status (auto_passed / audit_pending / escalated_passed / escalated_category_changed / needs_review), date. Proposed additions: primary-objective note, human_approved flag, original registry study type.

## 12. Which trials get a card (D10, Spec)

| Rule | Origin | Status |
|---|---|---|
| Cards for Recruiting, Not yet recruiting, Active not recruiting, Enrolling by invitation. | You | Live |
| Terminated, withdrawn, completed, unknown: registry text plus "plain-language summaries coming soon". | You | Live |
| Cancer trials: registry text plus an NCI link; OncoKB for a known mutation (license unchecked; link unverified). | You | Live in code, not on page |
| Cancer detection is a keyword match on any listed condition. It misfires on multi-condition trials. | Me | Known bug, not fixed |
| International audience (US and India); default filter by the user's location; many Indian trials are only in CTRI. | You | Decided, not built |
| Contact goes straight to the registry contact; contact details come only from ClinicalTrials.gov. | You | Decided, not built |

## 13. Page-level wording (required, D12)

Cards are written to be simple, for browsing and for saving trials. Some trials are more complex, span several categories and have more to say. The card gives the essence, and there's more reading once you narrow down. We'll help with that too. Cards are AI-assisted and may contain small inconsistencies, so check the registry text (one click away). Emailing a trial contact is not a commitment.

## 14. Tags and labels

| Item | Origin | Status |
|---|---|---|
| "Happens during surgery" tag, for non-surgical items tested during an operation patients are already having. | You | Decided, not built |
| Phase, placebo and burden pills | Spec | Built on the prototype |
| Status label ("enrolling by invitation" etc.) | Spec | Partly built |
| Expanded access label | Spec | In spec |
| Oversight flag (8 factors, threshold 4) and facts panel | Spec | Built |
| Skip the "not FDA-regulated" factor for trials with no US site | Me | Open |
| Predatory-trial tips | You (D5) | Decided |

## 15. Conflicts between rules (please rule on each)

- **X1:** P4 says use only the record, but D2 asks for "the problem patients face today". The record often doesn't state a problem, so the model fills it from memory. D6 (necessary context only) was meant to settle this and isn't implemented.
- **X2:** G8 tells the writer to leave out feasibility questions, which causes feasibility studies to read as effectiveness studies (G11, D20).
- **X3:** G3 asks the goal to carry four things; G1 caps it at about 10–18 words. They can't both hold for complex trials.
- **X4:** D2's template ("Researchers hope…") makes descriptions formulaic (D17). D14 already says not to for observational studies.
- **X5:** D8 forbids study length; D19 wants duration. 
- **X6:** C3 says a registry mismatch isn't an error; the code still flags interventional_called_observational as hard.
- **X7:** G11/D20 versus G8: the writer can't both omit feasibility and state a feasibility objective.

## 16. Open questions (from this conversation)

1. TMS and similar: Device or Procedure, decided per trial (C21)?
2. Does the controlled glossary come from a vetted source (MedlinePlus, MeSH) or from the model under rule D6?
3. Description template: drop it entirely?
4. Duration: allowed on the card (D19)?
5. Does "outside claims allowed as necessary context" cover mechanisms ("blocks an allergy-related signal")?
6. Non-US trials and the "not FDA-regulated" factor.
7. Lifestyle - Brain training subcategory.
8. Cancer detection: tighten the keyword match?
9. NCI link and OncoKB licensing: verify before launch.
10. How many cards do you write or edit yourself (human_approved), and in what format?
