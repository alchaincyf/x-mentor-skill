# Evals and fixtures

| Path | Role |
|------|------|
| [`test-prompts.json`](test-prompts.json) | 12 fixed prompts + expected agent behavior |
| [`test-results.md`](test-results.md) | How to score those prompts; no live-model run is claimed yet |
| [`xcheck/cases.json`](xcheck/cases.json) | Weighted-length and lint fixtures for xcheck |

```bash
python scripts/validate_skill.py --all
python scripts/test_xcheck.py
```
