#!/usr/bin/env python3
"""For a new condition, rank possible profile questions by how many trials mention
them, so the ones that could narrow results most are reviewed first. No API calls.
A mention is not a clear rule: read the matching lines before hiding on any of them.

    python3 scripts/suggest_questions.py data/raw/bph
"""
import json, re, sys
from pathlib import Path

CONCEPTS = {
    "had surgery or a procedure": r"(prior|previous|history of)[^\\n]{0,60}(surg|procedure|resection|transplant)",
    "scheduled for surgery": r"(scheduled|planned|undergoing|candidate)[^\\n]{0,60}(surg|procedure|resection|ectomy|HoLEP|TURP)",
    "had or on a treatment": r"(prior|previous|current(ly)?|history of)[^\\n]{0,40}(therap|treatment|medication|chemo|radiation)",
    "cancer": r"cancer|carcinoma|malignan", "diabetes": r"diabet",
    "heart disease": r"cardiac|heart|myocardial", "kidney disease": r"renal|kidney",
    "liver disease": r"hepatic|liver", "blood thinner": r"anticoagul|antiplatelet|warfarin",
    "nerve condition": r"neurogenic|parkinson|multiple sclerosis|stroke",
    "mental health or memory": r"psychiatr|mental|dementia|cognitive",
    "pregnancy": r"pregnan", "infection": r"infection",
}


def main():
    studies = []
    for f in sorted(Path(sys.argv[1]).glob("page_*.json")):
        studies += json.loads(f.read_text())["studies"]
    texts = [s["protocolSection"].get("eligibilityModule", {}).get("eligibilityCriteria", "")
             for s in studies if s["protocolSection"]["statusModule"]["overallStatus"]
             in ("RECRUITING", "ENROLLING_BY_INVITATION")]
    print(f"{len(texts)} trials open to join")
    rows = sorted(((sum(bool(re.search(rx, t, re.I)) for t in texts), name) for name, rx in CONCEPTS.items()), reverse=True)
    for n, name in rows:
        print(f"{100 * n / max(len(texts), 1):4.0f}%  {name}")


if __name__ == "__main__":
    main()
