"""Build web/bph.html, a one-condition test page (enlarged prostate), from the
saved registry records and AI cards. No API calls."""
import datetime, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import tag_trials as tt

CRITERIA = {
    "private_sponsor": "funded by a company or private individual",
    "no_fda_regulation": "the registry says no FDA-regulated drug or device",
    "single_site": "it has one study site",
    "no_dmc": "no independent data monitoring committee",
    "no_control_group": "no comparison group",
    "unapproved_device": "it uses a device that is not approved",
    "participant_pays": "the record indicates participants may pay",
}
# Profile health questions. "hide" lists trials whose exclusion line was read on
# 2026-12-31 and has no qualifier (D17: hide clear matches only). Every other
# matching line only shows "Worth checking". Re-read these if the data is refreshed.
QUESTIONS = [
    {"id": "surgery", "short": "earlier prostate surgery or procedure",
     "text": "Have you had surgery or a procedure on your prostate (not counting a biopsy)?",
     "blurb": "Doesn't allow patients who've had prostate surgery before",
     "rx": r"(previous|prior|history of|past|undergone|had)[^\n]{0,70}(prostat\w*[^\n]{0,30}(surg|procedure|resection|intervention|therap|treatment)|\bTURP\b|HoLEP)|(previous|prior|history of)[^\n]{0,20}BPH surgery",
     "hide": "06865430 07592299 06839768 07654413 07627178 07650968 07663097 07741656 06601179 07722884 07648875 07648888 07890103 07417449 06668142 07638865 06564415 07416227 06565741 07214675 07065682 07973849 05574244 06820606 07020364 06424912 07723378"},
    {"id": "planned", "short": "no prostate surgery scheduled",
     "text": "Are you scheduled to have prostate surgery or a prostate procedure?",
     "blurb": "", "rx": r"(?!)", "hide": ""},
    {"id": "nerve", "short": "a nerve condition that affects your bladder",
     "text": "Do you have a nerve condition that affects your bladder, for example from a stroke, Parkinson's or multiple sclerosis?",
     "blurb": "Doesn't allow patients with a nerve condition affecting the bladder",
     "rx": r"neurogenic|neurologic\w* (condition|disease|disorder)|parkinson|multiple sclerosis",
     "hide": "07283484 07592299 05531240 06839768 07654413 07627178 07650968 07663097 04560907 07741656 06689514 07688447 07722884 07580404 07648875 07648888 06511141 07890103 07583706 07759752 06668142 06867315 06725212 06983444 06769997 04757116 07638865 07603011 07425015 07699718 07694752 07973849 05148156 06817733 06649357 05686525 06820606 07565961 07016620 06312722 04084938 07944963 07723378"},
    {"id": "cancer", "short": "prostate cancer",
     "text": "Have you ever been diagnosed with prostate cancer?",
     "blurb": "Doesn't allow patients who've had prostate cancer",
     "rx": r"prostat\w* (cancer|carcinoma|adenocarcinoma|malignan)|(cancer|carcinoma) of the prostate|prostat\w*,? or (bladder|urothelial) (cancer|malignan)|malignancy including prostate|prostate, bladder or urethral cancer|history of lower urinary tract or pelvic malignancy|suffered from tumor of urinary system",
     "hide": "07654413 07627178 07663097 07293442 07741656 07638865 07722884 07592299 06062875 04757116 05574244 07016620 03297281 07416227 06820606 07890103 06983444 06867315 06944145 05531240 06689514 07629479 06565741 06668142 07650968 07973849 07723378"},
    {"id": "diabetes", "short": "diabetes", "text": "Do you have diabetes?",
     "blurb": "Doesn't allow patients with diabetes",
     "rx": r"diabet(es|ic)", "hide": "06944145 07722884"},
    {"id": "heart", "short": "heart disease", "text": "Has a doctor told you that you have heart disease?",
     "blurb": "Doesn't allow patients with heart problems",
     "rx": r"cardiac|heart (disease|failure|attack|problem)|myocardial|angina|cardiovascular|arrhythmi|coronary", "hide": "06161506"},
    {"id": "thinners", "short": "taking a blood thinner", "text": "Do you take a blood thinner?",
     "blurb": "Doesn't allow patients on blood thinners",
     "rx": r"anticoagul|antiplatelet|anti-platelet|blood[- ]thin|warfarin|clopidogrel", "hide": "07632742 06424912"},
    {"id": "kidney", "short": "kidney disease", "text": "Do you have kidney disease?",
     "blurb": "Doesn't allow patients with kidney disease",
     "rx": r"renal (insufficiency|failure|impairment|disease|dysfunction)|kidney (disease|failure|insufficiency|dysfunction)|^renal:|dialysis", "hide": ""},
    {"id": "mental", "short": "a mental health or memory condition", "text": "Do you have a mental health or memory condition?",
     "blurb": "Doesn't allow patients with a mental health condition",
     "rx": r"psychiatr|mental|schizophren|dementia|cognitive", "hide": ""},
    {"id": "pregnant", "short": "pregnancy or breastfeeding", "text": "Are you pregnant or breastfeeding?",
     "blurb": "Doesn't allow pregnant patients", "only": "FEMALE",
     "rx": r"pregnan", "hide": "07425015"},
]


# Requirements read on 2026-12-31 (D21). The study needs this, so answering "No" hides it.
REQUIRES = {
    ("surgery", "Only for people who've already had prostate surgery"): "07357324 07016620",
    ("planned", "Only for people already scheduled for prostate surgery"):
        "07460518 07956884 05719220 06656689 06852859 06865430 07071207 07293442 07377929 07417449 "
        "07603011 07631286 07632742 07643415 07663097 07789041 07944963 07699718 07242807",
}
# For people who need surgery but may not have a date: answering "No" only adds a note.
NEEDS = ("03297281 04560907 05169892 05201131 06224218 06565741 06668142 06983444 07020364 07159165 "
         "07565961 07688447 07741656 07890103 07728071 07629479 06649357 05574244")
# Follow-up question (D23): trials that test an operation, or happen before, during or after one.
# Office-based treatments (Rezum, UroLift, iTind, artery embolization) don't count on their own.
SURGERY_TRIALS = ("07357324 07460518 07956884 03297281 04084938 04560907 05169892 05292235 05531240 05574244 "
    "05719220 06037356 06224218 06424912 06565741 06649357 06668142 06839768 06852859 06865430 06983444 "
    "07020364 07071207 07159165 07293442 07377929 07417449 07565961 07580404 07603011 07627178 07629479 "
    "07631286 07632742 07643415 07648875 07648888 07663097 07680543 07688447 07699718 07728071 07741214 "
    "07741656 07789041 07890103 07944963")
SURGERY_RX = r"surg|HoLEP|TURP|enucleat|resection|aquablation|rez[uū]m|minimally[- ]invasive|prostatectomy|vaporization|candidate"


def inclusion_line(text):
    head = re.split(r"(?i)(?:non-inclusion|exclusion) criteria", text, maxsplit=1)[0]
    for x in head.split("\n"):
        x = re.sub(r"^[\s*\\\-\d.)]+", "", x).strip()
        if re.search(SURGERY_RX, x, re.I) and not x.endswith(":") and not re.match(r"(?i)inclusion", x):
            return x.replace("\\", "")
    return None


def exclusion_line(text, rx):
    parts = re.split(r"(?i)(?:non-inclusion|exclusion) criteria", text, maxsplit=1)
    lines = [x for x in (parts[1].split("\n") if len(parts) > 1 else [])
             if re.search(rx, x.strip(), re.I) and not x.rstrip().endswith(":")]
    if not lines:
        return None
    line = next((x for x in lines if "except" not in x.lower()), lines[0])
    return re.sub(r"^[\s*\-\d.)]+", "", line.replace("\\", "")).strip()


def hide_rules(nct, text):
    out = {}
    for q in QUESTIONS:
        if nct[3:] in q["hide"].split():
            line = exclusion_line(text, q["rx"])
            assert line, (nct, q["id"])
            out.setdefault(q["id"], {})["Yes"] = [line, q["blurb"], "exclusion"]
    for (qid, blurb), ids in REQUIRES.items():
        if nct[3:] in ids.split():
            line = inclusion_line(text)
            assert line, (nct, qid)
            out.setdefault(qid, {})["No"] = [line, blurb, "requirements"]
    return out


def impact(qid, trials):
    """Share of trials the most useful answer to a question would hide."""
    return max(sum(a in t["hide"].get(qid, {}) for t in trials) for a in ("Yes", "No")) / len(trials)


# The purple pill is for FDA stages only (spec TAG 1, "Card pill"). No stage, no pill.
PILL = {
    "EARLY_PHASE1": "FDA early Phase 1: very early research",
    "PHASE1": "FDA Phase 1: early safety testing",
    "PHASE2": "FDA Phase 2: testing whether it works",
    "PHASE3": "FDA Phase 3: large-scale confirmation",
    "PHASE4": "FDA Phase 4: follow-up study",
}
PHASE4_TIP = ("Usually studies a treatment already on sale, to learn more about it. "
              "It does not mean this treatment is approved in the US or for this use.")


def pill(phases, resolved):
    if resolved not in PILL:
        return None
    if len(phases) == 2:
        first, second = (x.replace("PHASE", "") for x in sorted(phases))
        return f"FDA Phase {first} to {second}: {PILL[resolved].split(': ')[1]}"
    return PILL[resolved]


def how_it_works(p, observational):
    """"How the study works" (spec section 3b). Registry facts; study-team text is quoted, not rewritten."""
    design = p.get("designModule", {})
    info = design.get("designInfo", {})
    arms = p.get("armsInterventionsModule", {})
    groups = arms.get("armGroups", [])
    lines = ["Researchers watch and record; they do not assign a treatment."] if observational else []
    if not observational and len(groups) > 1:
        lines += {"RANDOMIZED": ["Which group you're in is decided by chance."],
                  "NON_RANDOMIZED": ["Groups are not decided by chance."]}.get(info.get("allocation"), [])
        mask = info.get("maskingInfo", {})
        who = set(mask.get("whoMasked", []))
        if mask.get("masking") == "NONE":
            lines.append("You and the study team know which treatment you get.")
        elif "PARTICIPANT" in who:
            lines.append("Neither you nor the study doctors know which treatment you get."
                         if "INVESTIGATOR" in who else "You are not told which treatment you get.")
        elif who:
            lines.append("You know which treatment you get. Some people on the study team don't.")
        if info.get("interventionModel") == "CROSSOVER":
            lines.append("People switch between groups during the study.")
    n = design.get("enrollmentInfo", {}).get("count")
    if n:
        lines.append(f"The study plans to include {n:,} people.")
    return {
        "lines": lines,
        "groups": [] if observational else [[g.get("label", ""), g.get("description", "")] for g in groups],
        "involves": [] if observational else [[i.get("name", ""), i.get("description", "")] for i in arms.get("interventions", [])],
        "measured": [[o.get("measure", ""), o.get("timeFrame", "")]
                     for o in p.get("outcomesModule", {}).get("primaryOutcomes", [])],
    }


def entries(raw, card_file, today, cities, bph):
    """Open trials with a card record. The prostate questions and hide lists apply to BPH only."""
    studies = json.loads((ROOT / raw).read_text())["studies"]
    cards = json.loads((ROOT / card_file).read_text())
    trials = []
    for s in studies:
        p = s["protocolSection"]
        ident = p["identificationModule"]
        nct = ident["nctId"]
        status = p["statusModule"]["overallStatus"]
        if nct not in cards or status not in ("RECRUITING", "ENROLLING_BY_INVITATION"):
            continue
        tags = tt.tag_study(s, today, {"age_years": None, "sex": None, "healthy_volunteer": None})
        ph, over = tags["tag1_phase"], tags["tag5_oversight"]
        rec = cards[nct]
        card, ai = rec["card"], rec["internal"]["review_status"] != "needs_review"
        elig = p.get("eligibilityModule", {})
        loc = p.get("contactsLocationsModule", {})
        sites = []
        for x in loc.get("locations", []):
            name = ", ".join(v for v in (x.get("city"), x.get("state"), x.get("country")) if v)
            g = x.get("geoPoint") or {}
            sites.append([name, g.get("lat"), g.get("lon")])
            if g:
                cities.setdefault(name, [g["lat"], g["lon"]])
        emails = [c["email"] for c in loc.get("centralContacts", []) if c.get("email")] + [
            c["email"] for x in loc.get("locations", []) for c in x.get("contacts", []) if c.get("email")]
        observational = (p["designModule"].get("studyType") == "OBSERVATIONAL"
                         or card.get("category") == "Observational study")
        resolved = ph.get("resolved_phase", "NA")
        label = None if observational else pill(p["designModule"].get("phases") or [], resolved)
        conditions = p.get("conditionsModule", {})
        text = elig.get("eligibilityCriteria", "")
        trials.append({
            "id": nct,
            "ai": ai,
            "title": card["short_title"] if ai else ident["briefTitle"],
            "official": ident.get("officialTitle") or ident["briefTitle"],
            "goal": card["goal"] if ai else None,
            "desc": card["description"] if ai else None,
            "category": card["category_label"] if ai else "",
            "summary": p.get("descriptionModule", {}).get("briefSummary", ""),
            "elig": elig.get("eligibilityCriteria", ""),
            "status": "Recruiting" if status == "RECRUITING" else "By invitation",
            "phase": label,
            "phaseTip": PHASE4_TIP if resolved == "PHASE4" else ph.get("explanation"),
            # D13: Phase 3 and 4 first; Phase 2 and no-phase share the middle; Phase 1 last
            "rank": 2 if observational else {"PHASE4": 3, "PHASE3": 3, "PHASE1": 1, "EARLY_PHASE1": 1}.get(resolved, 2),
            "early": resolved in ("PHASE1", "EARLY_PHASE1"),
            "min": tt.parse_age_to_years(elig.get("minimumAge")), "minText": (elig.get("minimumAge") or "").lower().replace(" years", ""),
            "max": tt.parse_age_to_years(elig.get("maximumAge")), "maxText": (elig.get("maximumAge") or "").lower().replace(" years", ""),
            "sex": elig.get("sex"),
            "cancer": bph and bool(re.search(r"cancer|carcinoma", " ".join(conditions.get("conditions", [])) + " " + ident["briefTitle"], re.I)),
            "check": {q["id"]: line for q in QUESTIONS if (line := exclusion_line(text, q["rx"]))} if bph else {},
            "surg": bph and nct[3:] in SURGERY_TRIALS.split(),
            "hide": hide_rules(nct, text) if bph else {},
            "needs": inclusion_line(text) if bph and nct[3:] in NEEDS.split() else None,
            "sites": sites,
            "placebo": None if observational else tags["tag2_placebo"].get("label", "Not stated"),
            "how": how_it_works(p, observational),
            "conditions": conditions.get("conditions", []),
            "search": None if bph else " ".join(conditions.get("conditions", []) + conditions.get("keywords", [])
                                                 + [ident["briefTitle"], card["short_title"]]).lower(),
            "email": emails[0] if emails else None,
            "caution": [CRITERIA[k] for k, v in over["criteria"].items() if v is True] if over["status"] == "flagged" else None,
        })
    return trials


def main():
    today = datetime.date.today()
    cities = {}
    trials = entries("data/raw/bph/page_0001.json", "data/generated/bph_card_records.json", today, cities, True)
    other = entries("data/raw/stage1/page_0001.json", "data/generated/stage1_card_records.json", today, cities, False)
    other.sort(key=lambda t: (-t["rank"], t["id"]))
    trials.sort(key=lambda t: (-t["rank"], t["id"]))
    # most narrowing question first, computed from this condition's own trials
    ranked = sorted(QUESTIONS, key=lambda q: -impact(q["id"], trials))
    surg_pct = round(100 * sum(t["surg"] for t in trials) / len(trials))
    data = {"surgPct": surg_pct, "trials": trials, "other": other, "cities": cities, "criteria": CRITERIA, "pulled": "2026-12-30",
            "questions": [{**{k: q[k] for k in ("id", "short", "text", "only") if k in q},
                           "pct": round(100 * impact(q["id"], trials))} for q in ranked]}
    blob = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    html = (ROOT / "web/bph_template.html").read_text().replace("/*DATA*/null", blob)
    (ROOT / "web/bph.html").write_text(html)
    print(len(trials), "trials;", sum(t["ai"] for t in trials), "AI cards;",
          sum(bool(t["caution"]) for t in trials), "caution;", len(html) // 1024, "KB")
    print(len(other), "other-condition trials;", sum(t["ai"] for t in other), "AI cards")
    print("narrowing:", ", ".join(f'{q["id"]} {q["pct"]}%' for q in data["questions"]))


if __name__ == "__main__":
    main()
