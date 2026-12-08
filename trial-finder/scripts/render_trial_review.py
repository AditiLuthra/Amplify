#!/usr/bin/env python3
"""
Per-trial review: everything a user would see for each trial, as markdown.

Part 1 mirrors web/index.html's renderCard() / renderExcludedCard() exactly
(same fields, same strings, same conditions) - it is what the live page
shows today. Part 2 is the eligibility (Tier B/C/D) display from
TAGGING_SPEC_v0.5.md sec. 5, which is NOT wired into the page yet; it is
rendered here so it can be reviewed before it is. Uses the same persona and
concept matching as eligibility_tier_demo.py.

If renderCard() changes, this script must change with it.

Usage:
    python3 scripts/render_trial_review.py NCT00332033 NCT00496067 ...
    python3 scripts/render_trial_review.py --all-structured   # every record in the Stage 3 cache
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from eligibility_tier_demo import answer_for_concept  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
INTERVENTION_LABELS = {
    "BEHAVIORAL": "Behavioral therapy", "DIETARY_SUPPLEMENT": "Dietary supplement",
    "DIAGNOSTIC_TEST": "Diagnostic test", "DEVICE": "Device", "DRUG": "Drug",
    "BIOLOGICAL": "Biological", "COMBINATION_PRODUCT": "Combination product",
    "PROCEDURE": "Procedure", "RADIATION": "Radiation", "GENETIC": "Genetic", "OTHER": "Other",
}
CRIT_TEXT = {
    "private_sponsor": "Run by an individual, not a company, university, hospital, or government agency",
    "no_fda_regulation": "Not regulated by the FDA",
    "single_site": "Takes place at only one location",
    "no_dmc": "No independent committee watching over participant safety",
    "no_control_group": "Everyone gets the new treatment — nothing to compare it against",
    "unapproved_device": "Uses a device that hasn't been FDA-approved",
}
SPONSOR_LABELS = {
    "INDUSTRY": "A company", "NIH": "A government agency", "FED": "A government agency",
    "OTHER_GOV": "A government agency", "NETWORK": "A research network",
    "INDIV": "An individual", "OTHER": "A university, hospital, or other organization",
}
TIPS = "[What should I look out for?]"


def yn(v):
    return "Not stated" if v is None else ("Yes" if v else "No")


def card_lines(t):
    d, out = t["display"], []
    hidden = t["tag4_status"]["excluded"] or t["tier_a_exclusion"]["excluded"]
    if hidden:
        reason = (" ".join(t["tier_a_exclusion"]["reasons"]) if t["tier_a_exclusion"]["excluded"]
                  else t["tag4_status"]["exclusion_reason"])
        out += ["**Where:** hidden from the main list, shown only in the *Excluded trials* drawer.", "",
                "> **" + (d.get("brief_title") or t["nct_id"]) + "**  ",
                "> " + reason + "  ",
                "> [This doesn't apply to me — show it anyway]", "",
                "_If restored, the user sees the full card below._", ""]
    else:
        out += ["**Where:** main list.", ""]

    cats = [INTERVENTION_LABELS.get(c, c) for c in t["tag3_intervention"].get("layer_a_categories") or []]
    cats = list(dict.fromkeys(cats))
    placebo = "Not stated" if t["tag2_placebo"]["gap"] else t["tag2_placebo"]["label"]
    out += ["> ### [" + (d.get("brief_title") or t["nct_id"]) + "](https://clinicaltrials.gov/study/" + t["nct_id"] + ")"]
    if d.get("summary_snippet"):
        out += ["> " + d["summary_snippet"]]
    out += [">", "> `" + t["tag1_phase"]["label"] + "` `" + placebo + "` `" + (" + ".join(cats) or "Not stated") + "`"]

    s = t["tag4_status"]
    if s["enrolling_by_invitation"]:
        out += [">", "> ⚠️ " + s["label"]]
    elif s["completed_with_results"]:
        out += [">", "> ⚠️ This trial has finished and posted results. See the full results on its registry page."]

    o = t["tag5_oversight"]
    if o["status"] == "flagged":
        out += [">", "> 🚩 **Worth a closer look:** this trial meets " + str(o["criteria_met_count"]) +
                " of 8 factors on our oversight checklist. Most of these are normal on their own for small "
                "academic studies — together, they're worth asking the trial team about before you decide. " + TIPS]
    elif o["status"] == "undetermined":
        out += [">", "> ⚠️ We don't have enough information yet to fully check this trial against our "
                "oversight checklist. " + TIPS]

    out += [">", "> ▸ *More about this trial* (collapsed by default; expands to:)", ">"]
    if d.get("brief_summary"):
        out += ["> " + d["brief_summary"].replace("\n", " "), ">"]
    lb = (t["tag3_intervention"].get("layer_b") or [])
    if lb and lb[0]["text"] != d.get("summary_snippet"):
        out += ["> **What's involved:** " + lb[0]["text"].replace("\n", " "), ">"]
    if o["status"] != "not_flagged":
        met = [k for k, v in o["criteria"].items() if v is True]
        if met:
            out += ["> **What we found:**"] + ["> - " + CRIT_TEXT.get(k, k) for k in met] + [">"]
        fp = o["facts_panel"]
        out += ["> **FDA-regulated:** " + yn(fp["fda_regulated"]) + " · **Safety committee:** " + yn(fp["has_dmc"]) +
                " · **Sponsor type:** " + SPONSOR_LABELS.get(fp["sponsor_class"], "Not stated") + " · **Locations:** " + str(fp["site_count"])]
    return out


def eligibility_lines(criteria):
    """Spec sec. 5 display rule (v0.6): tiers are internal; the user sees
    plain notes only. Tier shown here in small print for review only."""
    out = []
    groups = {k: [c for c in criteria if c["tier"] == k] for k in ("B", "C", "D")}
    other = [c for c in criteria if c["tier"] not in groups]
    assert not other, other
    if groups["B"]:
        out += ["*Trial is sorted lower in the list. On the card:*", ""]
    for c in groups["B"]:
        ans = answer_for_concept(c["concept"]) or "(not asked)"
        out += ["> **This trial may not be open to you.** Its exclusion criteria include:  ",
                f'> *"{c["verbatim"]}"*  ',
                f"> You told us: {ans}. If this doesn't describe your situation, this trial may still be an option.",
                "", f"<sub>[review only] B · concept: {c['concept']}</sub>", ""]
    if groups["C"]:
        out += ["*No effect on sorting. On the card:*", ""]
    for c in groups["C"]:
        out += [f'> **Worth checking:** this trial excludes *"{c["verbatim"]}"*.', "",
                f"<sub>[review only] C · concept: {c['concept']} · qualifier: {c['qualifier']} · threshold: {c['threshold']}</sub>", ""]
    if not groups["B"] and not groups["C"]:
        out += ["*Nothing on the card. No effect on sorting.*", ""]
    out += ["*Under \"More about this trial\" → full exclusion criteria (verbatim, every criterion):*", ""]
    out += [f'- {c["verbatim"]}' + (" ⚙️ " + c["concept"] if c["concept"].startswith(("stage-2", "misfiled")) else "")
            for c in criteria] + [""]
    return out


def main(argv):
    tagged = {t["nct_id"]: t for t in json.loads((ROOT / "data/tagged/uterine_fibroids.json").read_text())}
    cache = json.loads((ROOT / "data/llm_cache/eligibility_structuring.json").read_text())["records"]
    ids = list(cache) if argv == ["--all-structured"] else argv
    out = []
    for i, nct in enumerate(ids, 1):
        t = tagged[nct]
        out += ["---", "", f"## {i}. {nct}", "", "### What the page shows today", ""] + card_lines(t) + [""]
        cost = t["tag6_cost"]["status"]
        out += [f"<sub>Computed but not displayed: burden rank {t['tag3_intervention']['burden_rank']} "
                f"(sort key only) · cost: {cost} · oversight status: {t['tag5_oversight']['status']} "
                f"({t['tag5_oversight']['criteria_met_count']} met, max possible {t['tag5_oversight']['max_possible_met']})</sub>", ""]
        out += ["### Eligibility: per spec §5 (v0.6), not on the page yet", ""]
        out += eligibility_lines(cache[nct]) if nct in cache else ["_No Stage 3 structuring for this trial._", ""]
    print("\n".join(out))


if __name__ == "__main__":
    main(sys.argv[1:])
