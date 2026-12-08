#!/usr/bin/env python3
"""
Generate card headline text (UI_DECISIONS D7, spec TAG 7 draft) and compare
it with the product owner's 12 hand-written examples.

For each trial in data/fixtures/display_examples.json, asks Claude for:
category_label, short_title, goal, why_important. Uses leave-one-out
few-shot: the prompt shows the OTHER fixtures as examples, never the one
being generated, so the comparison is not just copying.

The category list is still open (D7), so the model may use the labels seen
in the examples ("Top - Sub" form) or propose a new one; new labels are
flagged in the report for the owner to judge.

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

SCHEMA = {
    "type": "object",
    "properties": {
        "category_label": {"type": "string"},
        "short_title": {"type": "string"},
        "goal": {"type": "string"},
        "why_important": {"type": "string"},
    },
    "required": ["category_label", "short_title", "goal", "why_important"],
    "additionalProperties": False,
}

PROMPT = """You write the headline of a clinical trial card for patients \
browsing trials. Write in plain language a non-specialist understands.

Fields:
- category_label: what the patient would actually experience, e.g. \
"Surgery", "Therapy", "Testing", "Observational study", "Supplement - Melatonin", \
"Lifestyle - Exercise". Use "Top - Sub" when a sub-type helps. Prefer labels \
from the examples; a new one only if none fits.
- short_title: under about 12 words, says what is tested and for whom.
- goal: one sentence, starting with a verb, on what the trial is trying to find out.
- why_important: one or two sentences on why it matters to patients. You may \
state what researchers hope for, but always as a hope, attributed and \
conditional ("Researchers hope ..."), never as a fact or promise of benefit. \
Use only facts in the record; do not invent numbers.

Examples written by the product owner:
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
    return json.dumps({k: e.get(k) for k in ("category_label", "short_title", "goal", "why_important")
                       if e.get(k)} | {"briefTitle": e.get("subtitle_brief_title")}, indent=1)


def generate(client, model, examples, target, study):
    others = "\n\n".join(fmt_example(e) for e in examples if e["nct_id"] != target["nct_id"])
    resp = client.messages.create(
        model=model,
        max_tokens=4000,
        output_config={"effort": "low", "format": {"type": "json_schema", "schema": SCHEMA}},
        messages=[{"role": "user", "content": PROMPT.format(examples=others, record=trim_record(study))}],
    )
    if resp.stop_reason != "end_turn":
        return None
    return json.loads(next(b.text for b in resp.content if b.type == "text"))


def write_report(rows, known_labels, model):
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
        new = "" if gen["category_label"] in known_labels else " **(new label)**"
        lines += ["", "| Field | Owner | Generated |", "|---|---|---|"]
        for f in ("category_label", "short_title", "goal", "why_important"):
            g = gen[f] + (new if f == "category_label" else "")
            lines.append(f"| {f} | {(ex.get(f) or '_(none given)_')} | {g} |".replace("\n", " "))
        lines.append("")
    OUT_MD.write_text("\n".join(lines))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int)
    ap.add_argument("--model", default=MODEL)
    args = ap.parse_args()
    if not get_key():
        raise SystemExit("Needs ANTHROPIC_API_KEY or AMPLIFY_ANTHROPIC_API_KEY in the environment.")
    import anthropic
    client = anthropic.Anthropic(api_key=get_key(), default_headers=({'anthropic-workspace-id': os.environ['AMPLIFY_ANTHROPIC_WORKSPACE_ID']} if os.environ.get('AMPLIFY_ANTHROPIC_WORKSPACE_ID') else None))

    examples = json.loads(FIXTURES.read_text())["examples"]
    studies = {s["protocolSection"]["identificationModule"]["nctId"]: s
               for s in json.loads(RAW.read_text())["studies"]}
    known = {e["category_label"] for e in examples if e.get("category_label")}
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
    write_report(rows, known, args.model)
    print(f"wrote {OUT_MD.relative_to(ROOT)} and {OUT_JSON.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
