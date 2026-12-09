#!/usr/bin/env python3
"""Build a smaller review report from a saved benchmark results file (no model calls).

Always included: trials routed to the strong tier, Haiku hard flags, any category difference between the models.
Sampled: --ai-sample of the trials whose only problem is an AI-check issue, --clean-sample of fully clean ones.
"""
import argparse
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate_card_text as g  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--results", default="data/benchmark/pool_round2_results.json")
ap.add_argument("--pool", default="data/benchmark/pool_round2.json")
ap.add_argument("--out", default="reports/benchmark_round2_review.md")
ap.add_argument("--ai-sample", type=int, default=10)
ap.add_argument("--clean-sample", type=int, default=6)
ap.add_argument("--seed", type=int, default=3)
a = ap.parse_args()
R = json.loads((g.ROOT / a.results).read_text())
pool = {s["protocolSection"]["identificationModule"]["nctId"]: s for s in json.loads((g.ROOT / a.pool).read_text())["studies"]}
rng = random.Random(a.seed)
hard = lambda fl: [f for f in fl if f[1] == "hard"]
must, ai_only, clean = [], [], []
for r in R:
    why = []
    if r["route"]["tier"] == "strong":
        why.append("routed to Sonnet")
    if hard(r["cheap"]["flags"]):
        why.append("Haiku hard flag")
    if r["cheap"]["card"]["category_label"] != r["strong"]["card"]["category_label"]:
        why.append("models disagree on category")
    r["why"] = why
    if why:
        must.append(r)
    elif r["cheap"]["ai"]:
        ai_only.append(r)
    else:
        clean.append(r)
ai_pick = rng.sample(ai_only, min(a.ai_sample, len(ai_only)))
clean_pick = rng.sample(clean, min(a.clean_sample, len(clean)))
for r in ai_pick:
    r["why"] = ["Haiku AI-check issue only (sampled)"]
for r in clean_pick:
    r["why"] = ["all checks clean (random sample)"]
show = [r for r in R if r in must or r in ai_pick or r in clean_pick]
L = ["# Round 2: cheap tier (Haiku) vs strong tier (Sonnet), fresh trials", "",
     f"{len(R)} fresh trials were written by both models with the new rules. This report shows {len(show)}: "
     f"{len(must)} that must be reviewed (routed to Sonnet, Haiku hard flag, or the models disagree on category), "
     f"{len(ai_pick)} of {len(ai_only)} whose only problem is an AI-check issue, and {len(clean_pick)} of {len(clean)} fully clean. "
     "All 80 are in the results file.", "",
     "For each: fill in the verdict line. Notes on where the models disagree are the most useful.", ""]
for r in show:
    s = pool[r["nct"]]["protocolSection"]
    fl = lambda t: ", ".join(f"{c}{'*' if v == 'hard' else ''}{(' (' + d + ')') if d else ''}" for c, v, d in r[t]["flags"]) or "none"
    ai = lambda t: "check failed" if r[t]["ai"] is None else (", ".join(f"{i['type']}: {i['evidence'][:90]}" for i in r[t]["ai"]) or "none")
    L += [f"## {r['nct']}", "", f"**Registry title:** {s['identificationModule']['briefTitle']}  ",
          f"**Why this is in your review:** {', '.join(r['why'])}  ",
          f"**Routing:** {r['route']['tier']} (score {r['route']['score']}): {'; '.join(r['route']['reasons'])}", "",
          "| Field | Haiku | Sonnet |", "|---|---|---|"]
    for f in ("category_label", "short_title", "goal", "description"):
        L.append(f"| {f} | {r['cheap']['card'][f]} | {r['strong']['card'][f]} |".replace("\n", " "))
    L += [f"| Automatic flags (* = would escalate) | {fl('cheap')} | {fl('strong')} |",
          f"| AI check | {ai('cheap')} | {ai('strong')} |", "",
          "**Your verdict:** [ ] Haiku is fine  [ ] Sonnet is better  [ ] both wrong  [ ] other — notes: ", ""]
(g.ROOT / a.out).write_text("\n".join(L))
print(len(show), "trials ->", a.out, "| must:", len(must), "ai-only pool:", len(ai_only), "clean pool:", len(clean))
