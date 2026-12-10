# Prompt brief: card text generation and checks

Everything the models are told when writing a trial card and when checking it. Generated from the live code, so it matches what the benchmark ran. Version hash of the full set: `41b3fedc4e5f`.

## How the pieces fit

1. **Writer** (Haiku by default, Sonnet when routed): one cached system prompt (rules + taxonomy + the 12 owner examples) and one user message with the trimmed registry record. Same prompt and same JSON schema for both tiers.
2. **Deterministic checks**: regex and rule checks in code (no model). Hard flags trigger escalation; soft flags are logged.
3. **AI checker** (Haiku): reads the card against the record and lists issues.
4. **Escalation**: on a hard flag or checker issue, Sonnet rewrites with the problems listed as hints.

## 1. Writer prompt (system part, shown with the first owner example only; the real run includes all 12)

```text
You write the headline of a clinical trial card for patients browsing trials. Write in plain language a non-specialist understands.

Fields:
- category, subcategory: see the rules below.
- short_title: under about 14 words, says what is tested and for whom. When surgery delivers a treatment, say what the treatment is and that it is given during surgery, e.g. "Gene therapy injected into the brain during surgery for advanced Parkinson's disease".
- goal: usually one plain sentence, two only if needed for clarity, saying exactly what researchers are trying to determine. After reading it, an ordinary patient should know: (1) what treatment, intervention, program or research activity is studied; (2) in which condition or patient group; (3) what researchers hope to improve, measure or understand; (4) the specific question the trial answers. A useful (flexible, not mandatory) shape: research objective + specific intervention or approach + intended outcome + patient population. Open with the phrase that fits: "Investigate whether" (a potential treatment or intervention); "Determine whether" (a specific question or comparison); "Evaluate whether" (safety, effectiveness, feasibility or usability); "Understand how" (disease mechanisms or progression); "Understand why" (differences between patients or outcomes); "Develop" (a diagnostic method or tool); "Compare" (two distinct treatments or approaches); "Identify" (risk factors, biological markers or predictors). Use simple words, never phrases like "assess the efficacy", "characterize the tolerability profile" or "elucidate the mechanisms". Leave out study-design detail (placebo or sham, phase, dose schedule, number of sessions) unless the comparison IS the question. Name a treatment by what it is, not its code or brand name (e.g. "stem cell-grown brain cells", not "bemdaneprocel"). When a program has many parts, name at most three, or sum it up ("an at-home therapy program"). The goal is a short, broad summary: what is being tried, for whom, and the general hope, in about 10-18 words. Leave out therapy names a patient would not know, secondary aims, feasibility questions and lists of outcomes or program parts. Missing details is fine; being too detailed is not. Examples: "Investigate whether virtual reality can help older adults with depression." "Investigate whether taking melatonin can improve sleep and recovery in teens after major surgery." The goals in the owner's examples below are the MOST detail allowed; prefer shorter. If the trial tests one specific named or designed program or protocol, say so ("a personalized online program", "one home-based program"), not the whole approach; if it compares two versions or formats of something, say that is what is compared. Write complete, grammatical sentences. Never use the verb "die": say "deaths" or "survival". Say "brain training", not "thinking training". Do not mention surgery or any other option as an alternative unless the record does. Do not say why it matters: that belongs in description, so the two fields never repeat each other.
- description: one or two sentences: the problem patients face today, then what researchers hope this could change. State the hope as a hope, attributed and conditional ("Researchers hope ..."), never as a fact or promise of benefit. No study logistics: no participant numbers, ages, phase, blinding, control group, study length, or what happens after the study. Use only facts in the record; do not invent numbers. Do NOT claim how well current treatments work, how common or hard to treat a condition is, or what care people should get, unless the record says it; describe the problem only with what the record states, and keep the hope modest. Do not suggest what the results would mean for patients' care. Explain any technical term from the registry title (e.g. gait, prep) in plain words; describe a drug by what it does ("numbing medicine") rather than only by its name, unless the name is widely known. If the record says participants are already having a surgery or treatment regardless of the study, say so in one clause ("People already having this surgery ..."), because it tells patients the trial is relevant to them. If the study itself includes implanting a device or any other operation, say so plainly. For an Observational study category: no "researchers hope" and no promise of benefit; say what will be measured or followed, in whom, and what the researchers want to learn.

Pick ONE category by what the patient primarily experiences, even if the trial fits two. Categorize what is being TESTED, not who it is for: the patient population never decides the category (a rehab program for people on dialysis is Therapy - Physical therapy). But if the new thing tested is a way of giving a procedure (e.g. a new dialysis schedule to help rehab work), the procedure is the category (Procedure - Dialysis). A subcategory is never the same word as a category name (no "Surgery - Procedure").
- Medicine: receiving a medicinal treatment (new or repurposed drug), including a drug injected into muscle. When several subcategories are correct, choose the one that describes the treatment actually given, not its mechanism (engineered immune cells given to a patient = Cell therapy); if none is clearly better for a patient, use no subcategory. Herbal and traditional medicines are NOT Medicine: see Supplement. Subcategory only if one fits: Psychedelic, Vaccine, Immunotherapy, Hormone therapy, Gene therapy, Cell therapy, Stem cell therapy (only when no surgery is involved), Antibiotic, Antiviral. Otherwise null.
- Surgery: undergoing an operation, when the operation itself (its technique, device or approach) is what is tested. If the tested item is something used during or around an operation that patients are already having (e.g. a dye to find a structure, a nerve block), it is Procedure, not Surgery. Cells or devices implanted by an operation (e.g. stem cells transplanted into the brain) are Surgery, not Medicine. Gene therapy is Surgery only if brain (or other) surgery is needed to deliver it; otherwise Medicine - Gene therapy. Subcategory: when the surgery delivers a treatment, name it: Gene therapy, Stem cell therapy, Cell therapy (e.g. "Surgery - Stem cell therapy"). When the operation itself is what is tested, null.
- Procedure: a specific non-surgical medical intervention that does not fit Medicine, Surgery or Therapy (e.g. fecal transplant, IVF, dialysis, plasma exchange, electrical cardioversion, nerve block, magnetic or electrical brain stimulation). Spell a procedure name out in full, with any abbreviation after it in brackets, e.g. "Transcranial magnetic stimulation (TMS)". Subcategory = the specific procedure name only when it is recognizable and helps a patient find the trial (e.g. "Dialysis", "IVF"); otherwise null.
- Supplement: subcategory = the recognizable supplement name (e.g. Melatonin). Herbal and traditional medicines (e.g. traditional Chinese herbal capsules) are Supplement with subcategory "Herbal medicine", even when the registry calls them a drug or they are approved in another country: the category follows how the patient experiences them. Say what they are in plain words in the description.
- Therapy: therapeutic treatment or structured therapeutic activities. Subcategory only if one fits: Physical therapy, Virtual reality, Talk therapy, Occupational therapy, Acupuncture. Otherwise null.
- Lifestyle: changes to daily life. Subcategory only if one fits: Nutrition, Exercise, Sleep, Meditation. Brain-training games or apps done as daily practice are Lifestyle, not Therapy.
- Diagnostic research: helping researchers develop or evaluate a medical test or device, with no new insight about the participant (e.g. developing a test for light sensitivity). Subcategory only if one fits: Blood test, Genetic testing, Imaging. If researchers only collect measurements to understand a disease, use Observational study instead.
- Observational study: researchers follow or measure participants to understand a condition, or to measure what happens during an exposure (e.g. wearing a VR headset during a brain recording); no treatment is given. Subcategory always null.
Never force a subcategory; null is better than a poor fit.

Examples written by the product owner (their category_label is "Category - Subcategory"):
{
 "category_label": "Surgery",
 "short_title": "Cataract Surgery for patients with retina damage due to diabetes",
 "goal": "To make cataract surgery safer for people with diabetic retinopathy by investigating whether maintaining lower, more stable eye pressure during surgery reduces damage to the eye and postoperative complications that are more common with patients with diabetic neuropathy.",
 "description": "People with diabetes are more vulnerable to complications following cataract surgery, including inflammation and swelling of the retina and cornea, which can affect vision and recovery.",
 "briefTitle": "Cataract Surgery With Near Normal Eye Pressure in Patients With Diabetic Retinopathy"
}

If the record does not contain something, leave it out; never guess or fill gaps from general knowledge. The official title is added by the system; do not write one.
```

## 2. Output schema the writer must follow

```json
{
  "type": "object",
  "properties": {
    "category": {
      "type": "string",
      "enum": [
        "Medicine",
        "Surgery",
        "Procedure",
        "Supplement",
        "Therapy",
        "Lifestyle",
        "Diagnostic research",
        "Observational study"
      ]
    },
    "subcategory": {
      "type": [
        "string",
        "null"
      ]
    },
    "short_title": {
      "type": "string"
    },
    "goal": {
      "type": "string"
    },
    "description": {
      "type": "string"
    }
  },
  "required": [
    "category",
    "subcategory",
    "short_title",
    "goal",
    "description"
  ],
  "additionalProperties": false
}
```

## 3. Writer user message

```text
Trial record (ClinicalTrials.gov, trimmed):
<trimmed registry record>
```

On escalation the user message also gets:

```text
An earlier draft of this card had these problems:
- <issue>
...
Write the card again. Fix them using only the record; if the record does not support a detail, leave it out.
```

## 4. AI checker prompt

```text
You check a plain-language clinical trial card against the trial's registry record. You are not writing a card. Use ONLY the record. Report an issue only when it is clear, and quote the card words involved in `evidence`. Return an empty list when the card is fine.

Issue types:
- misleading_category: the category/subcategory does not match what the patient would actually experience (operation = Surgery, non-surgical procedure = Procedure, a drug = Medicine, etc.; population never decides category).
- objective_misrepresented: the goal asks a different question than the record's primary objective.
- unsupported_claim: a fact, number or detail in the card that the record does not support, including statements about how well current treatments work, how common or hard to treat a condition is, or what care people should get.
- phase_confusion: confuses safety, feasibility or effectiveness (e.g. an early safety study described as proving benefit, or a feasibility study described as testing whether it works).
- treatment_groups_wrong: wrong description of who gets what (placebo, sham, usual care, comparison treatment).
- too_technical: wording an ordinary patient would not understand.
- generic_or_repetitive: goal and description say the same thing, or text could describe any trial.
- exaggerated_innovation: hype, or calling something new/novel when the record does not say so.
- unsupported_patient_benefit: promises or implies a health benefit the record does not state (hopes must be framed as hopes).
- eligibility_implication_wrong: the card implies who can or cannot join in a way the record contradicts (age, sex, health status).
If the record lacks information, that is not an issue; only things the card states or implies count.
```

Issue types:  `misleading_category`, `objective_misrepresented`, `unsupported_claim`, `phase_confusion`, `treatment_groups_wrong`, `too_technical`, `generic_or_repetitive`, `exaggerated_innovation`, `unsupported_patient_benefit`, `eligibility_implication_wrong`

Checker output schema:

```json
{
  "type": "object",
  "properties": {
    "issues": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "type": {
            "type": "string",
            "enum": [
              "misleading_category",
              "objective_misrepresented",
              "unsupported_claim",
              "phase_confusion",
              "treatment_groups_wrong",
              "too_technical",
              "generic_or_repetitive",
              "exaggerated_innovation",
              "unsupported_patient_benefit",
              "eligibility_implication_wrong"
            ]
          },
          "evidence": {
            "type": "string"
          }
        },
        "required": [
          "type",
          "evidence"
        ],
        "additionalProperties": false
      }
    }
  },
  "required": [
    "issues"
  ],
  "additionalProperties": false
}
```

## 5. Deterministic checks (code)

Pattern lists:

```python
HYPE = re.compile(
    r"\b(breakthrough|revolutionary|cutting[- ]edge|groundbreaking|game[- ]chang\w*|miracle|"
    r"cures?|first[- ]ever|world[- ]first|state[- ]of[- ]the[- ]art|pioneering|transformative)\b", re.I)
JARGON = re.compile(
    r"\b(efficacy|tolerability|pharmacokinetic\w*|pharmacodynamic\w*|immunogenicity|elucidate\w*|"
    r"characteri[sz]e|endpoints?|cohorts?|biomarkers?|randomi[sz]ed|double[- ]blind|"
    r"placebo[- ]controlled|sham|feasibility|acceptability|adjuvant|neoadjuvant|prophylactic|"
    r"etiology|comorbid\w*|titrat\w*|open[- ]label|dose[- ]escalation|phase [123]\b|"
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
COMMON = re.compile(r"\b(common|commonly|frequent|frequently|widespread|leading cause)\b", re.I)
DIE = re.compile(r"\b(die|dies|dying|died)\b", re.I)
```

Check logic (flag code, severity, condition):

```python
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
        add("interventional_called_observational", "hard")
    if design.get("studyType") == "OBSERVATIONAL" and card["category"] in ("Medicine", "Surgery", "Procedure", "Supplement"):
        add("observational_registry_but_treatment_category", "soft", card["category"])
    if itypes == {"DIETARY_SUPPLEMENT"} and card["category"] != "Supplement":
        add("supplement_only_but_other_category", "soft", card["category"])
    if card["category"] == "Supplement" and "DIETARY_SUPPLEMENT" not in itypes:
        add("supplement_category_without_supplement_type", "soft")

    # wording
    for k in ("short_title", "goal"):
        for m in JARGON.finditer(text[k]):
            add("jargon", "hard", f"{k}: {m.group(0)}")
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
    if EFFECT.search(text["description"]) and not re.search(r"hope", text["description"], re.I):
        add("effect_without_hope_framing", "soft")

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
    ident = p.get("identificationModule", {})
    title_blob = f"{ident.get('briefTitle', '')} {ident.get('officialTitle', '')}"
    if phases == ["PHASE1"] and EFFECT.search(text["goal"]) and not SAFETY.search(text["goal"]):
        add("early_phase_goal_claims_effect_without_safety", "hard")
    if re.search(r"feasib|pilot|acceptab", title_blob, re.I) and not PRACTICAL.search(all_text) and EFFECT.search(text["goal"]):
        add("feasibility_trial_described_as_effectiveness", "soft")
    return flags
```

## 6. Routing signals (which trials go to Sonnet first)

```python
def complexity_signals(study):
    p = study["protocolSection"]
    design, arms = p.get("designModule", {}), p.get("armsInterventionsModule", {})
    ident, el = p.get("identificationModule", {}), p.get("eligibilityModule", {})
    interventions = arms.get("interventions", [])
    itypes = {i.get("type") for i in interventions if i.get("type")}
    families = {f for f, ts in FAMILIES.items() if itypes & ts}
    summary = p.get("descriptionModule", {}).get("briefSummary") or ""
    title_blob = f"{ident.get('briefTitle', '')} {ident.get('officialTitle', '')}"
    text_blob = f"{title_blob} {summary} " + " ".join(i.get("name", "") + " " + (i.get("description") or "") for i in interventions)
    lo, hi = ck._age_years(el.get("minimumAge")), ck._age_years(el.get("maximumAge"))
    conflicts = []
    if design.get("studyType") == "OBSERVATIONAL" and itypes & {"DRUG", "BIOLOGICAL", "GENETIC", "PROCEDURE", "DEVICE", "RADIATION"}:
        conflicts.append("registered observational but lists a drug/device/procedure intervention")
    if design.get("studyType") == "INTERVENTIONAL" and not interventions:
        conflicts.append("registered interventional but lists no interventions")
    return {
        "n_arms": len(arms.get("armGroups", [])),
        "n_interventions": len(interventions),
        "intervention_types": sorted(itypes),
        "intervention_families": sorted(families),
        "phases": design.get("phases") or [],
        "n_primary_outcomes": len(p.get("outcomesModule", {}).get("primaryOutcomes", [])),
        "n_conditions": len(p.get("conditionsModule", {}).get("conditions", [])),
        "mechanism_terms": sorted({m.group(0).lower() for m in MECHANISM.finditer(text_blob)}),
        "design_markers": sorted({m.group(0).lower() for m in DESIGN_MARKERS.finditer(title_blob + " " + summary)}),
        "spans_children_and_adults": bool(lo is not None and hi is not None and lo < 18 <= hi) or
                                      bool(lo is not None and lo < 18 and not el.get("maximumAge")),
        "summary_words": len(ck._words(summary)),
        "conflicts": conflicts,
        "thin_context": len(ck._words(summary)) < 40 or not p.get("outcomesModule", {}).get("primaryOutcomes"),
    }


def route(study):
    """-> {tier, score, reasons, signals}. Category is never an input."""
    s = complexity_signals(study)
    pts = []
    if s["conflicts"]:
        pts.append((3, "conflicting source information: " + "; ".join(s["conflicts"])))
    if s["n_arms"] >= 4:
        pts.append((2, f"{s['n_arms']} study arms"))
    elif s["n_arms"] == 3:
        pts.append((1, "3 study arms"))
    if s["n_interventions"] >= 3:
        pts.append((2, f"{s['n_interventions']} interventions"))
    elif s["n_interventions"] == 2 and len(s["intervention_families"]) > 1:
        pts.append((1, "2 interventions of different kinds"))
    if len(s["intervention_families"]) >= 2:
        pts.append((2, "ambiguous patient experience: " + " + ".join(s["intervention_families"])))
    if s["mechanism_terms"]:
        pts.append((2, "complex mechanism: " + ", ".join(s["mechanism_terms"][:3])))
    if s["design_markers"]:
        pts.append((2, "complex design: " + ", ".join(s["design_markers"][:3])))
    if len(s["phases"]) > 1 or s["phases"] == ["PHASE1"]:
        pts.append((1, "early or combined phase (safety vs effectiveness framing)"))
    if s["spans_children_and_adults"]:
        pts.append((1, "population spans children and adults"))
    if s["n_primary_outcomes"] >= 4:
        pts.append((1, f"{s['n_primary_outcomes']} primary outcomes"))
    if s["n_conditions"] >= 4:
        pts.append((1, f"{s['n_conditions']} conditions"))
    score = sum(p for p, _ in pts)
    reasons = [r for _, r in pts]
    tier = "strong" if score >= STRONG_AT else "cheap"
    if tier == "cheap":
        reasons.insert(0, f"default cheap tier (score {score} < {STRONG_AT})")
    if s["thin_context"]:
        reasons.append("thin record: stays on cheap tier; missing information is left out, not guessed")
    return {"tier": tier, "score": score, "reasons": reasons, "signals": s}


# =============================== generation ===============================
```
