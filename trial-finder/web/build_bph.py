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
# Owner to confirm: the two follow-up questions, picked from common exclusion topics.
QUESTIONS = [
    {"id": "surgery", "short": "earlier prostate surgery or procedure",
     "text": "Have you had surgery or a procedure on your prostate before?",
     "rx": r"(previous|prior|history of|past)[^\n]{0,60}(prostat\w*[^\n]{0,30}(surg|procedure|resection|intervention)|\bTURP\b|HoLEP)"},
    {"id": "nerve", "short": "a condition that affects bladder nerves",
     "text": "Has a doctor told you a condition affects your bladder nerves, such as a stroke, Parkinson's or multiple sclerosis?",
     "rx": r"neurogenic|parkinson|multiple sclerosis|\bstroke\b|spinal cord"},
]


def exclusion_line(text, rx):
    parts = re.split(r"(?i)exclusion criteria", text, maxsplit=1)
    for line in (parts[1].split("\n") if len(parts) > 1 else []):
        if re.search(rx, line, re.I):
            return re.sub(r"^[\s*\-\d.)]+", "", line.replace("\\", "")).strip()
    return None


def main():
    studies = json.loads((ROOT / "data/raw/bph/page_0001.json").read_text())["studies"]
    cards = json.loads((ROOT / "data/generated/bph_card_records.json").read_text())
    today = datetime.date.today()
    trials, cities = [], {}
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
        emails = [c["email"] for c in loc.get("centralContacts", []) if c.get("email")]
        observational = p["designModule"].get("studyType") == "OBSERVATIONAL"
        resolved = ph.get("resolved_phase", "NA")
        label = "Observational" if observational else ph.get("label", "Phase not listed").split(" — ")[0]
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
            "phaseTip": "Researchers watch and record; they do not assign a treatment." if observational
                        else ph.get("explanation", "The registry does not list a phase."),
            "rank": {"PHASE4": 4, "PHASE3": 3, "PHASE2": 2, "PHASE1": 1, "EARLY_PHASE1": 1}.get(resolved, 0),
            "early": resolved in ("PHASE1", "EARLY_PHASE1"),
            "min": tt.parse_age_to_years(elig.get("minimumAge")), "minText": (elig.get("minimumAge") or "").lower().replace(" years", ""),
            "max": tt.parse_age_to_years(elig.get("maximumAge")), "maxText": (elig.get("maximumAge") or "").lower().replace(" years", ""),
            "sex": elig.get("sex"),
            "cancer": bool(re.search(r"cancer|carcinoma", " ".join(p.get("conditionsModule", {}).get("conditions", [])) + " " + ident["briefTitle"], re.I)),
            "check": {q["id"]: line for q in QUESTIONS if (line := exclusion_line(elig.get("eligibilityCriteria", ""), q["rx"]))},
            "sites": sites,
            "email": emails[0] if emails else None,
            "caution": [CRITERIA[k] for k, v in over["criteria"].items() if v is True] if over["status"] == "flagged" else None,
        })
    trials.sort(key=lambda t: (-t["rank"], t["id"]))
    data = {"trials": trials, "cities": cities, "criteria": CRITERIA, "pulled": "2026-12-30",
            "questions": [{k: q[k] for k in ("id", "short", "text")} for q in QUESTIONS]}
    blob = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    html = (ROOT / "web/bph_template.html").read_text().replace("/*DATA*/null", blob)
    (ROOT / "web/bph.html").write_text(html)
    print(len(trials), "trials;", sum(t["ai"] for t in trials), "AI cards;",
          sum(bool(t["caution"]) for t in trials), "caution;", sum(t["cancer"] for t in trials), "cancer;",
          {q["id"]: sum(q["id"] in t["check"] for t in trials) for q in QUESTIONS}, len(html) // 1024, "KB")


if __name__ == "__main__":
    main()
