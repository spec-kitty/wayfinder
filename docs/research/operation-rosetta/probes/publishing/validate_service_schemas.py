#!/usr/bin/env python3
"""Classify and validate a pack directory against the Charter service's published
pack contract (spec-kitty-charter contracts/packs: file-kinds.yaml + schemas/*.json).

This is a standalone approximation of the service's classifier: it applies the
`retired`, `files`, `exclusions`, `payloads`, `ignored` tables with glob matching and
validates YAML files with jsonschema (Draft 2020-12). It does NOT run the Java
service, so domain invariants beyond JSON Schema (closure, references, policy
semantics) are not checked.

Usage: python validate_service_schemas.py <contracts/packs dir> <pack dir>
"""
import json
import re
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

contracts, pack = Path(sys.argv[1]), Path(sys.argv[2])
table = yaml.safe_load((contracts / "file-kinds.yaml").read_text())


def glob_re(pattern: str) -> re.Pattern:
    out, i = "", 0
    while i < len(pattern):
        if pattern.startswith("**/", i):
            out += "(?:.*/)?"
            i += 3
        elif pattern.startswith("**", i):
            out += ".*"
            i += 2
        elif pattern[i] == "*":
            out += "[^/]*"
            i += 1
        else:
            out += re.escape(pattern[i])
            i += 1
    return re.compile("^" + out + "$")


def first(rules, rel):
    for rule in rules or []:
        if glob_re(rule["match"]).match(rel):
            return rule
    return None


counts = {}
for path in sorted(p for p in pack.rglob("*") if p.is_file()):
    rel = pack.name + "/" + path.relative_to(pack).as_posix()
    low = rel.lower()
    verdict, detail = None, ""
    retired = first(table.get("retired"), low)
    rule = first(table.get("files"), low)
    if retired:
        verdict, detail = "RETIRED (refused by name)", retired["reason"]
    elif rule and rule.get("content_form", "yaml") == "yaml":
        schema = json.loads((contracts / "schemas" / f"{rule['schema']}.schema.json").read_text())
        try:
            doc = yaml.safe_load(path.read_text())
            errs = sorted(Draft202012Validator(schema).iter_errors(doc), key=lambda e: list(e.path))
        except Exception as exc:  # noqa: BLE001
            errs, doc = [], None
            detail = f"unreadable: {exc}"
        if errs:
            verdict = f"INVALID ({rule['schema']})"
            detail = "; ".join(f"{'/'.join(map(str, e.path)) or '<root>'}: {e.message[:140]}" for e in errs[:3])
        else:
            verdict = verdict or f"valid ({rule['schema']})"
    elif rule:
        verdict = f"markdown ({rule['schema']}) not structure-checked here"
    elif first(table.get("exclusions"), low):
        verdict = "excluded"
    elif first(table.get("payloads"), low):
        verdict = "payload"
    elif first(table.get("ignored"), low):
        verdict = "ignored (file_not_held)"
    else:
        verdict = "UNMODELLED (file_not_held)"
    key = verdict.split(" (")[0]
    counts[key] = counts.get(key, 0) + 1
    print(f"{verdict:42} {rel}" + (f"\n{'':42}   -> {detail}" if detail else ""))
print("\nSUMMARY", counts)
