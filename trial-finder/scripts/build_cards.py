#!/usr/bin/env python3
"""
Card pipeline: decide what each trial gets, write plain-language cards, cache them.

Per trial (UI_DECISIONS D7-D10):
  - cancer trial            -> no generated card; registry text + NCI link
  - status not in CARD_STATUSES (completed, terminated, withdrawn, unknown)
                            -> no generated card; registry text + "coming soon"
  - everything else         -> generated card (category, short title, goal, description)
Model routing: observational and supplement-only trials -> Haiku, rest -> Sonnet.
Cards are cached one file per trial in data/cards/<NCT>.json (git-ignored), and are
regenerated only when the prompt version or the registry's last-update date changes.
The shared prompt (rules + the 12 owner examples) is sent as a cached system block.

Usage:
    python3 scripts/build_cards.py --input data/raw/uterine_fibroids --dry-run
    python3 scripts/build_cards.py --input data/raw/uterine_fibroids --limit 20
    python3 scripts/build_cards.py --nct NCT06844214 NCT06093477
    python3 scripts/build_cards.py --input data/raw/uterine_fibroids --batch   # bulk, half price

Env: AMPLIFY_ANTHROPIC_API_KEY (or ANTHROPIC_API_KEY), AMPLIFY_ANTHROPIC_WORKSPACE_ID.
"""
import argparse
import hashlib
import json
import os
import re
import sys
import time
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate_card_text as g  # noqa: E402  (rules, schema, taxonomy, trim_record)

ROOT = g.ROOT
CARDS = ROOT / "data/cards"
HAIKU, SONNET = "claude-haiku-5-5", "claude-sonnet-5-5"
CARD_STATUSES = {"RECRUITING", "NOT_YET_RECRUITING", "ACTIVE_NOT_RECRUITING", "ENROLLING_BY_INVITATION"}
NCI_URL = "https://www.cancer.gov/about-cancer/treatment/clinical-trials/search"  # verify before launch
CANCER_RE = re.compile(
    r"cancer|carcinoma|malignan|leuk(a)?emia|lymphoma|sarcoma|melanoma|myeloma|glioma|"
    r"glioblastoma|blastoma|mesothelioma|metasta|oncolog", re.I)


def make_client():
    import anthropic
    ws = os.environ.get("AMPLIFY_ANTHROPIC_WORKSPACE_ID")
    return anthropic.Anthropic(api_key=g.get_key(),
                               default_headers={"anthropic-workspace-id": ws} if ws else None)


def is_cancer(study):
    p, d = study["protocolSection"], study.get("derivedSection", {}).get("conditionBrowseModule", {})
    text = " ".join(p.get("conditionsModule", {}).get("conditions", [])
                    + [m.get("term", "") for m in d.get("meshes", []) + d.get("ancestors", [])])
    return bool(CANCER_RE.search(text))


def pick_model(study):
    """Straightforward kinds go to Haiku. Uses registry fields, never the model's own category."""
    p = study["protocolSection"]
    if p.get("designModule", {}).get("studyType") == "OBSERVATIONAL":
        return HAIKU
    types = {i.get("type") for i in p.get("armsInterventionsModule", {}).get("interventions", [])}
    if types == {"DIETARY_SUPPLEMENT"}:
        return HAIKU
    return SONNET


def classify(study):
    p = study["protocolSection"]
    status = p["statusModule"]["overallStatus"]
    if is_cancer(study):
        return "cancer"
    return "card" if status in CARD_STATUSES else "coming_soon"


def static_prompt(examples):
    head = g.PROMPT[: g.PROMPT.index("Trial record")]
    return head.format(taxonomy=g.TAXONOMY, examples="\n\n".join(g.fmt_example(e) for e in examples)).rstrip()


def prompt_version(static):
    return hashlib.sha256((static + json.dumps(g.SCHEMA, sort_keys=True)).encode()).hexdigest()[:12]


def request_params(model, static, study):
    out = {"format": {"type": "json_schema", "schema": g.SCHEMA}}
    if model != HAIKU:
        out["effort"] = "low"
    return {
        "model": model,
        "max_tokens": 4000,
        "system": [{"type": "text", "text": static, "cache_control": {"type": "ephemeral"}}],
        "output_config": out,
        "messages": [{"role": "user", "content": "Trial record (ClinicalTrials.gov, trimmed):\n" + g.trim_record(study)}],
    }


def parse_response(resp):
    if resp.stop_reason != "end_turn":
        return None, None
    gen = json.loads(next(b.text for b in resp.content if b.type == "text"))
    gen["category_label"] = g.display_label(gen["category"], gen["subcategory"])
    gen["subcategory_off_list"] = g.off_list(gen)
    u = resp.usage
    usage = {"input": u.input_tokens, "output": u.output_tokens,
             "cache_read": getattr(u, "cache_read_input_tokens", 0) or 0,
             "cache_write": getattr(u, "cache_creation_input_tokens", 0) or 0}
    return gen, usage


def base_record(study, group, version):
    p = study["protocolSection"]
    ident = p["identificationModule"]
    rec = {
        "nct_id": ident["nctId"],
        "group": group,
        "status": p["statusModule"]["overallStatus"],
        "source_last_update": p["statusModule"].get("lastUpdatePostDateStruct", {}).get("date"),
        "subtitle": ident.get("officialTitle") or ident["briefTitle"],
        # CLAUDE.md: keep the verbatim source next to any generated text.
        "source": {
            "brief_title": ident["briefTitle"],
            "official_title": ident.get("officialTitle"),
            "brief_summary": p.get("descriptionModule", {}).get("briefSummary"),
            "url": f"https://clinicaltrials.gov/study/{ident['nctId']}",
        },
        "prompt_version": version,
        "built_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    if group == "cancer":
        rec["note"] = "Registry text shown; link to NCI trial search (OncoKB if mutation known)."
        rec["nci_url"] = NCI_URL
    elif group == "coming_soon":
        rec["note"] = "Registry text shown; plain-language summary coming soon."
    return rec


def is_fresh(path, study, version):
    if not path.exists():
        return False
    old = json.loads(path.read_text())
    cur = study["protocolSection"]["statusModule"].get("lastUpdatePostDateStruct", {}).get("date")
    return old.get("prompt_version") == version and old.get("source_last_update") == cur \
        and old.get("status") == study["protocolSection"]["statusModule"]["overallStatus"]


def load_studies(args):
    if args.nct:
        out = []
        for n in args.nct:
            with urllib.request.urlopen(f"https://clinicaltrials.gov/api/v2/studies/{n}") as r:
                out.append(json.load(r))
        return out
    paths = []
    for inp in args.input:
        pth = Path(inp)
        paths += sorted(pth.glob("page_*.json")) if pth.is_dir() else [pth]
    return [s for f in paths for s in json.loads(f.read_text())["studies"]]


def save(rec):
    CARDS.mkdir(parents=True, exist_ok=True)
    (CARDS / f"{rec['nct_id']}.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False))


def run_sync(client, todo, static, version, workers):
    def one(item):
        study, rec, model = item
        try:
            gen, usage = parse_response(client.messages.create(**request_params(model, static, study)))
        except Exception as e:  # network / API error: leave uncached so a rerun retries it
            return rec["nct_id"], f"error: {e}"
        if gen is None:
            return rec["nct_id"], "failed (refusal or cut-off)"
        rec.update(model=model, card=gen, generated_by_ai=True, usage=usage)
        save(rec)
        return rec["nct_id"], "ok"
    # Send one request per model first so the shared prompt is in the cache
    # before the parallel ones start (otherwise every parallel call writes it).
    first, seen = [], set()
    for item in todo:
        if item[2] not in seen:
            seen.add(item[2])
            first.append(item)
    rest = [i for i in todo if i not in first]
    results = [one(i) for i in first]
    with ThreadPoolExecutor(workers) as ex:
        results += list(ex.map(one, rest))
    return results


def run_batch(client, todo, static, version):
    by_id = {rec["nct_id"]: (study, rec, model) for study, rec, model in todo}
    batch = client.messages.batches.create(requests=[
        {"custom_id": n, "params": request_params(model, static, study)} for n, (study, rec, model) in by_id.items()])
    print(f"batch {batch.id} submitted ({len(by_id)} requests); polling...")
    while batch.processing_status != "ended":
        time.sleep(20)
        batch = client.messages.batches.retrieve(batch.id)
    results = []
    for r in client.messages.batches.results(batch.id):
        study, rec, model = by_id[r.custom_id]
        if r.result.type != "succeeded":
            results.append((r.custom_id, r.result.type))
            continue
        gen, usage = parse_response(r.result.message)
        if gen is None:
            results.append((r.custom_id, "failed (refusal or cut-off)"))
            continue
        rec.update(model=model, card=gen, generated_by_ai=True, usage=usage, via="batch")
        save(rec)
        results.append((r.custom_id, "ok"))
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", nargs="+", default=[str(ROOT / "data/raw/uterine_fibroids")])
    ap.add_argument("--nct", nargs="+", help="fetch these trials from ClinicalTrials.gov instead of --input")
    ap.add_argument("--limit", type=int, help="stop after this many trials needing a generated card")
    ap.add_argument("--batch", action="store_true", help="Batch API (cheaper, slower); for bulk runs")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--force", action="store_true", help="regenerate even if cached")
    ap.add_argument("--dry-run", action="store_true", help="show counts and routing, call nothing")
    args = ap.parse_args()

    examples = json.loads(g.FIXTURES.read_text())["examples"]
    static = static_prompt(examples)
    version = prompt_version(static)
    studies = load_studies(args)

    counts, todo = Counter(), []
    for s in studies:
        group = classify(s)
        rec = base_record(s, group, version)
        path = CARDS / f"{rec['nct_id']}.json"
        if group != "card":
            counts[group] += 1
            if not args.dry_run:
                save(rec)
            continue
        model = pick_model(s)
        counts[f"card:{'haiku' if model == HAIKU else 'sonnet'}"] += 1
        if not args.force and is_fresh(path, s, version):
            counts["already cached"] += 1
            continue
        if args.limit is None or len(todo) < args.limit:
            todo.append((s, rec, model))
    print(f"{len(studies)} trials, prompt version {version}")
    for k, v in sorted(counts.items()):
        print(f"  {k}: {v}")
    print(f"  to generate now: {len(todo)}")
    if args.dry_run or not todo:
        return
    if not g.get_key():
        raise SystemExit("Needs AMPLIFY_ANTHROPIC_API_KEY or ANTHROPIC_API_KEY.")
    client = make_client()
    results = run_batch(client, todo, static, version) if args.batch else run_sync(client, todo, static, version, args.workers)
    print(Counter(r for _, r in results))
    for n, r in results:
        if r != "ok":
            print(f"  {n}: {r}")
    tot = Counter()
    for n, r in results:
        if r == "ok":
            for k, v in json.loads((CARDS / f"{n}.json").read_text())["usage"].items():
                tot[k] += v
    print("tokens:", dict(tot))


if __name__ == "__main__":
    main()
