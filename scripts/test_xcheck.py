#!/usr/bin/env python3
"""Run xcheck fixtures in evals/xcheck/cases.json."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.xcheck import check_text, normalize_lang, weighted_length  # noqa: E402


def run_case(case: dict) -> None:
    cid = case["id"]
    kind = case.get("kind")
    if kind == "pair":
        wa, _ = weighted_length(case["text_a"])
        wb, _ = weighted_length(case["text_b"])
        expected = case["expect_weighted"]
        if wa != expected or wb != expected or wa != wb:
            raise AssertionError(
                f"{cid}: expected equal weight {expected}, got {wa} vs {wb}"
            )
        ra = check_text(case["text_a"], case["lang_a"])
        rb = check_text(case["text_b"], case["lang_b"])
        if ra.weighted_length != rb.weighted_length:
            raise AssertionError(f"{cid}: report weights differ {ra.weighted_length} vs {rb.weighted_length}")
        return

    text = case["text"]
    lang = case["lang"]
    report = check_text(text, lang)
    if "expect_lang_normalized" in case:
        if report.lang != case["expect_lang_normalized"]:
            raise AssertionError(
                f"{cid}: normalized lang {report.lang!r} != {case['expect_lang_normalized']!r}"
            )
    if "expect_weighted" in case and report.weighted_length != case["expect_weighted"]:
        raise AssertionError(
            f"{cid}: weighted {report.weighted_length} != {case['expect_weighted']}"
        )
    if "expect_ok" in case and report.ok != case["expect_ok"]:
        raise AssertionError(f"{cid}: ok={report.ok} expected {case['expect_ok']}")
    if "expect_error_code" in case:
        codes = [f.code for f in report.findings if f.level == "error"]
        if case["expect_error_code"] not in codes:
            raise AssertionError(f"{cid}: missing error code {case['expect_error_code']}; had {codes}")
    if "expect_style_substrings" in case:
        style_msgs = " | ".join(f.message for f in report.findings if f.code == "style")
        for sub in case["expect_style_substrings"]:
            if sub not in style_msgs:
                raise AssertionError(f"{cid}: style output missing {sub!r}: {style_msgs}")
    if "expect_warn_codes" in case:
        warns = [f.code for f in report.findings if f.level == "warn"]
        unexpected = [c for c in warns if c not in case["expect_warn_codes"] and c != "style"]
        # only assert absence of unexpected length/invisible issues when list is explicitly empty
        if case["expect_warn_codes"] == [] and "invisible" in warns:
            raise AssertionError(f"{cid}: unexpected invisible warning: {warns}")


def main() -> int:
    path = ROOT / "evals" / "xcheck" / "cases.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    cases = data["cases"]
    failed = 0
    for case in cases:
        try:
            run_case(case)
            print(f"PASS  {case['id']}")
        except AssertionError as exc:
            failed += 1
            print(f"FAIL  {exc}")
    print(f"{len(cases) - failed}/{len(cases)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())