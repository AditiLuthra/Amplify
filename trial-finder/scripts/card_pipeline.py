"""
Card pipeline engine (model-agnostic).

Flow for each trial that gets a generated card:
  1. complexity signals (registry fields only) -> routing decision (cheap tier default, strong tier
     when clearly complex), with the reasons recorded
  2. generate with the routed tier (same prompt, same schema for every model)
  3. deterministic checks (card_checks.py)
  4. cheap-tier cards: independent AI check (separate call, compares card to record)
  5. escalate to the strong tier when a hard flag or an AI-check issue is found; the strong tier is
     given the problems (never a category objection from
     the AI check, which is only flagged: status category_disputed) and told to use only the record (omit what the record does not support)
  6. random audit sample of cheap-tier cards that passed everything
Everything about the process goes in the record's `internal` block; `public_card()` strips it.

Vendors are plugged in through PROVIDERS and model_config.json; the rest of the code only asks for a
"cheap" or "strong" tier.
"""
import hashlib
import json
import os
import re
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

import card_checks as ck
from prompt_module import g

CONFIG = json.loads((Path(__file__).parent / "model_config.json").read_text())

# ---- routing thresholds: first guesses, to be tuned from the benchmark (see reports) ----
STRONG_AT = 4          # complexity score at or above this goes straight to the strong tier
AUDIT_RATE = 0.05      # share of cheap-tier cards that passed all checks but are still queued for human audit
# hard flags that mean the first draft's category itself is broken, so a rewrite may replace it
CATEGORY_FLAGS = {"category_not_on_list", "subcategory_not_on_list", "subcategory_repeats_category_name",
                  "observational_has_subcategory", "interventional_called_observational"}
CATEGORY_FIELDS = ("category", "subcategory", "category_label", "subcategory_off_list")
MECHANISM = re.compile(
    r"gene therap|cell therap|vector|\bCAR[- ]?T\b|CRISPR|antisense|siRNA|mRNA|monoclonal|bispecific|"
    r"immunotherap|stem cell|oncolytic|radioligand|nanoparticle", re.I)
DESIGN_MARKERS = re.compile(
    r"dose[- ]escalation|basket|umbrella|platform|adaptive|seamless|crossover|cross-over|sequential|"
    r"phase 1/2|phase i/ii|phase 2/3|phase ii/iii|master protocol", re.I)
FAMILIES = {"medicinal": {"DRUG", "BIOLOGICAL", "GENETIC"},
            "operative": {"PROCEDURE", "DEVICE", "RADIATION"},
            "behavioral": {"BEHAVIORAL", "DIETARY_SUPPLEMENT", "COMBINATION_PRODUCT"}}


def make_client():
    import anthropic
    ws = os.environ.get("AMPLIFY_ANTHROPIC_WORKSPACE_ID")
    return anthropic.Anthropic(api_key=g.get_key(),
                               default_headers={"anthropic-workspace-id": ws} if ws else None)


def model_for(tier):
    return CONFIG["tiers"][tier]


# =============================== providers ===============================
class AnthropicProvider:
    name = "anthropic"

    def __init__(self):
        self.client = make_client()

    def _params(self, r):
        out = {"format": {"type": "json_schema", "schema": r["schema"]}}
        effort = CONFIG["models"][r["model"]].get("effort")
        if effort:
            out["effort"] = effort
        return {"model": r["model"], "max_tokens": r.get("max_tokens", 4000),
                "system": [{"type": "text", "text": r["system"], "cache_control": {"type": "ephemeral"}}],
                "output_config": out, "messages": [{"role": "user", "content": r["user"]}]}

    @staticmethod
    def _parse(resp):
        u = resp.usage
        usage = {"input": u.input_tokens, "output": u.output_tokens,
                 "cache_read": getattr(u, "cache_read_input_tokens", 0) or 0,
                 "cache_write": getattr(u, "cache_creation_input_tokens", 0) or 0}
        if resp.stop_reason != "end_turn":
            return {"text": None, "usage": usage, "error": f"stop_reason={resp.stop_reason}"}
        return {"text": next(b.text for b in resp.content if b.type == "text"), "usage": usage, "error": None}

    def complete_many(self, reqs, batch=False, workers=8):
        """reqs: [{id, model, system, user, schema}] -> {id: {text, usage, error}}"""
        if not reqs:
            return {}
        if batch:
            return self._batch(reqs)

        def one(r):
            try:
                return r["id"], self._parse(self.client.messages.create(**self._params(r)))
            except Exception as e:
                return r["id"], {"text": None, "usage": {}, "error": f"{type(e).__name__}: {e}"}
        # first request per (model, system prompt) alone, so the shared prompt is cached before the rest run
        first, seen = [], set()
        for r in reqs:
            key = (r["model"], hashlib.md5(r["system"].encode()).hexdigest())
            if key not in seen:
                seen.add(key)
                first.append(r)
        rest = [r for r in reqs if r not in first]
        out = dict(one(r) for r in first)
        with ThreadPoolExecutor(workers) as ex:
            out.update(dict(ex.map(one, rest)))
        return out

    def _batch(self, reqs):
        b = self.client.messages.batches.create(
            requests=[{"custom_id": r["id"], "params": self._params(r)} for r in reqs])
        print(f"  batch {b.id}: {len(reqs)} requests, polling...", flush=True)
        while b.processing_status != "ended":
            time.sleep(20)
            b = self.client.messages.batches.retrieve(b.id)
        out = {}
        for res in self.client.messages.batches.results(b.id):
            if res.result.type == "succeeded":
                out[res.custom_id] = self._parse(res.result.message)
            else:
                out[res.custom_id] = {"text": None, "usage": {}, "error": res.result.type}
        return out


PROVIDERS = {"anthropic": AnthropicProvider}   # add e.g. "openai", "google" here to trial other vendors


class Router:
    """Dispatches requests to the provider each model is configured for."""

    def __init__(self):
        self._p = {}

    def complete_many(self, reqs, batch=False, workers=8):
        by_provider = {}
        for r in reqs:
            by_provider.setdefault(CONFIG["models"][r["model"]]["provider"], []).append(r)
        out = {}
        for name, rs in by_provider.items():
            if name not in self._p:
                self._p[name] = PROVIDERS[name]()
            out.update(self._p[name].complete_many(rs, batch=batch))
        return out


def cost_usd(model, usage, batch=False):
    pr = CONFIG["models"][model]["price_per_mtok"]
    c = (usage.get("input", 0) * pr["input"] + usage.get("output", 0) * pr["output"]
         + usage.get("cache_read", 0) * pr["cache_read"] + usage.get("cache_write", 0) * pr["cache_write"]) / 1e6
    return c * (CONFIG["batch_discount"] if batch else 1)


# =============================== signals + routing ===============================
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
def static_prompt(examples):
    head = g.PROMPT[: g.PROMPT.index("Trial record")]
    base = head.format(taxonomy=g.TAXONOMY, examples="\n\n".join(g.fmt_example(e) for e in examples)).rstrip()
    return base + ("\n\nIf the record does not contain something, leave it out; never guess or fill gaps from "
                   "general knowledge. The official title is added by the system; do not write one.")


def prompt_version(static):
    blob = static + json.dumps(g.SCHEMA, sort_keys=True) + ck.CHECKER_SYSTEM + str((STRONG_AT, ck.ISSUE_TYPES))
    return hashlib.sha256(blob.encode()).hexdigest()[:12]


def gen_request(rid, tier, static, study, hints=None):
    user = "Trial record (ClinicalTrials.gov, trimmed):\n" + g.trim_record(study)
    if hints:
        user += ("\n\nAn earlier draft of this card had these problems:\n- " + "\n- ".join(hints) +
                 "\nWrite the card again. Fix them using only the record; if the record does not support a "
                 "detail, leave it out.")
    return {"id": rid, "model": model_for(tier), "system": static, "user": user, "schema": g.SCHEMA}


_STRAY_TAIL = re.compile(r"(?:\s*(?:\}|\]|</?\w+/?>|\*\*Category note:\*\*[^\n]*))+\s*$")


# invisible characters (zero-width spaces and joiners, byte-order mark) and separator-style tails ("||| X", "::: x")
_INVISIBLE = re.compile("[\u200b-\u200f\u2060-\u2064\ufeff]")
_SEPARATOR_TAIL = re.compile(r"\s*(?:\|{2,}|:{3,}).*$", re.S)


def clean_text(t):
    """Remove stray formatting the model sometimes appends (a trailing } or HTML tag, a markdown note)."""
    if not isinstance(t, str):
        return t
    t = _INVISIBLE.sub("", t).rstrip()
    t = _SEPARATOR_TAIL.sub("", t)
    t = re.sub(r"\n\s*\n\s*\*\*.*$", "", t, flags=re.S)       # "\n\n**Category note:** ..." and anything after
    t = _STRAY_TAIL.sub("", t)
    return t.strip()


def parse_card(text):
    try:
        c = json.loads(text)
    except Exception:
        return None
    for k in ("short_title", "goal", "description"):
        if k in c:
            cleaned = clean_text(c[k])
            if cleaned != c[k]:
                c.setdefault("cleaned_fields", []).append(k)
            c[k] = cleaned
    c["category_label"] = g.display_label(c["category"], c["subcategory"])
    c["subcategory_off_list"] = g.off_list(c)
    return c


def registry_sources(study):
    p = study["protocolSection"]
    nct = p["identificationModule"]["nctId"]
    refs = [{"type": r.get("type"), "pmid": r.get("pmid"), "citation": r.get("citation")}
            for r in p.get("referencesModule", {}).get("references", [])]
    return {"registry_url": f"https://clinicaltrials.gov/study/{nct}",
            "fields_used": ["briefTitle", "officialTitle", "conditions", "studyType", "phases",
                            "interventions", "primaryOutcomes", "briefSummary", "eligibility"],
            "registry_listed_references": refs}


def audit_pick(nct):
    return int(hashlib.sha256(nct.encode()).hexdigest(), 16) % 10000 < AUDIT_RATE * 10000


def public_card(rec):
    """What a patient-facing page may use: no routing, cost, check or review data.
    None when there is no card to show: none was generated, or it failed a hard check (needs_review)."""
    c = rec.get("card")
    if not c or rec.get("internal", {}).get("review_status") == "needs_review":
        return None
    return {"nct_id": rec["nct_id"], "category": c["category_label"], "short_title": c["short_title"],
            "subtitle": rec["subtitle"], "goal": c["goal"], "description": c["description"],
            "generated_by_ai": True, "source_url": rec["source"]["url"]}


# =============================== the pipeline ===============================
def run_pipeline(router, items, static, version, batch=False, force_tier=None, log=print):
    """items: [(study, base_rec)] -> list of finished records (cards, or failure notes)."""
    now = lambda: datetime.now(timezone.utc).isoformat(timespec="seconds")
    state = {}
    for study, rec in items:
        n = rec["nct_id"]
        d = route(study) if force_tier is None else {"tier": force_tier, "score": None,
                                                       "reasons": [f"forced {force_tier} tier"], "signals": complexity_signals(study)}
        state[n] = {"study": study, "rec": rec, "route": d, "history": [], "costs": [], "ai_issues": [], "card": None,
                    "model": model_for(d["tier"])}

    def record_call(n, stage, model, resp, extra=None):
        c = cost_usd(model, resp["usage"], batch)
        state[n]["costs"].append({"stage": stage, "model": model, "usage": resp["usage"], "cost_usd": round(c, 6)})
        state[n]["history"].append({"stage": stage, "model": model, "at": now(), **(extra or {})})

    # 1 generate with the routed tier
    log(f"  generating {len(state)} cards ({sum(s['route']['tier'] == 'cheap' for s in state.values())} cheap, "
        f"{sum(s['route']['tier'] == 'strong' for s in state.values())} strong tier)")
    resp = router.complete_many([gen_request(n, s["route"]["tier"], static, s["study"]) for n, s in state.items()], batch)
    for n, s in state.items():
        r = resp[n]
        record_call(n, "generate", s["model"], r, {"error": r["error"]} if r["error"] else None)
        s["card"] = parse_card(r["text"]) if r["text"] else None
        s["flags"] = ck.deterministic_checks(s["card"], s["study"]) if s["card"] else []

    # 2 independent AI check of cheap-tier cards
    to_check = [n for n, s in state.items() if s["card"] and s["route"]["tier"] == "cheap"]
    log(f"  AI-checking {len(to_check)} cheap-tier cards")
    resp = router.complete_many([{"id": n, "model": model_for("cheap"), "system": ck.CHECKER_SYSTEM,
                                  "user": ck.checker_user(state[n]["card"], state[n]["study"]),
                                  "schema": ck.CHECKER_SCHEMA, "max_tokens": 1500} for n in to_check], batch)
    for n in to_check:
        r = resp[n]
        record_call(n, "ai_check", model_for("cheap"), r, {"error": r["error"]} if r["error"] else None)
        try:
            state[n]["ai_issues"] = json.loads(r["text"])["issues"] if r["text"] else None
        except Exception:
            state[n]["ai_issues"] = None   # checker failed: treated as unverified below

    # 3 escalate
    esc = []
    for n in to_check:
        s = state[n]
        hard = ck.hard(s["flags"])
        # owner ruling D19: the AI check only flags a category disagreement; it never triggers a change
        issues = [i for i in (s["ai_issues"] or []) if i["type"] != "misleading_category"]
        if hard or issues or s["ai_issues"] is None:
            hints = [f"{c}: {d}" if d else c for c, _, d in hard] + \
                    [f"{i['type']}: {i['evidence']}" for i in issues]
            if s["ai_issues"] is None:
                hints.append("independent check could not run; be especially careful to use only the record")
            esc.append((n, hints))
    log(f"  escalating {len(esc)} cards to the strong tier")
    resp = router.complete_many([gen_request(n, "strong", static, state[n]["study"], hints) for n, hints in esc], batch)
    for n, hints in esc:
        s, r = state[n], resp[n]
        first_model = s["model"]
        record_call(n, "escalate", model_for("strong"), r, {"reason": hints, "error": r["error"]} if r["error"] else {"reason": hints})
        s["first_draft"] = {"model": first_model, "card": s["card"], "flags": s["flags"], "ai_issues": s["ai_issues"]}
        new = parse_card(r["text"]) if r["text"] else None
        if new:
            broken = {c for c, _, _ in ck.hard(s["flags"])} & CATEGORY_FLAGS
            if not broken and new["category_label"] != s["card"]["category_label"]:
                s["suggested_category"] = new["category_label"]     # recorded for a human, not applied
                new.update({k: s["card"][k] for k in CATEGORY_FIELDS})
            s["card"], s["model"] = new, model_for("strong")
            s["flags"] = ck.deterministic_checks(new, s["study"])
        s["escalated"] = True

    # 4 assemble
    out = []
    for n, s in state.items():
        rec = s["rec"]
        if not s["card"]:
            out.append({**rec, "card": None, "error": "generation failed", "internal": {"history": s["history"], "costs": s["costs"]}})
            continue
        hard_left = ck.hard(s["flags"])
        if hard_left:
            status = "needs_review"
        elif s.get("suggested_category") or any(i["type"] == "misleading_category" for i in (s["ai_issues"] or [])):
            status = "category_disputed"            # a checker/stronger-model disagreement: a human should look
        elif s.get("escalated"):
            status = "escalated_passed"
        elif s["route"]["tier"] == "cheap" and audit_pick(n):
            status = "audit_pending"
        else:
            status = "auto_passed"
        total = round(sum(c["cost_usd"] for c in s["costs"]), 6)
        rec = {**rec, "card": s["card"], "generated_by_ai": True, "sources": registry_sources(s["study"]),
               "internal": {
                   "model": s["model"], "routing": {"tier": s["route"]["tier"], "score": s["route"]["score"], "reasons": s["route"]["reasons"]},
                   "complexity_signals": s["route"]["signals"],
                   "prompt_version": version,
                   "quality": {"flags": [{"code": c, "severity": v, "detail": d} for c, v, d in s["flags"]],
                               "ai_check_issues": s["ai_issues"], "ai_check_ran": s["ai_issues"] is not None or s["route"]["tier"] != "cheap"},
                   "escalated": bool(s.get("escalated")),
                   "first_draft": s.get("first_draft"),
                   "suggested_category": s.get("suggested_category"),
                   "history": s["history"], "costs": s["costs"], "cost_usd": total, "batch": batch,
                   "review_status": status, "generated_at": now()}}
        rec["prompt_version"] = version
        out.append(rec)
    return out
