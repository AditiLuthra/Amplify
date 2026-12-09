#!/usr/bin/env python3
"""
Generate card headline text (UI_DECISIONS D7, spec TAG 7 draft) and compare
it with the product owner's 12 hand-written examples.

For each trial in data/fixtures/display_examples.json, asks Claude for:
category_label, short_title, goal, description. Uses leave-one-out
few-shot: the prompt shows the OTHER fixtures as examples, never the one
being generated, so the comparison is not just copying.

The category list is fixed (UI_DECISIONS D8): the model picks one of the
eight categories and, optionally, a subcategory from that category's list
(Procedure and Supplement take a specific name instead). The report flags
any subcategory outside the list.

Output: reports/card_text_comparison.md (side by side) and
data/generated/card_text_fixtures.json (raw).

Usage:
    python3 scripts/generate_card_text.py [--limit N] [--model ID]

Key: reads ANTHROPIC_API_KEY, or AMPLIFY_ANTHROPIC_API_KEY if the first is
not passed into the session (cloud sessions strip ANTHROPIC_API_KEY).
"""
import argparse
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "data/fixtures/display_examples.json"
RAW = ROOT / "data/raw/fixtures_examples/page_0001.json"
OUT_JSON = ROOT / "data/generated/card_text_fixtures.json"
OUT_MD = ROOT / "reports/card_text_comparison.md"
MODEL = "claude-opus-5-5"

CATEGORIES = ["Medicine", "Surgery", "Procedure", "Supplement", "Therapy",
              "Lifestyle", "Diagnostic research", "Observational study"]
SUBCATEGORIES = {
    "Medicine": ["Psychedelic", "Vaccine", "Immunotherapy", "Hormone therapy", "Gene therapy",
                 "Cell therapy", "Stem cell therapy", "Antibiotic", "Antiviral"],
    "Surgery": ["Gene therapy", "Stem cell therapy", "Cell therapy"],
    "Therapy": ["Physical therapy", "Virtual reality", "Talk therapy", "Occupational therapy",
                "Acupuncture"],
    "Lifestyle": ["Nutrition", "Exercise", "Sleep", "Meditation"],
    "Diagnostic research": ["Blood test", "Genetic testing", "Imaging"],
}
FREE_SUB = {"Procedure", "Supplement"}  # specific name, not a fixed list

TAXONOMY = """Pick ONE category by what the patient primarily experiences, even if \
the trial fits two. Categorize what is being TESTED, not who it is for: the \
patient population never decides the category (a rehab program for people on \
dialysis is Therapy - Physical therapy). But if the new thing tested is a way \
of giving a procedure (e.g. a new dialysis schedule to help rehab work), the \
procedure is the category (Procedure - Dialysis). A subcategory is never \
the same word as a category name (no "Surgery - Procedure").
- Medicine: receiving a medicinal treatment (new or repurposed drug), including \
a drug injected into muscle. When several subcategories are correct, choose the \
one that describes the treatment actually given, not its mechanism (engineered \
immune cells given to a patient = Cell therapy); if none is clearly better for \
a patient, use no subcategory. Herbal and traditional medicines are NOT \
Medicine: see Supplement. \
Subcategory only if one fits: Psychedelic, Vaccine, Immunotherapy, Hormone therapy, \
Gene therapy, Cell therapy, Stem cell therapy (only when no surgery is involved), \
Antibiotic, Antiviral. Otherwise null.
- Surgery: undergoing an operation, when the operation itself (its technique, \
device or approach) is what is tested. If the tested item is something used \
during or around an operation that patients are already having (e.g. a dye to \
find a structure, a nerve block), it is Procedure, not Surgery. Cells or devices implanted by an operation \
(e.g. stem cells transplanted into the brain) are Surgery, not Medicine. \
Gene therapy is Surgery only if brain (or other) surgery is needed to deliver \
it; otherwise Medicine - Gene therapy. Subcategory: when the surgery delivers a \
treatment, name it: Gene therapy, Stem cell therapy, Cell therapy (e.g. \
"Surgery - Stem cell therapy"). When the operation itself is what is tested, null.
- Procedure: a specific non-surgical medical intervention that does not fit \
Medicine, Surgery or Therapy (e.g. fecal transplant, IVF, dialysis, plasma \
exchange, electrical cardioversion, nerve block, magnetic or electrical brain \
stimulation). Spell a procedure name out in full, with any abbreviation \
after it in brackets, e.g. "Transcranial magnetic stimulation (TMS)". Subcategory = the specific \
procedure name only when it is recognizable and helps a patient find the trial \
(e.g. "Dialysis", "IVF"); otherwise null.
- Supplement: subcategory = the recognizable supplement name (e.g. Melatonin). \
Herbal and traditional medicines (e.g. traditional Chinese herbal capsules) are \
Supplement with subcategory "Herbal medicine", even when the registry calls them \
a drug or they are approved in another country: the category follows how the \
patient experiences them. Say what they are in plain words in the description.
- Therapy: therapeutic treatment or structured therapeutic activities. \
Subcategory only if one fits: Physical therapy, Virtual reality, Talk therapy, \
Occupational therapy, Acupuncture. Otherwise null.
- Lifestyle: changes to daily life. Subcategory only if one fits: Nutrition, \
Exercise, Sleep, Meditation. Brain-training games or apps done as daily practice \
are Lifestyle, not Therapy.
- Diagnostic research: helping researchers develop or evaluate a medical test or \
device, with no new insight about the participant (e.g. developing a test for \
light sensitivity). Subcategory only if one fits: Blood test, Genetic testing, \
Imaging. If researchers only collect measurements to understand a disease, \
use Observational study instead.
- Observational study: researchers follow or measure participants to understand \
a condition, or to measure what happens during an exposure (e.g. wearing a VR \
headset during a brain recording); no treatment is given. Subcategory always null.
Never force a subcategory; null is better than a poor fit."""


def display_label(category, sub):
    return f"{category} - {sub}" if sub else category


SCHEMA = {
    "type": "object",
    "properties": {
        "category": {"type": "string", "enum": CATEGORIES},
        "subcategory": {"type": ["string", "null"]},
        "short_title": {"type": "string"},
        "goal": {"type": "string"},
        "description": {"type": "string"},
    },
    "required": ["category", "subcategory", "short_title", "goal", "description"],
    "additionalProperties": False,
}

PROMPT = """You write the headline of a clinical trial card for patients \
browsing trials. Write in plain language a non-specialist understands.

Fields:
- category, subcategory: see the rules below.
- short_title: under about 14 words, says what is tested and for whom. When \
surgery delivers a treatment, say what the treatment is and that it is given \
during surgery, e.g. "Gene therapy injected into the brain during surgery for \
advanced Parkinson's disease".
- goal: usually one plain sentence, two only if needed for clarity, saying \
exactly what researchers are trying to determine. After reading it, an ordinary \
patient should know: (1) what treatment, intervention, program or research \
activity is studied; (2) in which condition or patient group; (3) what \
researchers hope to improve, measure or understand; (4) the specific question \
the trial answers. A useful (flexible, not mandatory) shape: research objective \
+ specific intervention or approach + intended outcome + patient population. \
Open with the phrase that fits: "Investigate whether" (a potential treatment or \
intervention); "Determine whether" (a specific question or comparison); \
"Evaluate whether" (safety, effectiveness, feasibility or usability); \
"Understand how" (disease mechanisms or progression); "Understand why" \
(differences between patients or outcomes); "Develop" (a diagnostic method or \
tool); "Compare" (two distinct treatments or approaches); "Identify" (risk \
factors, biological markers or predictors). Use simple words, never phrases \
like "assess the efficacy", "characterize the tolerability profile" or \
"elucidate the mechanisms". Leave out study-design detail (placebo or sham, \
phase, dose schedule, number of sessions) unless the comparison IS the \
question. Name a treatment by what it is, not its code or brand name \
(e.g. "stem cell-grown brain cells", not "bemdaneprocel"). When a program has \
many parts, name at most three, or sum it up ("an at-home therapy program"). \
The goal is a short, broad summary: what is being tried, for whom, and the \
general hope, in about 10-18 words. Leave out therapy names a patient would not \
know, secondary aims, feasibility questions and lists of outcomes or program \
parts. Missing details is fine; being too detailed is not. Examples: \
"Investigate whether virtual reality can help older adults with depression." \
"Investigate whether taking melatonin can improve sleep and recovery in teens \
after major surgery." The goals in the owner's examples below are the MOST \
detail allowed; prefer shorter. If the trial tests one specific named or \
designed program or protocol, say so ("a personalized online program", "one \
home-based program"), not the whole approach; if it compares two versions or \
formats of something, say that is what is compared. Write complete, \
grammatical sentences. Never use the verb "die": say "deaths" or "survival". \
Say "brain training", not "thinking training". Do not mention surgery or any \
other option as an alternative unless the record does. Do not say why it matters: that belongs in description, so the two \
fields never repeat each other.
- description: one or two sentences: the problem patients face today, then \
what researchers hope this could change. State the hope as a hope, attributed \
and conditional ("Researchers hope ..."), never as a fact or promise of benefit. \
No study logistics: no participant numbers, ages, phase, blinding, control \
group, study length, or what happens after the study. \
Use only facts in the record; do not invent numbers. Do NOT claim how well \
current treatments work, how common or hard to treat a condition is, or what \
care people should get, unless the record says it; describe the problem only \
with what the record states, and keep the hope modest. Do not suggest what the \
results would mean for patients' care. Explain any technical term from the \
registry title (e.g. gait, prep) in plain words; describe a drug by what it \
does ("numbing medicine") rather than only by its name, unless the name is \
widely known. If the record says participants are already having a surgery or \
treatment regardless of the study, say so in one clause ("People already having \
this surgery ..."), because it tells patients the trial is relevant to them. \
If the study itself includes implanting a device or any other operation, say so plainly. \
For an Observational study category: no "researchers hope" and no promise of \
benefit; say what will be measured or followed, in whom, and what the \
researchers want to learn.

{taxonomy}

Examples written by the product owner (their category_label is \
"Category - Subcategory"):
{examples}

Trial record (ClinicalTrials.gov, trimmed):
{record}"""


def get_key():
    return os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("AMPLIFY_ANTHROPIC_API_KEY")


def trim_record(study):
    p = study["protocolSection"]
    ident, desc = p.get("identificationModule", {}), p.get("descriptionModule", {})
    design, arms = p.get("designModule", {}), p.get("armsInterventionsModule", {})
    out = {
        "briefTitle": ident.get("briefTitle"),
        "officialTitle": ident.get("officialTitle"),
        "conditions": p.get("conditionsModule", {}).get("conditions"),
        "studyType": design.get("studyType"),
        "phases": design.get("phases"),
        "primaryPurpose": design.get("designInfo", {}).get("primaryPurpose"),
        "interventions": [
            {k: i.get(k) for k in ("type", "name", "description")}
            for i in arms.get("interventions", [])
        ],
        "primaryOutcomes": [o.get("measure") for o in p.get("outcomesModule", {}).get("primaryOutcomes", [])],
        "briefSummary": desc.get("briefSummary"),
        "minimumAge": p.get("eligibilityModule", {}).get("minimumAge"),
        "maximumAge": p.get("eligibilityModule", {}).get("maximumAge"),
    }
    return json.dumps(out, indent=1)


def fmt_example(e):
    return json.dumps({k: e.get(k) for k in ("category_label", "short_title", "goal", "description")
                       if e.get(k)} | {"briefTitle": e.get("subtitle_brief_title")}, indent=1)


def generate(client, model, examples, target, study):
    others = "\n\n".join(fmt_example(e) for e in examples if e["nct_id"] != target["nct_id"])
    resp = client.messages.create(
        model=model,
        max_tokens=4000,
        output_config={"effort": "low", "format": {"type": "json_schema", "schema": SCHEMA}},
        messages=[{"role": "user", "content": PROMPT.format(taxonomy=TAXONOMY, examples=others, record=trim_record(study))}],
    )
    if resp.stop_reason != "end_turn":
        return None
    out = json.loads(next(b.text for b in resp.content if b.type == "text"))
    out["category_label"] = display_label(out["category"], out["subcategory"])
    return out


def off_list(gen):
    sub, cat = gen["subcategory"], gen["category"]
    return bool(sub) and cat not in FREE_SUB and sub not in SUBCATEGORIES.get(cat, [])


def write_report(rows, model):
    lines = [
        "# Generated card text vs. product owner's examples",
        "",
        f"Model: `{model}`, leave-one-out few-shot (each trial's own example withheld). "
        "Generated text, for review; not yet shown to users.",
        "",
    ]
    for ex, gen in rows:
        lines.append(f"## {ex['nct_id']}")
        if gen is None:
            lines += ["", "_Generation failed (refusal, cut-off or API error)._", ""]
            continue
        new = " **(subcategory not on list)**" if off_list(gen) else ""
        lines += ["", "| Field | Owner | Generated |", "|---|---|---|"]
        for f in ("category_label", "short_title", "goal", "description"):
            g = gen[f] + (new if f == "category_label" else "")
            lines.append(f"| {f} | {(ex.get(f) or '_(none given)_')} | {g} |".replace("\n", " "))
        lines.append("")
    OUT_MD.write_text("\n".join(lines))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--nct", nargs="+", help="unseen trials: fetch from ClinicalTrials.gov, "
                    "use all 12 fixtures as examples, write reports/card_text_unseen.md")
    args = ap.parse_args()
    if not get_key():
        raise SystemExit("Needs ANTHROPIC_API_KEY or AMPLIFY_ANTHROPIC_API_KEY in the environment.")
    import anthropic
    client = anthropic.Anthropic(api_key=get_key(), default_headers=({'anthropic-workspace-id': os.environ['AMPLIFY_ANTHROPIC_WORKSPACE_ID']} if os.environ.get('AMPLIFY_ANTHROPIC_WORKSPACE_ID') else None))

    examples = json.loads(FIXTURES.read_text())["examples"]
    if args.nct:
        return run_unseen(client, args.model, examples, args.nct)
    studies = {s["protocolSection"]["identificationModule"]["nctId"]: s
               for s in json.loads(RAW.read_text())["studies"]}
    rows = []
    for ex in examples[: args.limit]:
        try:
            gen = generate(client, args.model, examples, ex, studies[ex["nct_id"]])
        except anthropic.APIError as e:
            print(f"{ex['nct_id']}: API error {e}")
            gen = None
        print(f"{ex['nct_id']}: {'ok' if gen else 'FAILED'}")
        rows.append((ex, gen))
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps([{"nct_id": e["nct_id"], "generated": g, "model": args.model}
                                    for e, g in rows], indent=1))
    write_report(rows, args.model)
    print(f"wrote {OUT_MD.relative_to(ROOT)} and {OUT_JSON.relative_to(ROOT)}")


def fetch_study(nct):
    import urllib.request
    with urllib.request.urlopen(f"https://clinicaltrials.gov/api/v2/studies/{nct}") as r:
        return json.load(r)


def run_unseen(client, model, examples, ncts):
    lines = ["# Generated card text for trials the generator has not seen", "",
             f"Model: `{model}`, all 12 owner examples as few-shot. For review; not shown to users.", ""]
    for nct in ncts:
        study = fetch_study(nct)
        gen = generate(client, model, examples, {"nct_id": None}, study)
        print(f"{nct}: {'ok' if gen else 'FAILED'}")
        ident = study["protocolSection"]["identificationModule"]
        title = ident.get("officialTitle") or ident["briefTitle"]
        lines += [f"## {nct}", "", f"Subtitle (official title): {title}", ""]
        if not gen:
            lines += ["_Generation failed._", ""]
            continue
        flag = " **(subcategory not on list)**" if off_list(gen) else ""
        lines += [f"- **Category:** {gen['category_label']}{flag}",
                  f"- **Short title:** {gen['short_title']}",
                  f"- **Goal:** {gen['goal']}",
                  f"- **Description:** {gen['description']}", ""]
    out = ROOT / "reports/card_text_unseen.md"
    out.write_text("\n".join(lines))
    print(f"wrote {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
