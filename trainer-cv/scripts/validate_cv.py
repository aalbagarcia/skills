#!/usr/bin/env python3
"""Validate a trainer CV data file.

Usage:
    python validate_cv.py trainer.yml [--schema trainer.schema.json] [--forbid forbidden.txt]

Structure is checked against the JSON Schema (assets/trainer.schema.json by
default). On top of that, this script reports what a schema cannot express:

- warnings for missing translations, empty text and leftover TODO markers
- errors for forbidden terms (never-disclose names), one per line in --forbid

Exit code 1 if there are errors. Requires: pip install pyyaml jsonschema
"""
import argparse
import json
import pathlib
import re
import sys

try:
    import yaml
    from jsonschema import Draft202012Validator
except ImportError as e:
    sys.exit(f"Missing dependency ({e.name}). Run: pip install pyyaml jsonschema")

LANG_RE = re.compile(r"^[a-z]{2}$")
DEFAULT_SCHEMA = pathlib.Path(__file__).resolve().parent.parent / "assets" / "trainer.schema.json"


def is_localised(node):
    return (isinstance(node, dict) and bool(node)
            and all(isinstance(k, str) and LANG_RE.match(k) for k in node))


def content_warnings(data, languages):
    warnings = []
    missing = {lang: 0 for lang in languages}

    def walk(node, path):
        if is_localised(node):
            for lang in languages:
                if lang not in node:
                    missing[lang] += 1
            for lang, text in node.items():
                if isinstance(text, str) and not text.strip():
                    warnings.append(f"{path}.{lang}: empty text")
                elif isinstance(text, str) and "TODO" in text:
                    warnings.append(f"{path}.{lang}: contains TODO")
        elif isinstance(node, dict):
            for k, v in node.items():
                p = f"{path}.{k}" if path else str(k)
                if isinstance(v, str) and "TODO" in v:
                    warnings.append(f"{p}: contains TODO")
                walk(v, p)
        elif isinstance(node, list):
            for i, v in enumerate(node):
                walk(v, f"{path}[{i}]")

    walk(data, "")
    for lang, n in missing.items():
        if n:
            warnings.append(f"{n} text fields have no '{lang}' translation")
    return warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--schema", default=str(DEFAULT_SCHEMA))
    ap.add_argument("--forbid", help="file with one never-disclose term per line")
    args = ap.parse_args()

    raw = open(args.path, encoding="utf-8").read()
    try:
        data = yaml.safe_load(raw)
    except yaml.YAMLError as e:
        sys.exit(f"ERROR: file does not parse as YAML\n{e}")

    schema = json.load(open(args.schema, encoding="utf-8"))
    errors = []
    for err in sorted(Draft202012Validator(schema).iter_errors(data), key=lambda e: list(e.absolute_path)):
        where = "/".join(str(p) for p in err.absolute_path) or "(top level)"
        errors.append(f"{where}: {err.message}")

    languages = []
    if isinstance(data, dict) and isinstance(data.get("meta"), dict):
        languages = data["meta"].get("languages") or []
    warnings = content_warnings(data, languages)

    if args.forbid:
        lowered = raw.lower()
        for line in open(args.forbid, encoding="utf-8"):
            term = line.strip()
            if term and not term.startswith("#") and term.lower() in lowered:
                errors.append(f"forbidden term present: {term!r}")

    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
