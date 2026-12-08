#!/usr/bin/env python3
"""
Milestone 7, Part B: parsing eligibility criteria (TAGGING_SPEC_v0.5.md
sec. 6) and Tier B/C/D exclusion evaluation (sec. 5).

Three stages, only the last of which needs real language understanding:

  Stage 1 - split inclusion from exclusion (regex on header variants).
            Deterministic. Runs on the full corpus here.
  Stage 2 - split the exclusion block into atomic, verbatim criteria
            (bullets/numbers/line breaks). Deterministic. Runs on the
            full corpus here.
  Stage 3 - structure each atomic criterion into
            {verbatim, concept, qualifier, threshold, tier}. This is a
            semantic judgment call per criterion (same reason CLAUDE.md
            calls this "the only part needing an LLM") - not run at full
            scale in this sandbox (no ANTHROPIC_API_KEY configured). Run
            by hand here, by Claude, on Milestone 1's existing 10-record
            manual-review sample (reports/eligibility_criteria_sample.md)
            instead, and recorded as such rather than silently faked or
            skipped - see reports/milestone_7_status.md.

Records that fail Stage 1 go to a logged bucket, never silently mangled
(spec's own instruction).

Usage:
    python3 scripts/parse_eligibility.py "uterine fibroids"
"""
import argparse
import json
import os
import re
from pathlib import Path

STAGE3_MODEL = "claude-opus-5-5"
STAGE3_SCHEMA = {
    "type": "object",
    "properties": {
        "criteria": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "verbatim": {"type": "string"},
                    "concept": {"type": "string"},
                    "qualifier": {"type": ["string", "null"]},
                    "threshold": {"type": ["string", "null"]},
                },
                "required": ["verbatim", "concept", "qualifier", "threshold"],
                "additionalProperties": False,
            },
        }
    },
    "required": ["criteria"],
    "additionalProperties": False,
}
STAGE3_PROMPT = """You structure exclusion criteria from a clinical trial record \
(ClinicalTrials.gov). For each numbered criterion below, return one object:
- verbatim: the criterion text exactly as given, unchanged
- concept: the underlying condition, treatment, or state, short and lowercase \
(e.g. "diabetes", "prior uterine surgery", "pregnancy")
- qualifier: the word(s) narrowing the concept (e.g. "uncontrolled", "active", \
"within 5 years"), or null if none. Do not invent one.
- threshold: a numeric or lab cut-off stated in the text (e.g. "HbA1c > 9%"), or null
Return exactly one object per criterion, in the same order. Do not judge \
whether any person is excluded; that is decided later per user.

Criteria:
{numbered}"""


def stage3_structure(criteria, client, model=STAGE3_MODEL):
    """Stage 3 (spec sec. 6): one API call per trial. Tier is NOT assigned
    here - it depends on the user's answers (sec. 5), while this step runs
    once per trial at ingest and must be user-independent. Returns None on
    refusal, length cut-off or a count mismatch, so the caller logs it
    instead of keeping half-structured output."""
    if not criteria:
        return []
    numbered = "\n".join(f"{i}. {c}" for i, c in enumerate(criteria, 1))
    resp = client.messages.create(
        model=model,
        max_tokens=16000,
        output_config={"effort": "low", "format": {"type": "json_schema", "schema": STAGE3_SCHEMA}},
        messages=[{"role": "user", "content": STAGE3_PROMPT.format(numbered=numbered)}],
    )
    if resp.stop_reason != "end_turn":
        return None
    text = next(b.text for b in resp.content if b.type == "text")
    out = json.loads(text)["criteria"]
    if len(out) != len(criteria):
        return None
    # Keep the registry's text as the verbatim string even if the model
    # altered it - the sec. 5 display rule quotes the original.
    for item, original in zip(out, criteria):
        item["verbatim_matches"] = item["verbatim"] == original
        item["verbatim"] = original
    return out

HEADER_RE = re.compile(r"(exclusion\s*criteria\s*(?:include)?s?\s*:?|key\s*exclusion\s*criteria\s*:?)", re.IGNORECASE)
BULLET_RE = re.compile(r"^\s*(?:\\?[*\-•]|\\?\[\d+\\?\]|\d+[.)])\s*")


def slugify(condition: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "_", condition.lower()).strip("_")
    return slug or "condition"


def load_studies(raw_dir: Path) -> list:
    studies = []
    for page_file in sorted(raw_dir.glob("page_*.json")):
        data = json.loads(page_file.read_text())
        studies.extend(data.get("studies", []))
    return studies


def stage1_split(criteria_text: str):
    """Returns (inclusion_text, exclusion_text) or None if no exclusion
    header is found - a real split failure, logged by the caller rather
    than force-split."""
    if not criteria_text or not criteria_text.strip():
        return None
    m = HEADER_RE.search(criteria_text)
    if not m:
        return None
    return criteria_text[: m.start()], criteria_text[m.end():]


def stage2_atomize(exclusion_text: str):
    """Splits an exclusion block into atomic, verbatim criteria. A bullet
    line starts a new criterion; a non-bullet line is appended to the
    current one (handles wrapped lines and nested sub-lists as part of
    their parent criterion, matching how the spec's own worked example
    treats one top-level bullet as one criterion).

    Two real-corpus edge cases this has to get right, not just the common
    case (found by checking output against Milestone 1's known 10-record
    sample - see reports/milestone_7_status.md):
      - A stray trailing bullet marker with nothing after it (e.g. a lone
        "\\-" left over from the registry's own formatting) must not be
        kept as an empty criterion, and must not make the real prose
        before it look like "preamble before the first bullet" (which
        would otherwise be silently dropped).
      - A block with no bullets at all is one criterion (the whole
        prose), not zero - unless it's genuinely "None".
    """
    lines = exclusion_text.split("\n")
    criteria = []
    preamble_parts = []
    current = None
    for line in lines:
        if not line.strip():
            continue
        if BULLET_RE.match(line):
            if current is not None:
                criteria.append(current.strip())
            current = BULLET_RE.sub("", line, count=1)
        elif current is not None:
            current += " " + line.strip()
        else:
            preamble_parts.append(line.strip())
    if current is not None:
        criteria.append(current.strip())

    # Drop empty criteria (a bullet marker with nothing after it - noise,
    # not a blank requirement) rather than keeping a blank entry.
    criteria = [c for c in criteria if c.strip()]

    if criteria:
        return [c for c in criteria if c.lower() != "none"]

    # No real (non-empty) bullets anywhere. Whatever came before the first
    # bullet-like line (if any) is the actual content, not preamble to
    # discard - the only thing that looked like a bullet was noise.
    combined = " ".join(preamble_parts).strip()
    if not combined or combined.lower() == "none":
        return []
    return [combined]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("condition")
    parser.add_argument("--raw-dir", default=None)
    parser.add_argument("--out", default=None)
    parser.add_argument("--stage3", action="store_true",
                        help="Run Stage 3 through the Claude API (needs ANTHROPIC_API_KEY)")
    parser.add_argument("--limit", type=int, default=None,
                        help="Stage 3 on only the first N split records (for a cheap trial run)")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    slug = slugify(args.condition)
    raw_dir = Path(args.raw_dir) if args.raw_dir else repo_root / "data" / "raw" / slug
    out_path = Path(args.out) if args.out else repo_root / "data" / "tagged" / f"{slug}_eligibility.json"

    manifest_path = raw_dir / "_manifest.json"
    if not manifest_path.exists():
        raise SystemExit(f"No cached data at {raw_dir}. Run scripts/fetch_trials.py {args.condition!r} first.")

    studies = load_studies(raw_dir)
    results = []
    split_failures = []
    total_criteria = 0

    for s in studies:
        nct_id = s["protocolSection"]["identificationModule"]["nctId"]
        criteria_text = s["protocolSection"].get("eligibilityModule", {}).get("eligibilityCriteria")
        split = stage1_split(criteria_text)
        if split is None:
            split_failures.append(nct_id)
            results.append({"nct_id": nct_id, "split_failed": True, "exclusion_criteria": []})
            continue
        _, exclusion_text = split
        atomized = stage2_atomize(exclusion_text)
        total_criteria += len(atomized)
        results.append({"nct_id": nct_id, "split_failed": False, "exclusion_criteria": atomized})

    stage3_failures = []
    stage3_done = 0
    if args.stage3:
        key = os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("AMPLIFY_ANTHROPIC_API_KEY")
        if not key:
            raise SystemExit("--stage3 needs ANTHROPIC_API_KEY or AMPLIFY_ANTHROPIC_API_KEY in the environment.")
        import anthropic
        client = anthropic.Anthropic(api_key=key, default_headers=({'anthropic-workspace-id': os.environ['AMPLIFY_ANTHROPIC_WORKSPACE_ID']} if os.environ.get('AMPLIFY_ANTHROPIC_WORKSPACE_ID') else None))
        todo = [r for r in results if not r["split_failed"]]
        if args.limit is not None:
            todo = todo[: args.limit]
        for r in todo:
            try:
                structured = stage3_structure(r["exclusion_criteria"], client)
            except anthropic.APIError as e:
                print(f"[stage3] {r['nct_id']}: API error {e}")
                structured = None
            if structured is None:
                stage3_failures.append(r["nct_id"])
            else:
                r["structured"] = structured
                r["stage3_model"] = STAGE3_MODEL
                stage3_done += 1

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(results, indent=2) + "\n")

    print(f"[done] {len(results)} records -> {out_path}")
    print(f"[stage1] split failed (logged, not force-split): {len(split_failures)}/{len(results)}")
    print(f"[stage2] {total_criteria} atomic exclusion criteria extracted across "
          f"{len(results) - len(split_failures)} successfully-split records")
    if args.stage3:
        print(f"[stage3] structured {stage3_done} records with {STAGE3_MODEL}; "
              f"failed (logged, not kept): {len(stage3_failures)}"
              + (f" - {', '.join(stage3_failures)}" if stage3_failures else ""))
    else:
        print("[stage3] not run - pass --stage3 (needs ANTHROPIC_API_KEY).")
    if split_failures:
        print(f"         split-failed NCT IDs: {', '.join(split_failures)}")


if __name__ == "__main__":
    main()
