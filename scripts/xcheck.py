#!/usr/bin/env python3
"""xcheck — optional local draft checker for x-mentor-skill.

Shared length uses X-style weighted counting for ALL language modes.
Modes only change lint/style dictionaries — never invent a looser
Chinese counter. CJK (Simplified and Traditional) usually weighs 2, so
a pure Chinese post fits about ~140 characters under the 280 cap. That
is the public twitter-text / X model, not a Simplified-only bug.

Modes:
  zh / zh-hans  Simplified Chinese lint (zh is an alias of zh-hans)
  zh-hant       Traditional Chinese lint (TW/HK-oriented phrases)
  en            English lint
  zh-en         English + Simplified + Traditional lint

Usage:
  python scripts/xcheck.py draft.txt --lang zh
  python scripts/xcheck.py draft.txt --lang zh-hans
  python scripts/xcheck.py draft.txt --lang zh-hant
  python scripts/xcheck.py draft.txt --lang en
  python scripts/xcheck.py draft.txt --lang zh-en
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from typing import Iterable, List, Optional, Sequence, Set, Tuple

URL_WEIGHT = 23
MAX_WEIGHTED = 280
DEFAULT_WEIGHT = 2

# twitter-text defaults (scale=100): weight-1 ranges → 1; else → 2.
WEIGHT1_RANGES: Tuple[Tuple[int, int], ...] = (
    (0x0000, 0x10FF),
    (0x2000, 0x200D),
    (0x2010, 0x201F),
    (0x2032, 0x2037),
)

URL_RE = re.compile(r"(?i)\bhttps?://[^\s<>()]+|\bwww\.[^\s<>()]+")
INVISIBLE_RE = re.compile(r"[\u200b\u200c\u200d\u2060\ufeff\u00a0]")

VALID_LANGS = ("zh", "zh-hans", "zh-hant", "en", "zh-en")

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

BAIT_EN = [
    (r"(?i)\bthoughts\?\s*$", "Thoughts?", "ask a real question or drop the bait"),
    (r"(?i)\bagree\?\s*$", "Agree?", "state the claim; invite disagreement only if useful"),
    (r"(?i)\brt if\b", "RT if", "engagement bait"),
    (r"(?i)\bfollow for more\b", "follow for more", "show why following helps instead"),
    (r"(?i)\blike if\b", "like if", "engagement bait"),
    (r"(?i)\bcomment (?:yes|below)\b", "comment yes/below", "engagement bait"),
]

# Simplified Chinese (zh-hans) — keep as native phrases, not a convert of Hant.
AI_TELLS_ZH_HANS = [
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

BAIT_ZH_HANS = [
    (r"觉得呢[？?]?\s*$", "觉得呢？", "改成具体问题，或删掉凑互动"),
    (r"同意的扣[1一]", "同意的扣1", "互动诱饵"),
    (r"转发送", "转发送", "互动诱饵"),
    (r"关注我.*干货", "关注我干货", "先交付价值"),
    (r"在评论区打", "在评论区打", "互动诱饵"),
    (r"求转发", "求转发", "除非互惠明确，否则删"),
]

# Traditional Chinese (zh-hant) — TW/HK-oriented lexicon, not mechanical conversion.
AI_TELLS_ZH_HANT = [
    (r"賦能", "賦能", "改成具體動作：幫誰做成了什麼"),
    (r"打造閉環", "打造閉環", "寫清楚輸入、動作、產出"),
    (r"降維打擊", "降維打擊", "改成可核對的對比"),
    (r"顛覆式", "顛覆式", "寫具體變化，不要空形容詞"),
    (r"深度拆解", "深度拆解", "可保留，但正文必須真有步驟"),
    (r"乾貨滿滿", "乾貨滿滿", "刪掉，直接給清單或步驟"),
    (r"幹貨滿滿", "幹貨滿滿", "刪掉，直接給清單或步驟"),
    (r"必看", "必看", "除非真有證據，否則刪"),
    (r"沉浸式", "沉浸式", "說讀者能帶走什麼"),
    (r"拉滿", "拉滿", "改成可觀察的結果"),
    (r"破圈", "破圈", "寫清楚觸及了誰、帶來什麼結果"),
]

BAIT_ZH_HANT = [
    (r"覺得呢[？?]?\s*$", "覺得呢？", "改成具體問題，或刪掉湊互動"),
    (r"真的假的[？?]?\s*$", "真的假的？", "若只是湊互動就刪；真有疑問就寫清楚問什麼"),
    (r"同意的扣[1一]", "同意的扣1", "互動誘餌"),
    (r"轉發送", "轉發送", "互動誘餌"),
    (r"關注我.*[乾幹]貨", "關注我…貨", "先交付價值"),
    (r"在留言[區区]打", "在留言區打", "互動誘餌"),
    (r"求轉發", "求轉發", "除非互惠明確，否則刪"),
    (r"大家怎麼看[？?]?\s*$", "大家怎麼看？", "改成具體問題，或刪掉湊互動"),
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


def normalize_lang(lang: str) -> str:
    lang = lang.lower().strip()
    if lang == "zh":
        return "zh-hans"
    if lang not in {"zh-hans", "zh-hant", "en", "zh-en"}:
        raise ValueError("lang must be zh, zh-hans, zh-hant, en, or zh-en")
    return lang


def char_weight(ch: str) -> int:
    cp = ord(ch)
    for start, end in WEIGHT1_RANGES:
        if start <= cp <= end:
            return 1
    return DEFAULT_WEIGHT


def extract_urls(text: str) -> List[Tuple[int, int, str]]:
    return [(m.start(), m.end(), m.group(0)) for m in URL_RE.finditer(text)]


def weighted_length(text: str) -> Tuple[int, int]:
    """Return (weighted_length, url_count). Same for Hans and Hant CJK."""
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
        flags = re.IGNORECASE if "(?i)" in pattern or "\\b" in pattern else 0
        if re.search(pattern, text, flags=flags):
            yield Finding("warn", "style", f"[{label}] {tip}")


def lint_sets(lang: str) -> Tuple[List[Tuple[str, str, str]], List[Tuple[str, str, str]]]:
    tells: List[Tuple[str, str, str]] = []
    baits: List[Tuple[str, str, str]] = []
    if lang in {"en", "zh-en"}:
        tells.extend(AI_TELLS_EN)
        baits.extend(BAIT_EN)
    if lang in {"zh-hans", "zh-en"}:
        tells.extend(AI_TELLS_ZH_HANS)
        baits.extend(BAIT_ZH_HANS)
    if lang in {"zh-hant", "zh-en"}:
        tells.extend(AI_TELLS_ZH_HANT)
        baits.extend(BAIT_ZH_HANT)
    return tells, baits


def check_text(text: str, lang: str) -> Report:
    lang = normalize_lang(lang)
    cleaned = text.replace("\ufeff", "").replace("\r\n", "\n").replace("\r", "\n").strip("\n")
    wlen, url_count = weighted_length(cleaned)
    report = Report(lang=lang, text=cleaned, weighted_length=wlen, url_count=url_count)

    if not cleaned.strip():
        report.findings.append(Finding("error", "empty", "draft is empty"))
        return report

    cjk_chars = sum(1 for ch in cleaned if "\u4e00" <= ch <= "\u9fff")
    if wlen > MAX_WEIGHTED:
        report.findings.append(
            Finding(
                "error",
                "length",
                f"weighted length {wlen} > {MAX_WEIGHTED} (standard post limit). "
                "CJK usually weighs 2 (≈140 chars), Latin weighs 1 (≈280). "
                "Use a shorter draft, Thread, or X Article — not a growth prediction.",
            )
        )
    elif wlen > int(MAX_WEIGHTED * 0.95):
        report.findings.append(
            Finding("warn", "length", f"weighted length {wlen}/{MAX_WEIGHTED} — close to the limit")
        )
    else:
        note = f"weighted length {wlen}/{MAX_WEIGHTED}"
        if cjk_chars:
            note += f" (CJK chars≈{cjk_chars}; CJK weight 2 is official, Hans=Hant)"
        report.findings.append(Finding("info", "length", note))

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

    tells, baits = lint_sets(lang)
    for finding in iter_patterns(tells, cleaned):
        report.findings.append(finding)
    for finding in iter_patterns(baits, cleaned):
        report.findings.append(finding)

    if lang == "zh-en":
        has_cjk = cjk_chars > 0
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
            "and a draft is not publish authorization. "
            "Length uses one official-style counter for all modes.",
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
        description=(
            "Optional draft checker for x-mentor-skill. "
            "Modes: zh/zh-hans, zh-hant, en, zh-en. "
            "Length is shared (CJK≈2 for both Hans and Hant; Latin≈1; URL=23; cap=280)."
        )
    )
    parser.add_argument("path", nargs="?", default="-", help="draft file, or - for stdin")
    parser.add_argument(
        "--lang",
        choices=list(VALID_LANGS),
        default="zh",
        help="language mode (zh aliases zh-hans). Length rules are shared.",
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