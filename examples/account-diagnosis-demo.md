# Account diagnosis demo (current rules)

> Current-procedure example aligned with SKILL.md after the 2026-10-11 Tibo update.
> It does **not** prescribe posts/day quotas, "Thread = Nx amplifier", ER health thresholds, or best posting hours.

## User input

"I published 99 original posts over 46 days. Public views sum to ~3.61M. Aggregate engagement rate on that sample looks low. Diagnose without inventing causes."

## Mode

- language_mode: zh-hans (example; same method for zh-hant / en / zh-en)
- data source: user-provided aggregates + a content sample with post IDs
- immature posts (<24h) excluded from ranking comparisons

## Step 1 — Fix definitions before judging

| Item | Value used | Note |
|---|---|---|
| Sample | 99 original root posts | Replies / reposts / quote targets excluded |
| Window | 46 days | Report capture time with the numbers |
| Views | public view sum | May include repeats; not unique reach |
| Engagement | likes+replies+reposts+bookmarks | Do not call this ROI |
| Followers | not attributed in this sample | Cannot claim follow conversion |

No external "healthy ER = 2%" benchmark is applied — quality-analytics.md forbids borrowed thresholds without a matched cohort.

## Step 2 — Split by intent, not vibes

Classify each post by **reader purpose** using the user's labels (discovery / trust / use / conversion). Example pattern from the sample (illustrative IDs):

| Intent | n | median views | median bookmarks | Notes |
|---|---:|---:|---:|---|
| Build-in-public / shipped artifact | 18 | high | higher | Concrete result + reusable steps |
| Product release notes | 12 | medium | medium | Works when proof is attached |
| Pure opinion / mood | 40 | low | low | Fine for voice; weak as discovery default |
| Thread / Article | 0 in sample | — | — | Absence is a **gap to test**, not proof of a multiplier |

Survivor bias check: list a few low-view IDs in the same intent bucket so "what worked" is not only Top posts.

## Step 3 — Write falsifiable bottlenecks

Bottlenecks are hypotheses, not algorithm verdicts:

1. **Hypothesis A — Intent mix:** Opinion-heavy weeks coincide with lower median bookmarks.
   - Experiment: next 8 posts keep the same topic family; shift 4 toward artifact/result framing.
   - Watch: median bookmarks + meaningful replies at 24h and 72h.
2. **Hypothesis B — Promise vs delivery:** Soft openers that never pay off.
   - Experiment: rewrite openers to state result/judgment first on 4 posts only.
   - Watch: profile visits / link clicks if available; otherwise bookmarks + replies.
3. **Hypothesis C — Format gap:** No long-form in sample.
   - Experiment: **one** Article or Thread on a topic that already had a decent short-post median — not a weekly quota.
   - Watch: completion of the promised delivery, not a mythical "3–5x" claim.

Do **not** conclude "algorithm throttle" without observable evidence beyond soft performance.

## Step 4 — Sustainable plan (time budget, not streak)

Given the user's stated time budget (example: 5 hours/week):

- 3–5 drafts/week **maximum attempted**, only when real material exists; skip days rather than pad.
- One variable per week across the experiments above.
- Record 24h/72h outcomes in strategy.md; invalidate old rules explicitly when disproved.
- Optional: run python scripts/xcheck.py draft.txt --lang zh-hans (or zh-hant / en / zh-en) before human send.

## What this demo refuses to say

- "Post 3–5 times/day and ER will hit 2%+."
- "Add Threads because they are a 3–5x amplifier."
- "Delete and repost after 30 minutes."
- "A reply equals N likes."

Those are retired hard rules. See 
eferences/tibo_core_principles.md.
