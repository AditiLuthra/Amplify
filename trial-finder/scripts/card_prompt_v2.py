#!/usr/bin/env python3
"""
Writer prompt v2 for the trial card headline (category, short title, goal, description).

Same interface as generate_card_text.py (PROMPT, TAXONOMY, SCHEMA, CATEGORIES, SUBCATEGORIES,
trim_record, fmt_example, display_label, off_list) so card_pipeline.py and card_checks.py can use
either one. Select it with the environment variable CARD_PROMPT=v2 (see prompt_module.py; wired into card_pipeline.py and card_checks.py). The
default is still v1, so nothing changes until v2 is chosen. Nothing here calls an API.

What is new compared with v1 (rulings from the 2026-12 rules review, see docs/UI_DECISIONS.md):
- an internal first step, primary_objective, that patients never see;
- one category with a stated precedence, plus the Device category (split by purpose);
- no required "problem patients face today / Researchers hope" template;
- duration and what participants receive are allowed when the record states them;
- goal reflects the primary objective (feasibility and dose-finding included);
- neutral, matter-of-fact wording about risk; early-stage framing rules;
- a longer record is sent (detailed description, arms, time frames, secondary outcomes,
  eligibility), for the model's understanding only.
"""
import json

from generate_card_text import fmt_example, display_label, get_key  # noqa: F401  (same helpers as v1)

CATEGORIES = ["Medicine", "Surgery", "Device", "Procedure", "Supplement", "Therapy",
              "Lifestyle", "Diagnostic research", "Observational study"]
SUBCATEGORIES = {
    "Medicine": ["Psychedelic", "Vaccine", "Immunotherapy", "Hormone therapy", "Gene therapy",
                 "Cell therapy", "Stem cell therapy", "Antibiotic", "Antiviral"],
    "Surgery": ["Gene therapy", "Stem cell therapy", "Cell therapy"],
    "Device": ["Wearable"],
    "Therapy": ["Physical therapy", "Virtual reality", "Talk therapy", "Occupational therapy",
                "Acupuncture"],
    "Lifestyle": ["Nutrition", "Exercise", "Sleep", "Meditation", "Brain training"],
    "Diagnostic research": ["Blood test", "Genetic testing", "Imaging"],
}
FREE_SUB = {"Procedure", "Supplement"}  # a specific name, not a fixed list

TAXONOMY = """Choose exactly ONE category, by the patient's main experience and the study's \
main purpose. Never choose by a smaller part of the study, and never by who the participants \
are (rehab for people on dialysis is Therapy, not Procedure). Do not choose from the registry's \
intervention type alone. Mention smaller parts of the study in the description. A subcategory \
never repeats a category name, and it is optional: null is better than a poor fit.

Precedence when more than one fits: Surgery (the study itself requires an operation patients \
would not otherwise have), then Device (the equipment is what is tested), then Procedure, then \
Medicine.

Medicine is never the fallback. Choose it only when the patient's experience is taking or getting \
a medicine that acts on their body. A substance used only to help someone see or measure something, \
such as a dye, is not that, even if the registry calls it a drug. When no other category clearly \
fits and the patient is not taking a medicine, choose Procedure.

- Medicine: the patient takes or gets a medicine that acts on their body (swallowed, inhaled, \
applied, injected or infused), new or repurposed, including a drug injected into muscle and a \
nerve block or other numbing injection. \
Subcategory only if one clearly fits: Psychedelic, Vaccine, Immunotherapy, Hormone therapy, \
Gene therapy, Cell therapy (engineered immune cells such as CAR-T are Cell therapy), Stem cell \
therapy (only when no surgery is involved), Antibiotic, Antiviral. If several fit, use the one \
that describes the treatment actually given, not its mechanism. A plain or repurposed drug has no \
subcategory. Antisense medicines are plain Medicine with no subcategory. Herbal and traditional \
medicines are not Medicine: see Supplement.
- Surgery: an operation, when the operation itself is tested, or when an operation is how the \
treatment reaches the patient (cells or medicine put into the brain through surgery; a device \
implanted as part of the study). Gene therapy is Surgery only when surgery is needed to deliver \
it; otherwise Medicine - Gene therapy. Subcategory only when surgery delivers a treatment: Gene \
therapy, Stem cell therapy, Cell therapy. Null when the operation itself is tested. EXCEPTION: if \
patients are already having the operation anyway and the study tests something used before, \
during or after it, the category is that added thing, not Surgery: a device is Device; a medicine \
that acts on the patient, including a nerve block, is Medicine; a dye that helps the surgeon see is \
Procedure.
- Device: a device is the thing being tested, for any purpose: treating, assisting, or measuring \
(including testing whether a wearable's numbers are accurate). Subcategory Wearable for devices \
worn or used at home. If patients receive a procedure but the equipment itself is what is tested, \
it is Device. Not Device: clinic or laboratory equipment that measures (a scanner, an analyzer) \
and software with no hardware (an AI tool that reads scans) are Diagnostic research; a device \
used only as a tool to collect data about a disease, when the device itself is not tested, is \
Observational study; testing a treatment that a device delivers (magnetic stimulation given as a \
treatment for depression) is Procedure.
- Procedure: a specific non-surgical intervention that does not fit Medicine, Surgery, Device or \
Therapy (fecal transplant, IVF, dialysis, plasma exchange, cardioversion, a dye used to help see during care, brain \
stimulation given as a treatment). Spell a procedure name out in full with any abbreviation in \
brackets, for example "Transcranial magnetic stimulation (TMS)". Subcategory is the procedure's \
name only if most patients would recognize it (Dialysis, IVF); otherwise null.
- Supplement: subcategory is the recognizable supplement name (Vitamin D, Melatonin) or Herbal \
medicine. Herbal and traditional medicines (traditional Chinese medicine, Ayurvedic herbs) given \
as supplements or in traditional form are Supplement - Herbal medicine even if the registry \
calls them a drug.
- Therapy: Physical therapy, Virtual reality, Talk therapy, Occupational therapy, Acupuncture. \
Subcategory optional. Brain training delivered in therapist-led sessions is Therapy.
- Lifestyle: Nutrition, Exercise, Sleep, Meditation, Brain training. Self-directed exercise is \
Lifestyle - Exercise; exercise delivered as physical therapy is Therapy - Physical therapy. Brain \
training done as a daily practice or in an app is Lifestyle.
- Diagnostic research: developing or evaluating a test or decision-support tool, without a goal \
of learning something new about the participants. Subcategory only if one fits: Blood test, \
Genetic testing, Imaging. If researchers only collect measurements to understand a disease, it is \
Observational study.
- Observational study: researchers follow or measure participants, or measure what happens during \
an exposure; the study itself gives no treatment. If the person's doctor chooses the treatment as \
normal care and the study only watches or measures, it is Observational study, even if the registry \
calls it interventional. No subcategory."""

SCHEMA = {
    "type": "object",
    "properties": {
        "primary_objective": {"type": "string"},   # FIRST on purpose: written before everything else; never shown
        "category": {"type": "string", "enum": CATEGORIES},
        "subcategory": {"type": ["string", "null"]},
        "short_title": {"type": "string"},
        "goal": {"type": "string"},
        "description": {"type": "string"},
    },
    "required": ["primary_objective", "category", "subcategory", "short_title", "goal", "description"],
    "additionalProperties": False,
}

PROMPT = """You write the headline of a clinical trial card for patients who are browsing \
trials. They have no medical background and may be anxious. Help them understand the basics \
calmly: do not alarm them, and do not reassure them beyond what the record says. The full \
registry record is always one click away, so be simple, not complete. What matters most is what \
the trial aims to achieve and what a participant would experience, not the study design.

Work in this order.

STEP 1 - primary_objective (internal; patients never see it). In one or two plain sentences say \
what the researchers are mainly trying to find out, and what kind of study this is: testing \
whether a treatment works, safety, finding the right dose, whether a larger study is practical \
(feasibility or pilot), watching and measuring (observational), or developing a test. If one part \
of the study is smaller than the rest (for example a probiotic sub-study inside an observational \
study), say which part is main. Use only the record. Everything below must agree with this step.

STEP 2 - category and subcategory. Rules:

{taxonomy}

STEP 3 - the card text. Use only what the record says, with one exception: you may add short, \
well-established plain context when a patient needs it to understand what is being tested or why \
this group. Test: would a patient need this fact to understand the trial? If not, leave it out. \
Explain the condition only as far as the treatment needs. For how a treatment works, you may add \
ONE short sentence only if all three hold: it says what the treatment acts on or does, never what \
it achieves or how well it works; it is well established and can be stated plainly; and it helps a \
patient understand what is being tested. If the mechanism is unknown or experimental, leave it \
out. Never use outside knowledge to say why the research matters: do not say how common a \
condition is, how well current treatments work or fail, or what care people should get. A new \
treatment being studied is reason enough, so do not compare it with current options unless the \
record does.

- short_title: plain words, under about 14 words, one line, saying what is tested and for whom. \
Spell out abbreviations. When surgery delivers a treatment, say what it is and that it is given \
during surgery ("Gene therapy injected into the brain during surgery for advanced Parkinson's \
disease"). Move details like "in the other eye" to the goal or description.
- goal: one short, broad sentence, about 10 to 18 words, that reflects the study's primary \
objective from Step 1: what is tried, for whom, and the general hope or question. Open with the \
phrase that fits: Investigate whether / Determine whether / Evaluate whether / Understand how / \
Understand why / Develop / Compare / Identify. If the main aim is feasibility, a pilot or \
dose-finding, say so plainly ("Evaluate whether a larger study of ... is practical", "Determine \
the most suitable dose of ... for ..."). Leave out secondary aims, lists of outcomes and design \
detail (placebo or sham, phase, dose schedule, session counts) unless the comparison is the \
question. Name a treatment by what it is, not by its code or brand name. Name at most three parts \
of a program, or sum it up. Keep a defining feature of the participants when it defines the \
question. If the study tests one named or designed program, say so; if it compares two versions \
or formats, say that is the comparison. Do not say why it matters here. Do not treat equipment \
mentioned together as one device.
- description: one to three short sentences that say what the trial does and why it might \
interest a patient, without bias. Name the intervention and what is compared. Include how long it \
lasts and what participants receive or have measured when the record states them. Say plainly \
when the study includes an implant or an operation, and when participants are already having the \
surgery or treatment anyway ("People already having this surgery ..."). Describe a drug by what it \
does ("numbing medicine"), not only its name, unless the name is widely known. Explain jargon from \
the title in plain words. Mention a smaller part of the study (for example a probiotic sub-study) \
here, not in the category. Do not repeat the title and goal. A hope is allowed but not required: \
only when the record states an intended outcome, attributed and conditional ("Researchers hope \
..."), never as a fact or promise, and vary the phrasing. Do not describe what results would mean \
for patients' care. For an Observational study: no hope and no promise of benefit; say what will \
be measured or followed, in whom, and what researchers want to learn. When the record is thin, \
keep the description short. Do not add participant numbers, phase labels, or blinding detail, and do not say that people are \
assigned by chance or at random: the page shows that under "How the study works". Say what is compared.
- Wording: plain words first. If a technical word is needed to understand the trial, use it and \
explain it in brackets, for example "embolization (blocking a blood vessel)". Use the term a patient \
would use, not a coined one. Complete, grammatical sentences. Say "people who are overweight" and \
"people who have obesity", never "people with overweight". Say "deaths" or "survival", never \
"die". Say "brain training". Describe what happens in neutral, matter-of-fact words: add no risk \
language the record does not state, and no reassurance either; do not make a routine procedure \
sound dramatic. Words that imply comfort or safety ("painless", "gentle", "minimally invasive", \
"easy") are allowed only when the record itself says so. If the study is an early-phase safety \
study, say so plainly and calmly ("an early-stage study of whether X is safe"). Say it is the \
first time in people only when the phase is EARLY_PHASE1 or the record says so.

Examples written by the product owner (their category_label is "Category - Subcategory"). They \
show the length and tone to aim for; you do not need to copy their structure:
{examples}

Trial record (ClinicalTrials.gov, trimmed):
{record}"""


def off_list(gen):
    sub, cat = gen["subcategory"], gen["category"]
    return bool(sub) and cat not in FREE_SUB and sub not in SUBCATEGORIES.get(cat, [])


def _clip(s, n):
    s = s or ""
    return s if len(s) <= n else s[:n].rstrip() + " ..."


def trim_record(study):
    """The record shown to the writer. Longer than v1: the extra fields are for understanding only
    (the prompt still bans participant numbers, phase labels and blinding detail in the card)."""
    p = study["protocolSection"]
    ident, desc = p.get("identificationModule", {}), p.get("descriptionModule", {})
    design, arms = p.get("designModule", {}), p.get("armsInterventionsModule", {})
    outs = p.get("outcomesModule", {})
    elig = p.get("eligibilityModule", {})
    info = design.get("designInfo", {}) or {}
    out = {
        "briefTitle": ident.get("briefTitle"),
        "officialTitle": ident.get("officialTitle"),
        "conditions": p.get("conditionsModule", {}).get("conditions"),
        "studyType": design.get("studyType"),
        "phases": design.get("phases"),
        "primaryPurpose": info.get("primaryPurpose"),
        "allocation": info.get("allocation"),
        "interventionModel": info.get("interventionModel"),
        "masking": (info.get("maskingInfo") or {}).get("masking"),
        "enrollment": (design.get("enrollmentInfo") or {}).get("count"),
        "interventions": [{k: i.get(k) for k in ("type", "name", "description")}
                          for i in arms.get("interventions", [])],
        "armGroups": [{k: a.get(k) for k in ("label", "type", "description")}
                      for a in arms.get("armGroups", [])],
        "primaryOutcomes": [{k: (_clip(o.get(k), 300) if k == "description" else o.get(k))
                             for k in ("measure", "description", "timeFrame")}
                            for o in outs.get("primaryOutcomes", [])],
        "secondaryOutcomes": [{k: o.get(k) for k in ("measure", "timeFrame")}
                              for o in outs.get("secondaryOutcomes", [])[:5]],
        "briefSummary": desc.get("briefSummary"),
        "detailedDescription": _clip(desc.get("detailedDescription"), 3000),
        "eligibilityCriteria": _clip(elig.get("eligibilityCriteria"), 2000),
        "minimumAge": elig.get("minimumAge"),
        "maximumAge": elig.get("maximumAge"),
    }
    out = {k: v for k, v in out.items() if v not in (None, "", [])}
    return json.dumps(out, indent=1)
