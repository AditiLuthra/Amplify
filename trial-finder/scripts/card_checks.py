"""
Quality checks for generated cards.

1. deterministic_checks(): free rule-based checks of a card against the registry record.
   Each flag is (code, severity, detail). "hard" flags trigger escalation; "soft" flags are
   only recorded (for monitoring and for tuning the rules from benchmark results).
2. CHECKER_SYSTEM / CHECKER_SCHEMA: prompt for an independent AI check (a separate call to
   a cheap model with a different job: compare card to record, quote evidence).

Nothing here trusts the generating model's own confidence.
"""
import json
import re

from prompt_module import g

HYPE = re.compile(
    r"\b(breakthrough|revolutionary|cutting[- ]edge|groundbreaking|game[- ]chang\w*|miracle|"
    r"cures?|first[- ]ever|world[- ]first|state[- ]of[- ]the[- ]art|pioneering|transformative)\b", re.I)
JARGON = re.compile(
    r"\b(efficacy|tolerability|pharmacokinetic\w*|pharmacodynamic\w*|immunogenicity|elucidate\w*|"
    r"characteri[sz]e|endpoints?|cohorts?|biomarkers?|randomi[sz]ed|double[- ]blind|"
    r"placebo[- ]controlled|sham|feasibility|acceptability|adjuvant|neoadjuvant|prophylactic|"
    r"etiology|comorbid\w*|titrat\w*|open[- ]label|dose[- ]escalation|"
    r"mechanism of action|subjects)\b", re.I)
PROMISE = re.compile(r"\b(will (improve|cure|help|reduce|prevent|treat)|guarantee\w*|proven to|ensures?)\b", re.I)
EFFECT = re.compile(r"\b(improv\w*|reduc\w*|treat\w*|prevent\w*|slow\w*|lower\w*|increas\w*|help\w*|cure\w*)\b", re.I)
SAFETY = re.compile(r"\b(safe\w*|tolerat\w*|dose|dosing|side effects?)\b", re.I)
PRACTICAL = re.compile(r"\b(practical\w*|feasib\w*|acceptab\w*|easy|easily|comfortabl\w*|can be used|workable)\b", re.I)
CHILD = re.compile(r"\b(children|child|kids|infants?|newborns?|neonates?|toddlers?|babies|teens?|teenagers?|adolescents?|pediatric)\b", re.I)
OLDER = re.compile(r"\b(older adults?|elderly|seniors?)\b", re.I)
ADULT = re.compile(r"\badults?\b", re.I)
WOMEN = re.compile(r"\b(women|woman|female|girls?|mothers?)\b", re.I)
MEN = re.compile(r"\b(men|man|male|boys?|fathers?)\b", re.I)

EXISTING_TX = re.compile(
    r"\b(current|existing|standard|available|usual|many|most)\b[^.]{0,40}\b(treatments?|therapies|medications?|medicines?|options|drugs)\b"
    r"[^.]{0,60}\b(do(es)? not|don't|fail\w*|limited|insufficient|not enough|few|hard|difficult|lack\w*|cannot|can't|do not work)\b", re.I)
PHASE_LABEL = re.compile(r"\bphase (?:[1-4]|i{1,3}|iv)\b", re.I)
COMFORT = re.compile(r"\b(minimally[- ]invasive|painless|pain[- ]free|gentle|gently|easy|easily|simple procedure|quick procedure|safe)\b", re.I)
FIRST_TIME = re.compile(r"\b(first time in (people|humans)|first[- ]in[- ]human|first[- ]in[- ]man)\b", re.I)
NONFEASIBLE_AIM = re.compile(r"feasib|pilot|dose[- ]finding|dose[- ]escalation|find(ing)? the (right|best|most suitable) dose", re.I)
COMMON = re.compile(r"\b(common|commonly|frequent|frequently|widespread|leading cause)\b", re.I)
DIE = re.compile(r"\b(die|dies|dying|died)\b", re.I)
ISSUE_TYPES = [
    "misleading_category", "objective_misrepresented", "unsupported_claim", "phase_confusion",
    "treatment_groups_wrong", "too_technical", "generic_or_repetitive", "exaggerated_innovation",
    "unsupported_patient_benefit", "eligibility_implication_wrong",
]
CHECKER_SCHEMA = {
    "type": "object",
    "properties": {"issues": {"type": "array", "items": {
        "type": "object",
        "properties": {"type": {"type": "string", "enum": ISSUE_TYPES}, "evidence": {"type": "string"}},
        "required": ["type", "evidence"], "additionalProperties": False}}},
    "required": ["issues"], "additionalProperties": False,
}
CHECKER_SYSTEM = """You check a plain-language clinical trial card against the trial's registry record. \
You are not writing a card. Use ONLY the record. Report an issue only when it is clear, and quote the \
card words involved in `evidence`. Return an empty list when the card is fine.

Issue types:
- misleading_category: the category/subcategory does not match what the patient would actually experience \
(operation = Surgery, non-surgical procedure = Procedure, a drug = Medicine, etc.; population never decides category).
- objective_misrepresented: the goal asks a different question than the record's primary objective.
- unsupported_claim: a fact, number or detail in the card that the record does not support, including \
statements about how well current treatments work, how common or hard to treat a condition is, or what care \
people should get.
- phase_confusion: confuses safety, feasibility or effectiveness (e.g. an early safety study described as proving benefit, \
or a feasibility study described as testing whether it works).
- treatment_groups_wrong: wrong description of who gets what (placebo, sham, usual care, comparison treatment).
- too_technical: wording an ordinary patient would not understand.
- generic_or_repetitive: goal and description say the same thing, or text could describe any trial.
- exaggerated_innovation: hype, or calling something new/novel when the record does not say so.
- unsupported_patient_benefit: promises or implies a health benefit the record does not state (hopes must be framed as hopes).
- eligibility_implication_wrong: the card implies who can or cannot join in a way the record contradicts \
(age, sex, health status).
For unsupported_claim, `evidence` must quote the card words AND quote the nearest record text you checked \
(or say which record field holds nothing on it); do not report it if you cannot do that. Wording the record \
does not contradict, and plain explanations of an intervention or condition, are not issues.
If the record lacks information, that is not an issue; only things the card states or implies count."""


def _words(s):
    return re.findall(r"[A-Za-z0-9']+", s or "")


def _age_years(s):
    m = re.match(r"\s*(\d+)\s*(year|month|week|day)", s or "", re.I)
    if not m:
        return None
    n, unit = int(m.group(1)), m.group(2).lower()
    return n / {"year": 1, "month": 12, "week": 52, "day": 365}[unit]


def source_blob(study):
    p = study["protocolSection"]
    parts = [g.trim_record(study), json.dumps(p.get("eligibilityModule", {})),
             json.dumps(p.get("armsInterventionsModule", {})), json.dumps(p.get("outcomesModule", {})),
             json.dumps(p.get("descriptionModule", {}))]
    return re.sub(r"(?<=\d),(?=\d)", "", " ".join(parts)).lower()


def deterministic_checks(card, study):
    """Return a list of (code, severity, detail)."""
    p = study["protocolSection"]
    flags = []

    def add(code, sev, detail=""):
        flags.append((code, sev, detail))

    text = {k: card.get(k) or "" for k in ("short_title", "goal", "description")}
    all_text = " ".join(text.values())

    # category structure
    if card["category"] not in g.CATEGORIES:
        add("category_not_on_list", "hard", card["category"])
    if g.off_list(card):
        add("subcategory_not_on_list", "hard", str(card["subcategory"]))
    if card["subcategory"] and card["subcategory"].strip().lower() in {c.lower() for c in g.CATEGORIES}:
        add("subcategory_repeats_category_name", "hard", card["subcategory"])
    if card["category"] == "Observational study" and card["subcategory"]:
        add("observational_has_subcategory", "hard", str(card["subcategory"]))
    design = p.get("designModule", {})
    interventions = p.get("armsInterventionsModule", {}).get("interventions", [])
    itypes = {i.get("type") for i in interventions}
    real_tx = itypes & {"DRUG", "BIOLOGICAL", "GENETIC", "PROCEDURE", "DEVICE", "RADIATION", "BEHAVIORAL", "DIETARY_SUPPLEMENT"}
    if design.get("studyType") == "INTERVENTIONAL" and card["category"] == "Observational study" and real_tx:
        add("interventional_called_observational", "soft")
    if design.get("studyType") == "OBSERVATIONAL" and card["category"] in ("Medicine", "Surgery", "Procedure", "Supplement"):
        add("observational_registry_but_treatment_category", "soft", card["category"])
    if itypes == {"DIETARY_SUPPLEMENT"} and card["category"] != "Supplement":
        add("supplement_only_but_other_category", "soft", card["category"])
    if "DEVICE" in itypes and card["category"] not in ("Device", "Surgery", "Procedure", "Diagnostic research", "Observational study", "Therapy"):
        add("device_type_but_other_category", "soft", card["category"])
    if card["category"] == "Supplement" and "DIETARY_SUPPLEMENT" not in itypes:
        add("supplement_category_without_supplement_type", "soft")

    # stray formatting (the cleaner in card_pipeline removes most of it; anything left is a defect)
    for k, v in text.items():
        if re.search(r"[{}\[\]<>*#\\]|\|\||:::|[\u200b-\u200f\u2060-\u2064\ufeff]", v) or "\n" in v.strip():
            add("stray_characters", "hard", k)
        if re.search(r"[a-z]{2}\.[A-Z][a-z]", v):
            add("missing_space_between_sentences", "hard", k)
    if card.get("cleaned_fields"):
        add("stray_characters_removed", "soft", ",".join(card["cleaned_fields"]))
    if re.search(r"\b(?:people|persons?|adults?|patients|children|teens|adolescents|individuals|women|men)\s+with\s+overweight\b", all_text, re.I):
        add("overweight_wording", "hard", "say 'people who are overweight'")

    # wording
    for k in ("short_title", "goal"):
        for m in JARGON.finditer(text[k]):
            add("jargon_in_title_or_goal", "soft", f"{k}: {m.group(0)}")   # owner ruling: soft; explain in brackets if needed
    for m in PHASE_LABEL.finditer(all_text):
        add("phase_label_in_text", "hard", m.group(0))   # the stage pill carries the phase
    blob_l = source_blob(study)
    for m in COMFORT.finditer(all_text):
        if not re.search(re.escape(m.group(0)), blob_l, re.I):
            add("comfort_word_not_in_record", "soft", m.group(0))
    for m in JARGON.finditer(text["description"]):
        add("jargon_in_description", "soft", m.group(0))
    for m in HYPE.finditer(all_text):
        add("hype_word", "hard", m.group(0))
    for m in EXISTING_TX.finditer(text["description"] + " " + text["goal"]):
        add("claims_about_existing_treatments", "hard", m.group(0)[:80])
    if COMMON.search(text["description"] + " " + text["goal"]) and not COMMON.search(source_blob(study)):
        add("claims_condition_is_common", "hard", COMMON.search(text["description"] + " " + text["goal"]).group(0))
    for m in DIE.finditer(all_text):
        add("uses_die", "hard", m.group(0))
    if re.search(r"thinking training", all_text, re.I):
        add("thinking_training_wording", "hard")
    if card["category"] == "Observational study" and re.search(r"\bhope", text["description"], re.I):
        add("observational_description_hopes", "hard")
    for m in PROMISE.finditer(all_text):
        add("promise_language", "soft", m.group(0))
    gw, dw, tw = len(_words(text["goal"])), len(_words(text["description"])), len(_words(text["short_title"]))
    if gw < 6 or gw > 35:
        add("goal_length", "hard", f"{gw} words")
    if tw < 3 or tw > 18:
        add("short_title_length", "hard", f"{tw} words")
    if dw < 15 or dw > 90:
        add("description_length", "hard", f"{dw} words")
    cw = lambda s: {w.lower() for w in _words(s) if len(w) > 3}
    a, b = cw(text["goal"]), cw(text["description"])
    if a and b and len(a & b) / len(a | b) > 0.5:
        add("goal_description_overlap", "soft", f"{len(a & b) / len(a | b):.2f}")

    # numbers must appear in the source
    blob = source_blob(study)
    for n in re.findall(r"\d[\d,\.]*", all_text):
        n = n.rstrip(".,").replace(",", "")
        if n and not re.search(rf"(?<![\d.]){re.escape(n)}(?![\d])", blob):
            add("number_not_in_source", "hard", n)

    # eligibility implications
    el = p.get("eligibilityModule", {})
    lo, hi = _age_years(el.get("minimumAge")), _age_years(el.get("maximumAge"))
    if lo is not None and lo >= 18 and CHILD.search(all_text):
        add("mentions_children_but_adults_only", "hard", CHILD.search(all_text).group(0))
    if hi is not None and hi < 40 and OLDER.search(all_text):
        add("mentions_older_adults_but_max_age_low", "hard", OLDER.search(all_text).group(0))
    if hi is not None and hi < 18 and ADULT.search(all_text):
        add("mentions_adults_but_children_only", "hard", ADULT.search(all_text).group(0))
    sex = el.get("sex")
    if sex == "MALE" and WOMEN.search(all_text):
        add("mentions_women_but_male_only", "hard")
    if sex == "FEMALE" and MEN.search(all_text):
        add("mentions_men_but_female_only", "hard")

    # safety / feasibility / effectiveness framing
    phases = design.get("phases") or []
    if FIRST_TIME.search(all_text) and "EARLY_PHASE1" not in phases and not FIRST_TIME.search(source_blob(study)):
        add("first_time_in_people_not_supported", "hard", FIRST_TIME.search(all_text).group(0))
    obj = card.get("primary_objective") or ""
    if NONFEASIBLE_AIM.search(obj) and not re.search(r"practical|feasib|pilot|dose|safe|larger study", text["goal"], re.I):
        add("goal_misses_primary_aim", "soft", obj[:80])
    if card["category"] == "Device" and "DEVICE" not in itypes:
        add("device_category_without_device_type", "soft")
    ident = p.get("identificationModule", {})
    title_blob = f"{ident.get('briefTitle', '')} {ident.get('officialTitle', '')}"
    if phases == ["PHASE1"] and EFFECT.search(text["goal"]) and not SAFETY.search(text["goal"]):
        add("early_phase_goal_claims_effect_without_safety", "hard")
    if re.search(r"feasib|pilot|acceptab", title_blob, re.I) and not PRACTICAL.search(all_text) and EFFECT.search(text["goal"]):
        add("feasibility_trial_described_as_effectiveness", "soft")
    return flags


def hard(flags):
    return [f for f in flags if f[1] == "hard"]


def checker_user(card, study):
    shown = {k: card[k] for k in ("category_label", "short_title", "goal", "description")}
    return f"Registry record:\n{g.trim_record(study)}\n\nCard to check:\n{json.dumps(shown, indent=1)}"
