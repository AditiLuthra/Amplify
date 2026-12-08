"""Milestone 10/13: structured, patient-facing trial summaries, cached by
source-content hash so a mature corpus is almost never re-summarized.

Problem this solves: the product owner wants every trial presented the way
a patient would actually think about it - what kind of thing is this
(category), what's it about (a short patient-friendly title), what are
researchers trying to find out (goal), and why should I care (why it
matters) - not a single generic paraphrase, and not ClinicalTrials.gov's
researcher-facing framing. "Product Brief V2" (2026-12-08) gives the exact
structure, a 7-category patient-experience taxonomy, and 12 reference
examples this script's prompt is built from.

Design (see docs/UI_DECISIONS.md D14/D19 for the full rationale):
  - Hash each trial's own title+brief_summary text. Only call the LLM when
    that hash doesn't match what's cached (new trial, or the sponsor edited
    the text) - never on a calendar schedule alone. A trial whose text never
    changes is summarized exactly once, ever, no matter how many pipeline
    runs or years pass.
  - The cache (data/ai_summaries/<slug>.json) is the durable, checked-in
    asset. This script reads it, decides what's stale, and - only if
    ANTHROPIC_API_KEY is set - calls the API for the stale/missing ones,
    then writes the cache back and merges the result into the per-condition
    tagged JSON (the same file tag_trials.py produces) as "ai_summary", so
    web/index.html has one place to read from.
  - Grounded strictly in that trial's own title+brief_summary - never asked
    to use outside medical knowledge, never asked for an opinion on
    efficacy/safety/recommendation (same boundary as the "ask about this
    trial" chatbot idea that was parked for exactly that reason, and the
    same boundary Product Brief V2 sec. 8's "beyond ClinicalTrials.gov"
    enrichment would cross - that part is NOT built here; see the "known
    gap vs. the brief" note below). Always marked "generated": true
    (CLAUDE.md P4 - generated text must say so; verbatim original stays
    available alongside it in display.brief_title/display.brief_summary,
    untouched by this script).
  - The API key lives wherever this script runs (your machine, a cron job,
    CI) - never in web/index.html or any file shipped to a visitor's
    browser. This mirrors scripts/tag6_cost.py's existing
    ANTHROPIC_API_KEY-gated Stage 2 step; same boundary, same reason.

Known gap vs. Product Brief V2 (deliberately not built here - MVP scope,
per the brief's own "do not overengineer the MVP" instruction):
  - Sec. 8's source enrichment beyond ClinicalTrials.gov (academic/sponsor
    sites, recruitment pages) - this script is still grounded only in
    title+brief_summary, same as before. Explaining "why replacing
    dopamine-producing cells matters" the way the brief's own Parkinson's
    example does would need that enrichment; without it, "why_important"
    stays limited to what the registry text itself supports.
  - Sec. 2's oncology/MSK-MIND referral scope boundary - neither of this
    product's two current conditions (uterine fibroids, endometriosis) is
    oncology, so this hasn't been hit yet, but it's not implemented.
  - Sec. 10/11's structured international-eligibility and
    participation-burden fields - separate data-model work, not part of
    this summary-generation step.
  - Sec. 9's source enrichment is wired into the SAME TAG 6 cost pipeline
    as before (financial fields are unchanged by this script).

Usage:
    pip install anthropic   # only needed to actually call the API
    export ANTHROPIC_API_KEY=...
    python3 scripts/summarize_trials.py "uterine fibroids"
    python3 scripts/summarize_trials.py "uterine fibroids" --dry-run
    python3 scripts/summarize_trials.py "uterine fibroids" --limit 20
    python3 scripts/summarize_trials.py "uterine fibroids" --model claude-haiku-5-5

No ANTHROPIC_API_KEY set -> automatically runs as a dry run: computes and
reports what would be sent, touches no network, and still writes
"ai_summary": null for any trial with no cached entry (so the tagged JSON's
shape stays the same whether or not summaries exist yet).
"""

import argparse
import datetime
import hashlib
import json
import os
import re
from pathlib import Path

CATEGORIES = [
    "Medicine", "Surgery", "Supplement", "Therapy", "Lifestyle",
    "Testing", "Observational study",
]

SYSTEM_PROMPT = (
    "You write a structured, patient-facing summary of a single clinical "
    "trial, from a trial's official title and description. Audience: a "
    "worried patient or family member with no clinical training, scrolling "
    "through many trials and deciding which are worth a closer look. "
    "Output a single JSON object with exactly these fields: category, "
    "subcategory, patient_title, goal, why_important, significance.\n"
    "\n"
    "GROUNDING (mandatory):\n"
    "- Use only the title and description given to you. Do not add "
    "outside medical knowledge about the drug, device, or condition, and "
    "do not infer a mechanism of action the text doesn't support.\n"
    "- Give no opinion on whether the trial is safe, effective, or a good "
    "idea. State only what it is testing and, if given, who it enrolls.\n"
    "- Account for randomization, placebo/sham groups, and control arms: "
    "describe potential benefits as potential, never guaranteed, and note "
    "when only some participants would receive the experimental option.\n"
    "\n"
    "CATEGORY (one of: Medicine, Surgery, Supplement, Therapy, Lifestyle, "
    "Testing, Observational study):\n"
    "- Categorize by what the PARTICIPANT EXPERIENCES, not the regulatory "
    "or scientific classification. A biological product delivered via "
    "surgical implantation or transplantation is Surgery, not Medicine, "
    "even if it is technically a drug or biologic. An experimental "
    "pacemaker is Surgery, not a medical device category - there is no "
    "'Medical device' or 'Health technology' category.\n"
    "- When a trial compares a NON-INVASIVE option against actual surgery "
    "(e.g. focused ultrasound ablation vs. myomectomy), do not default to "
    "'Surgery' alone - a patient scrolling past might skip a trial labeled "
    "Surgery specifically to avoid an operation, never realizing the "
    "experimental option being tested is less invasive than what they're "
    "already facing. That's a false negative this platform must not cause. "
    "Make the non-invasive nature explicit in the subcategory (e.g. "
    "'Surgery - Non-invasive alternative') and in patient_title, so the "
    "heading itself doesn't read as 'this trial means an operation.'\n"
    "- Supplement is its own category, never a Medicine subcategory.\n"
    "- Testing (not 'Testing & Diagnosis') covers developing or validating "
    "a test, or research-based assessments - never imply participants "
    "receive a clinically actionable individual diagnosis or personal "
    "results unless the text explicitly says so.\n"
    "- subcategory is optional - use it only when it genuinely helps a "
    "patient scrolling past quickly tell trials apart (e.g. Surgery - "
    "Implant, Therapy - Virtual reality, Lifestyle - Nutrition, Supplement "
    "- Melatonin). Output null when no subcategory is clearly warranted, "
    "forced, vague ('New technique'), or when multiple activities are "
    "involved with no single dominant one.\n"
    "\n"
    "PATIENT_TITLE (a short, specific, patient-friendly description - NOT "
    "a repeat of the official title):\n"
    "- Do not narrow the eligible audience beyond what the trial actually "
    "restricts. Don't title a trial as being for a specific age group or "
    "narrower condition than its real eligibility, even if that population "
    "is a common example - only reflect a restriction the text actually "
    "states.\n"
    "\n"
    "GOAL (one sentence, occasionally two, stating the SPECIFIC research "
    "question - not a general claim that a class of treatment works):\n"
    "- Name the intervention being evaluated, the condition/population, "
    "and the outcome being investigated. Include the comparator only when "
    "it materially improves understanding.\n"
    "- Distinguish a feasibility/safety/acceptability study from an "
    "efficacy study - don't phrase an early feasibility study as if it "
    "were testing whether the treatment works.\n"
    "- Bad: 'Determine whether physical therapy helps stroke survivors.' "
    "Good: 'Determine whether adding a technology-enabled, at-home "
    "rehabilitation program to standard stroke care improves arm movement "
    "more than standard care alone.' The difference: name the SPECIFIC "
    "program/intervention being tested, not the general category.\n"
    "\n"
    "WHY_IMPORTANT (one short paragraph, the most important field):\n"
    "- Explain the medical problem, unmet need, or practical barrier this "
    "addresses, and what existing approaches can't accomplish, when the "
    "source text supports it.\n"
    "- Work concrete, specific patient benefits into the paragraph "
    "naturally where the text supports them (e.g. 'participants may also "
    "receive dietary counseling and prepared meals') rather than vague "
    "claims of benefit.\n"
    "- Do not manufacture innovation or excitement. Most trials are not "
    "groundbreaking - plenty address access, cost, convenience, or disease "
    "understanding instead, and that's a legitimate kind of significance "
    "too. Never force an 'innovation' framing onto an incremental or "
    "access-oriented study just to make it sound exciting.\n"
    "- Every sentence must add real information. No generic filler like "
    "'this could help improve patient outcomes' that could apply to any "
    "trial.\n"
    "\n"
    "SIGNIFICANCE (optional, null unless genuinely warranted - most trials "
    "should have null here):\n"
    "- A single short bolded-in-meaning concluding sentence, ONLY when the "
    "trial represents a fundamentally different kind of approach (e.g. "
    "restoring lost biological function vs. managing symptoms) and the "
    "source text actually supports that framing. Never a generic "
    "restatement of why_important - if it doesn't add a genuinely new "
    "point, output null.\n"
    "\n"
    "Output strict JSON only. No markdown formatting, no prose outside "
    "the JSON object."
)

RESPONSE_SCHEMA = {
    "type": "object",
    "properties": {
        "category": {"type": "string", "enum": CATEGORIES},
        "subcategory": {"type": ["string", "null"]},
        "patient_title": {"type": "string"},
        "goal": {"type": "string"},
        "why_important": {"type": "string"},
        "significance": {"type": ["string", "null"]},
    },
    "required": ["category", "subcategory", "patient_title", "goal", "why_important", "significance"],
    "additionalProperties": False,
}

# Keep this well under the request's max_tokens - this is a short, simple
# rewrite task, not something that benefits from a large thinking budget
# (see claude-api skill's cost-optimization guidance: classification/
# summarization tasks hold quality fine at low effort).
MAX_OUTPUT_TOKENS = 600


def slugify(condition: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "_", condition.lower()).strip("_")
    return slug or "condition"


def source_hash(brief_title, brief_summary) -> str:
    """Hash of the exact text a summary would be generated from. Changing
    either field changes this hash, which is the only thing that triggers
    regeneration - see the module docstring."""
    normalized = (brief_title or "").strip() + "\n\n" + (brief_summary or "").strip()
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def load_cache(cache_path: Path) -> dict:
    if not cache_path.exists():
        return {}
    return json.loads(cache_path.read_text())


def save_cache(cache_path: Path, cache: dict) -> None:
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(json.dumps(cache, indent=2, sort_keys=True) + "\n")


def plan(tagged: list[dict], cache: dict) -> tuple[list[dict], list[dict]]:
    """Splits trials into (up_to_date, needs_generation) by comparing each
    trial's current source_hash against its cache entry, if any."""
    up_to_date = []
    needs_generation = []
    for t in tagged:
        d = t["display"]
        h = source_hash(d.get("brief_title"), d.get("brief_summary"))
        cached = cache.get(t["nct_id"])
        if cached and cached.get("source_hash") == h:
            up_to_date.append(t)
        else:
            needs_generation.append(t)
    return up_to_date, needs_generation


def generate_one(client, model: str, brief_title, brief_summary) -> dict:
    user_content = (
        f"Title: {brief_title or '(none given)'}\n\n"
        f"Description: {brief_summary or '(none given)'}"
    )
    response = client.messages.create(
        model=model,
        max_tokens=MAX_OUTPUT_TOKENS,
        system=SYSTEM_PROMPT,
        output_config={
            "effort": "low",
            "format": {"type": "json_schema", "json_schema": {"name": "trial_summary", "schema": RESPONSE_SCHEMA}},
        },
        messages=[{"role": "user", "content": user_content}],
    )
    text = next((b.text for b in response.content if b.type == "text"), "").strip()
    if not text:
        raise RuntimeError(f"empty response, stop_reason={response.stop_reason!r}")
    fields = json.loads(text)  # structured output - a parse failure is a real error, not swallowed
    if fields.get("category") not in CATEGORIES:
        raise RuntimeError(f"model returned an unrecognized category: {fields.get('category')!r}")
    return fields


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("condition")
    parser.add_argument("--tagged", default=None, help="path to the tagged JSON (default: data/tagged/<slug>.json)")
    parser.add_argument("--cache", default=None, help="path to the summary cache (default: data/ai_summaries/<slug>.json)")
    parser.add_argument(
        "--model", default="claude-opus-5-5",
        help="Defaults to claude-opus-5-5 (Anthropic's own guidance: never pick a "
             "cheaper model on the tool's own judgment). This task now involves real "
             "judgment (categorization, distinguishing feasibility from efficacy "
             "studies, deciding when 'significance' is warranted), so staying on "
             "Opus by default is more defensible here than it was for the earlier "
             "single-paragraph version - but claude-haiku-5-5 is still your call "
             "via this flag if you want to spend less.")
    parser.add_argument("--limit", type=int, default=None,
                         help="cap how many summaries to generate in this run (a safety valve for a first backfill over a large corpus)")
    parser.add_argument("--dry-run", action="store_true",
                         help="report what would be sent without calling the API, even if a key is set")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    slug = slugify(args.condition)
    tagged_path = Path(args.tagged) if args.tagged else repo_root / "data" / "tagged" / f"{slug}.json"
    cache_path = Path(args.cache) if args.cache else repo_root / "data" / "ai_summaries" / f"{slug}.json"

    if not tagged_path.exists():
        raise SystemExit(f"No tagged data at {tagged_path}. Run scripts/tag_trials.py {args.condition!r} first.")

    tagged = json.loads(tagged_path.read_text())
    cache = load_cache(cache_path)

    up_to_date, needs_generation = plan(tagged, cache)
    to_generate = needs_generation[:args.limit] if args.limit is not None else needs_generation
    skipped_by_limit = len(needs_generation) - len(to_generate)

    have_key = bool(os.environ.get("ANTHROPIC_API_KEY"))
    dry_run = args.dry_run or not have_key

    print(f"[plan] {len(tagged)} trials total: {len(up_to_date)} up to date (cache hit), "
          f"{len(needs_generation)} need generation (new or changed text)")
    if skipped_by_limit:
        print(f"[plan] --limit {args.limit}: generating {len(to_generate)} now, "
              f"{skipped_by_limit} left for a later run")
    if not have_key:
        print("[dry-run] ANTHROPIC_API_KEY is not set - no API calls will be made. "
              "This matches the current sandbox: run this for real on a machine that has the key.")
    elif args.dry_run:
        print("[dry-run] --dry-run passed - no API calls will be made even though a key is set.")

    if to_generate:
        print("[plan] trials that would be sent for generation:")
        for t in to_generate[:20]:
            print(f"       {t['nct_id']}: {t['display'].get('brief_title')!r}")
        if len(to_generate) > 20:
            print(f"       ... and {len(to_generate) - 20} more")

    if not dry_run:
        import anthropic  # local import: not required for the dry-run path
        client = anthropic.Anthropic()
        generated = 0
        failed = []
        for t in to_generate:
            d = t["display"]
            h = source_hash(d.get("brief_title"), d.get("brief_summary"))
            try:
                fields = generate_one(client, args.model, d.get("brief_title"), d.get("brief_summary"))
            except Exception as e:  # noqa: BLE001 - report and keep going; one bad record shouldn't kill the run
                failed.append((t["nct_id"], str(e)))
                continue
            cache[t["nct_id"]] = {
                **fields,
                "source_hash": h,
                "model": args.model,
                "generated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            }
            generated += 1
        save_cache(cache_path, cache)
        print(f"[done] generated {generated}/{len(to_generate)} summaries")
        if failed:
            print(f"[failed] {len(failed)} record(s) errored and were left for the next run:")
            for nct_id, reason in failed[:10]:
                print(f"         {nct_id}: {reason}")

    # Merge the cache into the tagged JSON, whether or not this run
    # actually called the API - every trial gets an "ai_summary" key, null
    # if nothing *valid* is cached, so web/index.html always has a
    # consistent shape to read. "Valid" means the cached source_hash still
    # matches the trial's current title+description: a stale entry (the
    # record's text changed since it was generated, and this run hasn't
    # regenerated it yet - e.g. a dry run, or one that failed) must not be
    # shown as if it describes the current text.
    FIELDS = ("category", "subcategory", "patient_title", "goal", "why_important", "significance", "model", "generated_at")
    for t in tagged:
        d = t["display"]
        h = source_hash(d.get("brief_title"), d.get("brief_summary"))
        entry = cache.get(t["nct_id"])
        t["ai_summary"] = (
            {**{k: entry[k] for k in FIELDS}, "generated": True}
            if entry and entry.get("source_hash") == h else None
        )

    tagged_path.write_text(json.dumps(tagged, indent=2) + "\n")
    with_summary = sum(1 for t in tagged if t["ai_summary"] is not None)
    print(f"[done] {tagged_path}: {with_summary}/{len(tagged)} trials now carry an ai_summary")


if __name__ == "__main__":
    main()
