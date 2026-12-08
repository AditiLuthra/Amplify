# Milestone 10 status

Not part of `CLAUDE.md`'s original build order. Two things the product
owner raised in the same conversation: an upload-a-report feature (parsed
fully client-side, no server transmission, no new privacy-architecture
question — see `UI_DECISIONS.md` D14's note), and AI plain-language trial
summaries, generated once per trial and cached, not regenerated per page
view. This milestone covers the second — the first remains a design
conversation, not yet built.

```bash
cd trial-finder
# Dry run (no ANTHROPIC_API_KEY): reports what would be generated, touches
# no network, still writes ai_summary: null into the tagged JSON for any
# trial with nothing valid cached.
python3 scripts/summarize_trials.py "uterine fibroids" --dry-run

# Real run (needs `pip install anthropic` and ANTHROPIC_API_KEY set
# wherever this runs - never in web/index.html):
python3 scripts/summarize_trials.py "uterine fibroids"
```

## What was built (`UI_DECISIONS.md` D14 has the full rationale)

**Hash-based cache, not a calendar refresh.** `scripts/summarize_trials.py`
hashes each trial's own `brief_title` + `brief_summary` text
(`source_hash()`); a trial is only sent to the LLM when no cache entry
exists yet (new trial) or the hash has changed (sponsor edited the text).
An unchanged trial is summarized exactly once, no matter how many times
the pipeline runs or how much time passes — strictly cheaper than any
calendar cadence, and faster to catch a real edit than a scheduled refresh
would be.

**Storage:** `data/ai_summaries/<slug>.json` is the durable cache; the
result merges into `data/tagged/<slug>.json` as a new `ai_summary` field
(`null` until a hash-valid entry exists), the same file `tag_trials.py`
already produces, so `web/index.html` has one place to read from.

**Grounding:** the prompt gets only that trial's own title+description,
explicitly told not to use outside knowledge and not to offer any opinion
on safety/effectiveness/whether to join. Output is always marked
`"generated": true` and rendered with a visible "AI" badge directly above
the existing verbatim snippet — never replacing it, per `CLAUDE.md` P4.

**Model:** defaults to `claude-opus-5-5` (no downgrade without being
asked), with the script's own help text noting that `claude-haiku-5-5` is
worth considering for this specific task given how cost-driven the whole
feature is — left as the product owner's call via `--model`, not a
default.

## Bug found by testing, fixed before shipping

The first version merged whatever was in the cache into the tagged JSON
unconditionally — including a *stale* entry (cached `source_hash` no
longer matching current text, because a dry run or failed generation
hadn't refreshed it). That would have shown an old AI summary next to text
it was never generated from. Caught by seeding a cache entry with a
deliberately wrong hash and confirming it leaked into the tagged JSON;
fixed by re-checking the hash at merge time, not just at plan time.

## Verified

- A full dry run against the real 501-record uterine fibroids corpus
  (no `ANTHROPIC_API_KEY` in this sandbox — no live call tested) correctly
  flagged all 501 as needing generation.
- A seeded cache entry with a matching hash was treated as up to date and
  its text flowed into the tagged JSON; a seeded entry with a mismatched
  hash was correctly excluded after the merge-time fix.
- Playwright: the "AI" badge and summary render on a card carrying a
  (test-seeded) `ai_summary` and don't render on any other card, with the
  verbatim snippet still present either way. Test data reverted before
  committing — both corpora's committed tagged JSON carry `ai_summary:
  null` for every trial, since no real generation has run.
