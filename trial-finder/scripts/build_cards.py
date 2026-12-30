#!/usr/bin/env python3
"""
Card builder: decide what each trial gets, run the pipeline, cache the results.

Per trial (UI_DECISIONS D7-D10):
  - cancer trial            -> no generated card; registry text + NCI link
  - status not in CARD_STATUSES (completed, terminated, withdrawn, unknown)
                            -> no generated card; registry text + "coming soon"
  - everything else         -> generated card via card_pipeline (route, generate, check, escalate)
All exclusions are applied BEFORE any model is called. Cards are cached one file per trial in
data/cards/<NCT>.json (git-ignored); a trial is regenerated only when the prompt/rules version or the
registry's last-update date or status changes. Patient-facing fields are `card`, `subtitle`, `source`;
everything under `internal` is for monitoring only (see card_pipeline.public_card).

Usage:
    python3 scripts/build_cards.py --input data/raw/uterine_fibroids --dry-run
    python3 scripts/build_cards.py --input data/raw/uterine_fibroids --limit 20
    python3 scripts/build_cards.py --nct NCT06844214 NCT06093477
    python3 scripts/build_cards.py --input data/raw/... --batch     # bulk, half price (NOT until the
                                                                   # benchmark and thresholds are approved)
Env: AMPLIFY_ANTHROPIC_API_KEY (or ANTHROPIC_API_KEY), AMPLIFY_ANTHROPIC_WORKSPACE_ID.
"""
import argparse
import json
import re
import sys
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import card_pipeline as cp  # noqa: E402
import generate_card_text as g  # noqa: E402

ROOT = g.ROOT
CARDS = ROOT / "data/cards"
CARD_STATUSES = {"RECRUITING", "NOT_YET_RECRUITING", "ACTIVE_NOT_RECRUITING", "ENROLLING_BY_INVITATION"}
NCI_URL = "https://www.cancer.gov/about-cancer/treatment/clinical-trials/search"  # verify before launch
CANCER_RE = re.compile(
    r"cancer|carcinoma|malignan|leuk(a)?emia|lymphoma|sarcoma|melanoma|myeloma|glioma|"
    r"glioblastoma|blastoma|mesothelioma|metasta|oncolog", re.I)


def is_cancer(study):
    p, d = study["protocolSection"], study.get("derivedSection", {}).get("conditionBrowseModule", {})
    # owner ruling: cancer only when cancer is the PRIMARY condition (first listed condition or first MeSH term),
    # not a secondary condition or an ancestor term
    conds = p.get("conditionsModule", {}).get("conditions", [])[:1]
    meshes = [m.get("term", "") for m in d.get("meshes", [])[:1]]
    text = " ".join(conds + meshes)
    return bool(CANCER_RE.search(text))


def classify(study):
    if is_cancer(study):
        return "cancer"
    return "card" if study["protocolSection"]["statusModule"]["overallStatus"] in CARD_STATUSES else "coming_soon"


def base_record(study, group, version):
    p = study["protocolSection"]
    ident = p["identificationModule"]
    rec = {
        "nct_id": ident["nctId"],
        "group": group,
        "status": p["statusModule"]["overallStatus"],
        "source_last_update": p["statusModule"].get("lastUpdatePostDateStruct", {}).get("date"),
        # official title is copied programmatically, never written by a model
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
    st = study["protocolSection"]["statusModule"]
    return (old.get("prompt_version") == version and old.get("card") is not None
            and old.get("source_last_update") == st.get("lastUpdatePostDateStruct", {}).get("date")
            and old.get("status") == st["overallStatus"])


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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", nargs="+", default=[str(ROOT / "data/raw/uterine_fibroids")])
    ap.add_argument("--nct", nargs="+", help="fetch these trials from ClinicalTrials.gov instead of --input")
    ap.add_argument("--limit", type=int, help="stop after this many trials needing a generated card")
    ap.add_argument("--batch", action="store_true", help="Batch API (half price, slower); for bulk runs")
    ap.add_argument("--force", action="store_true", help="regenerate even if cached")
    ap.add_argument("--dry-run", action="store_true", help="show counts and routing, call nothing")
    args = ap.parse_args()

    examples = json.loads(g.FIXTURES.read_text())["examples"]
    static = cp.static_prompt(examples)
    version = cp.prompt_version(static)
    studies = load_studies(args)

    counts, todo = Counter(), []
    for s in studies:
        group = classify(s)
        rec = base_record(s, group, version)
        if group != "card":
            counts[group] += 1
            if not args.dry_run:
                save(rec)
            continue
        tier = cp.route(s)["tier"]
        counts[f"card:{tier}"] += 1
        if not args.force and is_fresh(CARDS / f"{rec['nct_id']}.json", s, version):
            counts["already cached"] += 1
            continue
        if args.limit is None or len(todo) < args.limit:
            todo.append((s, rec))
    print(f"{len(studies)} trials, prompt version {version}")
    for k, v in sorted(counts.items()):
        print(f"  {k}: {v}")
    print(f"  to generate now: {len(todo)}")
    if args.dry_run or not todo:
        return
    if not g.get_key():
        raise SystemExit("Needs AMPLIFY_ANTHROPIC_API_KEY or ANTHROPIC_API_KEY.")
    done = cp.run_pipeline(cp.Router(), todo, static, version, batch=args.batch)
    stat, cost = Counter(), 0.0
    for rec in done:
        if rec.get("card"):
            save(rec)
            stat[rec["internal"]["review_status"]] += 1
            cost += rec["internal"]["cost_usd"]
        else:
            stat["failed"] += 1
    print("results:", dict(stat), f"| cost ${cost:.4f} for {len(done)} cards (${cost / max(len(done), 1):.4f}/card)")


if __name__ == "__main__":
    main()
