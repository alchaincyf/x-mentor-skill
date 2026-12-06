# Changelog

All notable local/document changes to this skill are listed here. Prefer this file and the README「本次更新」section over an empty GitHub Releases page.

## 1.1.1 — 2026-12-06

- Add first-class Traditional Chinese mode `zh-hant` (TW/HK-oriented lint lexicon).
- Keep `zh` as compatibility alias for `zh-hans`.
- `zh-en` now lints English + Simplified + Traditional phrase lists.
- Weighting audit: Hans and Hant CJK both weigh 2 under the shared twitter-text-style counter (e.g. 你好→4, 繁體你好→8, 干货满满→8 = 乾貨滿滿→8). Pure Chinese ≈140 chars under the 280 cap — official capacity, not a Simplified under-count. Counter not loosened.

## 1.1.0 — 2026-12-06

- Unify frontmatter `name` to `x-mentor-skill` (matches directory / Agent Skills spec).
- Add `license: MIT` and `compatibility` notes.
- First-class language modes: `zh` / `en` / `zh-en` with **one shared** X-style weighted length counter.
- Add optional `scripts/xcheck.py` (`--lang zh|en|zh-en`).
- Add desensitized templates under `assets/templates/`.
- Add scenes F (profile + cold start) and G (publicly verifiable restriction troubleshooting).
- Add reply / mentions workflow (human send only; no unverified multipliers).
- Rewrite `examples/account-diagnosis-demo.md` to current rules.
- Mark `references/research/*` with DEPRECATED banners.
- Version-check copy points to README / CHANGELOG; skips non-git installs.
- Stop tracking `.DS_Store`; note that `assets/hero.gif` is illustrative only.

## 1.0.0 — 2026-10-13

- Initial tagged baseline with Tibo core principles and evidence-based account analysis.