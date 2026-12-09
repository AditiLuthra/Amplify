#!/usr/bin/env python3
"""
Benchmark: write the same cards with BOTH tiers (no routing, no escalation) so a person can
compare them, and measure how well the routing rule and the checks would have behaved.

    python3 scripts/benchmark_cards.py --sample 40        # fetch a diverse pool, then run
    python3 scripts/benchmark_cards.py                    # rerun on the saved pool

Writes data/benchmark/pool.json (the studies) and reports/benchmark_cheap_vs_strong.md
(side-by-side cards, flags, routing decision, and a verdict line to fill in per trial).
Excludes cancer trials, non-card statuses, and the 12 owner examples (those are few-shot).
"""
import argparse
import json
import random
import sys
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_cards as bc  # noqa: E402
import card_checks as ck  # noqa: E402
import card_pipeline as cp  # noqa: E402
import generate_card_text as g  # noqa: E402

POOL = g.ROOT / "data/benchmark/pool.json"
REPORT = g.ROOT / "reports/benchmark_cheap_vs_strong.md"
TOPICS = ["type 2 diabetes", "major depression", "asthma", "rheumatoid arthritis", "stroke", "Alzheimer disease",
          "heart failure", "migraine", "psoriasis", "COPD", "chronic kidney disease", "knee osteoarthritis", "HIV",
          "hypertension", "obstructive sleep apnea", "autism", "multiple sclerosis", "endometriosis", "glaucoma",
          "obesity", "schizophrenia", "sickle cell disease", "Crohn disease", "long COVID", "chronic low back pain",
          "epilepsy", "generalized anxiety", "osteoporosis", "hearing loss", "cystic fibrosis", "Parkinson disease",
          "atrial fibrillation", "polycystic ovary syndrome", "dry eye", "peanut allergy", "postpartum depression"]


def fetch_pool(n, seed, exclude=frozenset(), per_topic=2):
    rng = random.Random(seed)
    skip = {e["nct_id"] for e in json.loads(g.FIXTURES.read_text())["examples"]} | set(exclude)
    picked, seen = [], set()
    for t in rng.sample(TOPICS, len(TOPICS)):
        q = urllib.parse.urlencode({"query.cond": t, "filter.overallStatus": "RECRUITING|NOT_YET_RECRUITING",
                                    "pageSize": 30, "countTotal": "false"})
        with urllib.request.urlopen(f"https://clinicaltrials.gov/api/v2/studies?{q}") as r:
            studies = json.load(r)["studies"]
        rng.shuffle(studies)
        take = 0
        for s in studies:
            nct = s["protocolSection"]["identificationModule"]["nctId"]
            if nct in skip or nct in seen or bc.classify(s) != "card":
                continue
            picked.append(s); seen.add(nct); take += 1
            if take == per_topic:
                break
        if len(picked) >= n:
            break
    return picked[:n]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", type=int)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--pool", help="pool file (default data/benchmark/pool.json)")
    ap.add_argument("--exclude", nargs="*", default=[], help="pool files whose trials must not be sampled again")
    ap.add_argument("--per-topic", type=int, default=2)
    ap.add_argument("--review-only", action="store_true",
                    help="report only trials routed strong, flagged by any check, plus a 12%% random sample")
    ap.add_argument("--only-notes", help="rerun only the trials in this notes JSON (nct digits -> what the owner flagged)")
    ap.add_argument("--report", help="report file name inside reports/")
    args = ap.parse_args()
    pool_path = Path(args.pool) if args.pool else POOL
    if args.sample:
        excl = {x["protocolSection"]["identificationModule"]["nctId"]
                for f in args.exclude for x in json.loads(Path(f).read_text())["studies"]}
        pool_path.parent.mkdir(parents=True, exist_ok=True)
        pool_path.write_text(json.dumps({"seed": args.seed, "studies": fetch_pool(args.sample, args.seed, excl, args.per_topic)}))
    studies = json.loads(pool_path.read_text())["studies"]
    notes = json.loads(Path(args.only_notes).read_text()) if args.only_notes else {}
    if notes:
        studies = [x for x in studies if x["protocolSection"]["identificationModule"]["nctId"][3:] in notes]
    report = g.ROOT / "reports" / args.report if args.report else REPORT
    examples = json.loads(g.FIXTURES.read_text())["examples"]
    static = cp.static_prompt(examples)
    router = cp.Router()
    ids = [s["protocolSection"]["identificationModule"]["nctId"] for s in studies]
    by = dict(zip(ids, studies))

    reqs = [cp.gen_request(f"{n}|{t}", t, static, by[n]) for n in ids for t in ("cheap", "strong")]
    resp = router.complete_many(reqs)
    cards = {k: cp.parse_card(r["text"]) if r["text"] else None for k, r in resp.items()}
    chk = [{"id": k, "model": cp.model_for("cheap"), "system": ck.CHECKER_SYSTEM,
            "user": ck.checker_user(c, by[k.split("|")[0]]), "schema": ck.CHECKER_SCHEMA, "max_tokens": 1500}
           for k, c in cards.items() if c]
    cresp = router.complete_many(chk)

    def issues(k):
        try:
            return json.loads(cresp[k]["text"])["issues"]
        except Exception:
            return None

    cost = Counter()
    for k, r in resp.items():
        cost[k.split("|")[1]] += cp.cost_usd(cp.model_for(k.split("|")[1]), r["usage"])
    cost["checks"] = sum(cp.cost_usd(cp.model_for("cheap"), r["usage"]) for r in cresp.values())

    rows, summ = [], Counter()
    for n in ids:
        d = cp.route(by[n])
        row = {"n": n, "route": d}
        for t in ("cheap", "strong"):
            c = cards[f"{n}|{t}"]
            row[t] = {"card": c, "flags": ck.deterministic_checks(c, by[n]) if c else [], "ai": issues(f"{n}|{t}") if c else None}
        rows.append(row)
        ch, st = row["cheap"], row["strong"]
        if not (ch["card"] and st["card"]):
            summ["generation failures"] += 1
            continue
        summ["same category label"] += ch["card"]["category_label"] == st["card"]["category_label"]
        summ["same top-level category"] += ch["card"]["category"] == st["card"]["category"]
        for t, x in (("cheap", ch), ("strong", st)):
            summ[f"{t}: hard flags"] += bool(ck.hard(x["flags"]))
            summ[f"{t}: AI-check issues"] += bool(x["ai"])
        clean = not ck.hard(ch["flags"]) and not ch["ai"]
        summ["Haiku card passes all checks"] += clean
        summ[f"routed {d['tier']}"] += 1
        summ[f"routed {d['tier']} and Haiku passes"] += clean

    L = ["# Benchmark: cheap tier (Haiku) vs strong tier (Sonnet)", "",
         f"{len(ids)} unseen recruiting / not-yet-recruiting non-cancer trials across {len(TOPICS)} condition searches "
         f"(seed in data/benchmark/pool.json). Same prompt and schema for both models. No routing or escalation here: "
         "both tiers write every card, then the checks run on both.", "",
         "**How to review:** for each trial read the two cards, then fill in the verdict line. "
         "You do not need to read the flags first; they are there to compare against your own judgment.", "",
         "## Summary (automatic)", "", "| Measure | Count |", "|---|---|"]
    L += [f"| {k} | {v} / {len(ids)} |" for k, v in summ.items()]
    n_gen = len(ids)
    L += ["", f"Cost for this run (list prices, no batch discount; cache-write price assumed): Haiku cards "
          f"${cost['cheap']:.3f}, Sonnet cards ${cost['strong']:.3f}, AI checks ${cost['checks']:.3f}. "
          f"Per card: Haiku ${cost['cheap'] / n_gen:.4f}, Sonnet ${cost['strong'] / n_gen:.4f}. "
          "Part of each total is the one-off cost of writing the shared prompt to the cache.", ""]
    rng = random.Random(args.seed)
    for r in rows:
        ch = r["cheap"]
        why = []
        if r["route"]["tier"] == "strong":
            why.append("routed to Sonnet")
        if ck.hard(ch["flags"]):
            why.append("Haiku hard flag")
        if ch["ai"]:
            why.append("Haiku AI-check issue")
        if ck.hard(r["strong"]["flags"]) or r["strong"]["ai"]:
            why.append("Sonnet flagged")
        r["why"] = why or (["random sample"] if rng.random() < 0.12 else [])
    json.dump([{"nct": r["n"], "route": {k: r["route"][k] for k in ("tier", "score", "reasons")},
                "review_reason": r["why"],
                **{t: {"card": r[t]["card"], "flags": r[t]["flags"], "ai": r[t]["ai"]} for t in ("cheap", "strong")}}
               for r in rows], open(pool_path.with_name(pool_path.stem + "_results.json"), "w"), indent=1, default=list)
    show = [r for r in rows if r["why"]] if args.review_only else rows
    L.insert(4, f"**This report shows {len(show)} of {len(rows)} trials**" +
             (" (those routed to Sonnet, flagged by any check, or picked at random). The rest are saved in the results file."
              if args.review_only else "."))
    for r in show:
        s = by[r["n"]]["protocolSection"]
        L += [f"## {r['n']}", ""] + ([f"**You flagged:** {notes[r['n'][3:]]}  "] if notes else []) + [f"**Registry title:** {s['identificationModule']['briefTitle']}  ",
              f"**Conditions:** {', '.join(s['conditionsModule'].get('conditions', [])[:4])}  ",
              f"**Why this is in your review:** {', '.join(r['why']) or 'all trials shown'}  ", f"**Routing decision:** {r['route']['tier']} (score {r['route']['score']}): {'; '.join(r['route']['reasons'])}", "",
              "| Field | Haiku | Sonnet |", "|---|---|---|"]
        for f in ("category_label", "short_title", "goal", "description"):
            a, b = (r[t]["card"][f] if r[t]["card"] else "FAILED" for t in ("cheap", "strong"))
            L.append(f"| {f} | {a} | {b} |".replace("\n", " "))
        for t, name in (("cheap", "Haiku"), ("strong", "Sonnet")):
            fl = ", ".join(f"{c}{'*' if v == 'hard' else ''}{(' (' + d + ')') if d else ''}" for c, v, d in r[t]["flags"]) or "none"
            ai = "check failed" if r[t]["ai"] is None else (", ".join(f"{i['type']}: {i['evidence'][:90]}" for i in r[t]["ai"]) or "none")
            L.append(f"| {name} automatic flags (* = would escalate) | {fl} | |" if t == "cheap" else f"| {name} automatic flags | | {fl} |")
            L.append(f"| {name} AI check | {ai if t == 'cheap' else ''} | {ai if t == 'strong' else ''} |")
        L += ["", "**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: ", ""]
    report.write_text("\n".join(L))
    print(f"wrote {report.relative_to(g.ROOT)}")
    for k, v in summ.items():
        print(f"  {k}: {v}")
    print({k: round(v, 4) for k, v in cost.items()})


if __name__ == "__main__":
    main()
