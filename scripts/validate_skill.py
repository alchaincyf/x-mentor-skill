#!/usr/bin/env python3
"""Validate SKILL.md frontmatter against the Agent Skills specification.

See https://agentskills.io/specification

Usage:
  python scripts/validate_skill.py
  python scripts/validate_skill.py --skill-dir .
  python scripts/validate_skill.py --json

The installed skill folder is expected to be named like the frontmatter
`name` (x-mentor-skill). A local checkout cloned into a different folder
(e.g. GitHub-x-mentor-skill) yields a warning, not a failure.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MAX_NAME = 64
MAX_DESC = 1024
MAX_COMPAT = 500
CANONICAL_DIR_NAME = "x-mentor-skill"



def split_frontmatter(text: str) -> Tuple[str, str]:
    if not text.startswith("---"):
        raise ValueError("SKILL.md must start with YAML frontmatter delimited by ---")
    rest = text[3:]
    if rest.startswith("\r\n"):
        rest = rest[2:]
    elif rest.startswith("\n"):
        rest = rest[1:]
    else:
        raise ValueError("frontmatter opening --- must be followed by a newline")
    closer = re.search(r"\n---\s*\n", rest)
    if not closer:
        raise ValueError("SKILL.md frontmatter is not closed by a second --- line")
    return rest[: closer.start()], rest[closer.end() :]


def parse_simple_yaml(fm: str) -> Dict[str, Any]:
    """Minimal YAML subset sufficient for this skill's frontmatter.

    Supports: scalars, quoted strings, and one-level `metadata:` string maps.
    Not a general YAML parser.
    """
    data: Dict[str, Any] = {}
    current_map: Optional[str] = None
    for raw in fm.splitlines():
        if not raw.strip() or raw.strip().startswith("#"):
            continue
        if raw.startswith("  ") and current_map:
            line = raw.strip()
            if ":" not in line:
                raise ValueError(f"invalid nested line: {raw!r}")
            k, v = line.split(":", 1)
            data[current_map][k.strip()] = _unquote(v.strip())
            continue
        current_map = None
        if ":" not in raw:
            raise ValueError(f"invalid frontmatter line: {raw!r}")
        key, val = raw.split(":", 1)
        key = key.strip()
        val = val.strip()
        if val == "":
            data[key] = {}
            current_map = key
        else:
            data[key] = _unquote(val)
    return data


def _unquote(val: str) -> str:
    if len(val) >= 2 and val[0] == val[-1] and val[0] in (chr(34), chr(39)):
        return val[1:-1]
    return val

def validate(skill_dir: Path) -> Dict[str, Any]:
    errors: List[str] = []
    warnings: List[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return {
            "ok": False,
            "errors": [f"missing SKILL.md in {skill_dir}"],
            "warnings": [],
            "fields": {},
        }

    text = skill_md.read_text(encoding="utf-8-sig")
    try:
        fm_text, body = split_frontmatter(text)
        fields = parse_simple_yaml(fm_text)
    except ValueError as exc:
        return {"ok": False, "errors": [str(exc)], "warnings": [], "fields": {}}

    name = fields.get("name")
    desc = fields.get("description")

    if not name or not isinstance(name, str):
        errors.append("required field `name` is missing or not a string")
    else:
        if len(name) < 1 or len(name) > MAX_NAME:
            errors.append(f"`name` length {len(name)} not in 1–{MAX_NAME}")
        if not NAME_RE.fullmatch(name):
            errors.append(
                "`name` must be lowercase letters, numbers, and single hyphens "
                "(no leading, trailing, or consecutive hyphens)"
            )

    if not desc or not isinstance(desc, str):
        errors.append("required field `description` is missing or not a string")
    else:
        if len(desc) < 1 or len(desc) > MAX_DESC:
            errors.append(f"`description` length {len(desc)} not in 1–{MAX_DESC}")

    if "license" in fields:
        if not isinstance(fields["license"], str) or not fields["license"].strip():
            errors.append("`license` must be a non-empty string if present")

    if "compatibility" in fields:
        compat = fields["compatibility"]
        if not isinstance(compat, str) or not compat.strip():
            errors.append("`compatibility` must be a non-empty string if present")
        elif len(compat) > MAX_COMPAT:
            errors.append(f"`compatibility` length {len(compat)} exceeds {MAX_COMPAT}")

    if "metadata" in fields:
        meta = fields["metadata"]
        if not isinstance(meta, dict):
            errors.append("`metadata` must be a string-to-string map")
        else:
            for k, v in meta.items():
                if not isinstance(k, str) or not isinstance(v, str):
                    errors.append(f"`metadata.{k}` must be a string")
                    break
            version = meta.get("version")
            if version is not None and not re.fullmatch(r"\d+\.\d+\.\d+", version):
                warnings.append(
                    f"metadata.version {version!r} is not in x.y.z form (not required by the spec)"
                )

    if "allowed-tools" in fields and not isinstance(fields["allowed-tools"], str):
        errors.append("`allowed-tools` must be a space-separated string if present")

    parent = skill_dir.resolve().name
    if name and isinstance(name, str) and parent != name:
        msg = (
            f"frontmatter `name` is {name!r} but the parent directory is {parent!r}. "
            "The Agent Skills spec requires them to match in the installed skill folder "
            f"(expected `{CANONICAL_DIR_NAME}`)."
        )
        if parent != CANONICAL_DIR_NAME and name == CANONICAL_DIR_NAME:
            warnings.append(msg + " This looks like a local checkout path, so it is a warning only.")
        else:
            errors.append(msg)

    line_count = text.count("\n") + (0 if text.endswith("\n") else 1)
    if line_count > 500:
        warnings.append(
            f"SKILL.md has {line_count} lines; the spec recommends keeping it under 500 lines"
        )

    if not body.strip():
        errors.append("SKILL.md body after frontmatter is empty")

    return {
        "ok": not errors,
        "errors": errors,
        "warnings": warnings,
        "fields": {
            "name": name,
            "description_length": len(desc) if isinstance(desc, str) else None,
            "license": fields.get("license"),
            "has_compatibility": "compatibility" in fields,
            "metadata": fields.get("metadata"),
            "parent_directory": parent,
            "line_count": line_count,
        },
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Validate SKILL.md frontmatter (Agent Skills spec).")
    parser.add_argument(
        "--skill-dir",
        default=".",
        help="directory that contains SKILL.md (default: current directory)",
    )
    parser.add_argument("--json", action="store_true", help="print JSON")
    args = parser.parse_args(argv)

    result = validate(Path(args.skill_dir))
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        fields = result["fields"]
        if fields:
            print(
                "name={name}  parent={parent_directory}  "
                "desc_len={description_length}  lines={line_count}".format(**{**{"name": None, "parent_directory": None, "description_length": None, "line_count": None}, **fields})
            )
            if fields.get("license"):
                print(f"license={fields['license']}")
        for w in result["warnings"]:
            print(f"WARN  {w}")
        for e in result["errors"]:
            print(f"ERROR {e}")
        print("status=PASS" if result["ok"] else "status=FAIL")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
