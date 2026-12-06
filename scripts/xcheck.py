#!/usr/bin/env python3
"""xcheck — optional local draft checker for x-mentor-skill.

Shared length uses X-style weighted counting for ALL language modes
(zh / en / zh-en). Modes only change lint/style dictionaries.

This script never posts, never claims algorithm outcomes, and never
authorizes publish. Draft output still needs the user's explicit yes.

Usage:
  python scripts/xcheck.py draft.txt --lang zh
  python scripts/xcheck.py draft.txt --lang en
  python scripts/xcheck.py draft.txt --lang zh-en
  python scripts/xcheck.py - --lang en
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from typing import Iterable, List, Optional, Sequence, Tuple

URL_WEIGHT = 23
MAX_WEIGHTED = 280
DEFAULT_WEIGHT = 2

WEIGHT1_RANGES: Tuple[Tuple[int, int], ...] = (
    (0x0000, 0x10FF),
    (0x2000, 0x200D),
    (0x2010, 0x201F),
    (0x2032, 0x2037),
)

URL_RE = re.compile(r"(?i)\bhttps?://[^\s<>()]+|\bwww\.[^\s<>()]+")
INVISIBLE_RE = re.compile(r"[\u200b\u200c\u200d\u2060\ufeff\u00a0]")

AI_TELLS_EN = [
    (r"\bdelve\b", "delve", "try a plain verb: look into / dig into"),
    (r"\bleverage\b", "leverage", "try: use / build on"),
    (r"\bgame[- ]changer\b", "game-changer", "say what specifically changed"),
    (r"\bunlock(?:ing)?\b", "unlock", "say the concrete outcome"),
    (r"\brevolutioniz(?:e|ing)\b", "revolutionize", "name the actual change"),
    (r"\bseamless(?:ly)?\b", "seamless", "describe the concrete improvement"),
    (r"\bcutting[- ]edge\b", "cutting-edge", "name the capability"),
    (r"\bin today's (?:fast[- ]paced|digital) world\b", "in today's world", "cut the filler opener"),
    (r"\bit's not (?:just )?about\b", "it's not about", "state the claim directly"),
    (r"\bat the end of the day\b", "at the end of the day", "delete or replace with the point"),
]

AI_TELLS_ZH = [
    (r"赋能", "赋能", "改成具体动作：帮谁做成了什么"),
    (r"打造闭环", "打造闭环", "写清楚输入、动作、产出"),
    (r"降维打击", "降维打击", "改成可核对的对比"),
    (r"颠覆式", "颠覆式", "写具体变化，不写空形容词"),
    (r"深度拆解", "深度拆解", "可保留，但正文必须真有步骤"),
    (r"干货满满", "干货满满", "删掉，直接给清单或步骤"),
    (r"必看", "必看", "除非真有证据，否则删"),
    (r"沉浸式", "沉浸式", "说读者能带走什么"),
    (r"拉满", "拉满", "改成可观察的结果"),
]

BAIT_EN = [
    (r"(?i)\bthoughts\?\s*$", "Thoughts?", "ask a real question or drop the bait"),
    (r"(?i)\bagree\?\s*$", "Agree?", "state the claim; invite disagreement only if useful"),
    (r"(?i)\brt if\b", "RT if", "engagement bait"),
    (r"(?i)\bfollow for more\b", "follow for more", "show why following helps instead"),
    (r"(?i)\blike if\b", "like if", "engagement bait"),
    (r"(?i)\bcomment (?:yes|below)\b", "comment yes/below", "engagement bait"),
]

BAIT_ZH = [
    (r"觉得呢[？?]?\s*$", "觉得呢？", "改成具体问题，或删掉凑互动"),
    (r"同意的扣[1一]", "同意的扣1", "互动诱饵"),
    (r"转发送", "转发送", "互动诱饵"),
    (r"关注我.*干货", "关注我干货", "先交付价值"),
    (r"在评论区打", "在评论区打", "互动诱饵"),
    (r"求转发", "求转发", "除非互惠明确，否则删"),
]


@dataclass
class Finding:
    level: str
    code: str
    message: str


@dataclass
class Report:
    lang: str
    text: str
    weighted_length: int
    url_count: int
    findings: List[Finding] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not any(f.level == "error" for f in self.findings)


def char_weight(ch: str) -> int:
    cp = ord(ch)
    for start, end in WEIGHT1_RANGES:
        if start <= cp <= end:
            return 1
    return DEFAULT_WEIGHT


def extract_urls(text: str) -> List[Tuple[int, int, str]]:
    return [(m.start(), m.end(), m.group(0)) for m in URL_RE.finditer(text)]


def weighted_length(text: str) -> Tuple[int, int]:
    urls = extract_urls(text)
    if not urls:
        return sum(char_weight(ch) for ch in text), 0
    total = 0
    cursor = 0
    for start, end, _ in urls:
        for ch in text[cursor:start]:
            total += char_weight(ch)
        total += URL_WEIGHT
        cursor = end
    for ch in text[cursor:]:
        total += char_weight(ch)
    return total, len(urls)


def iter_patterns(patterns: Sequence[Tuple[str, str, str]], text: str) -> Iterable[Finding]:
    for pattern, label, tip in patterns:
        flags = re.IGNORECASE if "(?i)" in pattern or pattern.startswith(r"\b") or "\\b" in pattern else 0
        if re.search(pattern, text, flags=flags):
            yield Finding("warn", "style", f"[{label}] {tip}")


def check_text(text: str, lang: str) -> Report:
    lang = lang.lower().strip()
    if lang not in {"zh", "en", "zh-en"}:
        raise ValueError("lang must be zh, en, or zh-en")

    cleaned = text.replace("\ufeff", "").replace("\r\n", "\n").replace("\r", "\n").strip("\n")
    wlen, url_count = weighted_length(cleaned)
    report = Report(lang=lang, text=cleaned, weighted_length=wlen, url_count=url_count)

    if not cleaned.strip():
        report.findings.append(Finding("error", "empty", "draft is empty"))
        return report

    if wlen > MAX_WEIGHTED:
        report.findings.append(
            Finding(
                "error",
                "length",
                f"weighted length {wlen} > {MAX_WEIGHTED} (standard post limit). "
                "Use a shorter draft, a Thread, or X Article — not a growth prediction.",
            )
        )
    elif wlen > int(MAX_WEIGHTED * 0.95):
        report.findings.append(
            Finding("warn", "length", f"weighted length {wlen}/{MAX_WEIGHTED} — close to the limit")
        )
    else:
        report.findings.append(
            Finding("info", "length", f"weighted length {wlen}/{MAX_WEIGHTED}")
        )

    if url_count:
        report.findings.append(
            Finding(
                "info",
                "url",
                f"{url_count} URL(s) counted as {URL_WEIGHT} each (t.co-style). "
                "Post vs reply placement is a goal choice, not a hard rule.",
            )
        )

    if INVISIBLE_RE.search(cleaned):
        report.findings.append(
            Finding("warn", "invisible", "contains zero-width / BOM / nbsp characters")
        )

    for ch, name in [
        ("\u2014", "em dash"),
        ("\u2026", "ellipsis"),
        ("\u201c", "curly quote"),
        ("\u201d", "curly quote"),
    ]:
        if ch in cleaned:
            report.findings.append(
                Finding("info", "fingerprint", f"contains {name}; fine if intentional")
            )
            break

    tells: List[Tuple[str, str, str]] = []
    baits: List[Tuple[str, str, str]] = []
    if lang in {"en", "zh-en"}:
        tells.extend(AI_TELLS_EN)
        baits.extend(BAIT_EN)
    if lang in {"zh", "zh-en"}:
        tells.extend(AI_TELLS_ZH)
        baits.extend(BAIT_ZH)

    for finding in iter_patterns(tells, cleaned):
        report.findings.append(finding)
    for finding in iter_patterns(baits, cleaned):
        report.findings.append(finding)

    if lang == "zh-en":
        has_cjk = any("\u4e00" <= ch <= "\u9fff" for ch in cleaned)
        has_latin = any(ch.isascii() and ch.isalpha() for ch in cleaned)
        if has_cjk and not has_latin:
            report.findings.append(
                Finding("info", "mode", "zh-en mode but little Latin text — ok if intentional")
            )
        if has_latin and not has_cjk:
            report.findings.append(
                Finding("info", "mode", "zh-en mode but little CJK text — ok if intentional")
            )

    report.findings.append(
        Finding(
            "info",
            "policy",
            "xcheck is a local lint only. Passing does not mean growth, "
            "and a draft is not publish authorization.",
        )
    )
    return report


def format_report(report: Report) -> str:
    lines = [
        f"lang={report.lang}  weighted={report.weighted_length}/{MAX_WEIGHTED}  urls={report.url_count}",
        f"status={'PASS' if report.ok else 'FAIL'}",
        "",
    ]
    for f in report.findings:
        lines.append(f"[{f.level.upper():5}] {f.code}: {f.message}")
    return "\n".join(lines) + "\n"


def read_input(path: Optional[str]) -> str:
    if path is None or path == "-":
        return sys.stdin.read()
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read()


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Optional draft checker for x-mentor-skill (zh / en / zh-en)."
    )
    parser.add_argument("path", nargs="?", default="-", help="draft file, or - for stdin")
    parser.add_argument(
        "--lang",
        choices=["zh", "en", "zh-en"],
        default="zh",
        help="language mode. Length rules are shared across modes.",
    )
    parser.add_argument("--json", action="store_true", help="print JSON")
    args = parser.parse_args(argv)

    try:
        text = read_input(args.path)
        report = check_text(text, args.lang)
    except Exception as exc:  # noqa: BLE001
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(
            json.dumps(
                {
                    "lang": report.lang,
                    "weighted_length": report.weighted_length,
                    "max_weighted": MAX_WEIGHTED,
                    "url_count": report.url_count,
                    "ok": report.ok,
                    "findings": [
                        {"level": f.level, "code": f.code, "message": f.message}
                        for f in report.findings
                    ],
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        sys.stdout.write(format_report(report))

    return 0 if report.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())