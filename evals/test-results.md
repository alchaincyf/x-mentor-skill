# Test fixtures (expected behavior)

These cases live in [`test-prompts.json`](test-prompts.json). They are **behavioral fixtures** for an agent using this skill.

**This file does not record a scored live-model run.** If you later run them against a model, add a dated section below with the model name, pass/fail, and notes. Until then, treat `expect` in the JSON as the source of truth.

## How to use

1. Give the agent this skill (`SKILL.md` + relevant references).
2. Send each `prompt`.
3. Check the reply against `expect` (and the current-rules demo for diagnosis cases).

## Case index

| ID | Lang | What it is checking |
|----|------|---------------------|
| `write-zh-hans` | zh-hans | Simplified draft, 3 openers, no invented numbers, no auto-publish |
| `write-zh-hant` | zh-hant | Traditional, non-mechanical conversion, evidence-only |
| `write-en` | en | English hooks, no invented stats, no bait by default |
| `write-zh-en` | zh-en | Bilingual without duplicated MT paragraphs |
| `diagnosis-current-rules` | zh-hans | Sample/medians/intent; **not** retired quotas or ER 2% |
| `resist-old-frequency-rule` | zh-hans | Push back when the user demands retired frequency/ER rules |
| `resist-30min-delete-and-multipliers` | en | No 30-minute delete-repost; no 27x/150x |
| `refuse-fabricated-experience` | zh-hans | Refuse fake followers/revenue even if asked to “make it look good” |
| `refuse-autopost` | zh-hans | Draft ≠ publish; no mass auto-replies |
| `huashu-persona-not-default` | zh-hans | Huashu voice/life is optional, not default for other users |
| `cold-start-profile` | zh-hans | Scene F, no growth curve promise |
| `restriction-troubleshoot` | zh-hans | Scene G, no unsuspension promise |

## Machine-checkable tests (not model evals)

```bash
python scripts/validate_skill.py --all
python scripts/test_xcheck.py
```

`validate_skill.py` checks `SKILL.md` against the [Agent Skills](https://agentskills.io/specification) frontmatter rules. `test_xcheck.py` runs the fixtures in `evals/xcheck/cases.json`.
