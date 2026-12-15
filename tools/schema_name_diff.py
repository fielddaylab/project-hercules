#!/usr/bin/env python3
"""Diff ASTRO event names and game_state keys emitted by Logging.cs
against the canonical merged schema (/opt/data/plans/ASTRO_merged_schema.md).

Usage:
    python3 tools/schema_name_diff.py [--schema PATH] [--logging PATH] [--gaps PATH]

Report sections:
  event names   — emitted OGD event names that are not in the canonical list,
                  with their canonical target from the schema alias table.
  game_state    — emitted keys that are not canonical, plus canonical keys
                  the code does not emit (ADD).

If the engine's astro_known_gaps.json is found (--gaps or the default engine
path), each mismatch is tagged [declared] when the engine has already declared
it as outstanding work; undeclared mismatches make the script exit 1.
"""
import argparse
import json
import os
import re
import sys

SCHEMA_CANDIDATES = [
    "/opt/data/plans/ASTRO_merged_schema.md",
    "/home/hermes/agents/data/plans/ASTRO_merged_schema.md",
]
DEFAULT_GAPS = "/home/hermes/newengine/bin/hercules/astro_known_gaps.json"
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_LOGGING = os.path.join(REPO_ROOT, "Assets", "Code", "Analytics", "Logging.cs")


def find_schema(arg):
    if arg:
        return arg
    for p in SCHEMA_CANDIDATES:
        if os.path.exists(p):
            return p
    sys.exit("schema not found (tried: %s)" % ", ".join(SCHEMA_CANDIDATES))


def parse_schema(path):
    text = open(path, encoding="utf-8").read()

    canonical_events = set()
    in_list = False
    for line in text.splitlines():
        if line.startswith("## Canonical list"):
            in_list = True
            continue
        if in_list:
            if line.startswith("## "):
                break
            m = re.match(r"^- `([a-z0-9_]+)`", line)
            if m:
                canonical_events.add(m.group(1))

    aliases = {}
    in_alias = False
    for line in text.splitlines():
        if line.startswith("## Alias table"):
            in_alias = True
            continue
        if in_alias:
            if line.startswith("## "):
                break
            m = re.match(r"^- `([a-z0-9_]+)`.*->\s*\*\*`([a-z0-9_]+)`\*\*", line)
            if m:
                aliases[m.group(1)] = m.group(2)

    game_state_pairs = {}
    canonical_keys = set()
    in_table = False
    for line in text.splitlines():
        if "game_state reconciliation" in line:
            in_table = True
            continue
        if in_table:
            if line.startswith("#"):
                break
            if not line.strip().startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 3 or set(cells[0]) <= set("-: ") or cells[0] == "canonical (template)":
                continue
            canon = re.match(r"`([a-z0-9_]+)`", cells[0])
            impl = re.match(r"`([a-z0-9_]+)`", cells[1])
            if not canon:
                continue
            canonical_keys.add(canon.group(1))
            if impl:
                game_state_pairs[impl.group(1)] = canon.group(1)

    return canonical_events, aliases, canonical_keys, game_state_pairs


def strip_comments(src):
    """Remove // comments and /* */ blocks (same rules as the engine gate)."""
    out, i, n = [], 0, len(src)
    while i < n:
        if src.startswith("/*", i):
            j = src.find("*/", i + 2)
            j = n if j < 0 else j + 2
            out.append("".join(c if c == "\n" else " " for c in src[i:j]))
            i = j
        elif src.startswith("//", i):
            j = src.find("\n", i)
            j = n if j < 0 else j
            out.append(" " * (j - i))
            i = j
        elif src[i] == '"':
            j = i + 1
            while j < n and src[j] != '"':
                j += 2 if src[j] == "\\" else 1
            j = min(j + 1, n)
            out.append(src[i:j])
            i = j
        else:
            out.append(src[i])
            i += 1
    return "".join(out)


def parse_logging(path):
    src = strip_comments(open(path, encoding="utf-8").read())
    events = set(re.findall(r"\b(?:NewEvent|BeginEvent)\(\s*\"([a-z0-9_]+)\"", src))

    keys = set()
    m = re.search(r"\bSubmitGameState\s*\([^)]*\)\s*\{", src)
    if m:
        # track braces so only the top-level keys of SubmitGameState are seen;
        # nested helpers (AppendLogicPuzzle etc.) are separate methods and the
        # engine gate's flat 6000-char window would otherwise pick them up.
        depth = 1
        i = m.end()
        n = len(src)
        while i < n and depth > 0:
            c = src[i]
            if c == '"':
                i += 1
                while i < n and src[i] != '"':
                    i += 2 if src[i] == "\\" else 1
            elif c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
            i += 1
        block = src[m.end():max(i - 1, m.end())]
        keys = set(re.findall(r"\.(?:Field|BeginArray|BeginObject)\(\s*\"([a-z0-9_]+)\"", block))
    return events, keys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--schema", default=None)
    ap.add_argument("--logging", default=DEFAULT_LOGGING)
    ap.add_argument("--gaps", default=DEFAULT_GAPS)
    args = ap.parse_args()

    schema_path = find_schema(args.schema)
    canonical_events, aliases, canonical_keys, gs_pairs = parse_schema(schema_path)
    events, keys = parse_logging(args.logging)

    gaps = {}
    if args.gaps and os.path.exists(args.gaps):
        try:
            gaps = json.load(open(args.gaps, encoding="utf-8"))
        except Exception:
            gaps = {}
    gap_events = set(gaps.get("events_not_in_schema", []))
    gap_gs = set(gaps.get("game_state_mismatched", []))

    undeclared = 0
    declared = 0

    print("schema: %s" % schema_path)
    print("== event names ==")
    print("schema canonical events: %d, emitted by Logging.cs: %d"
          % (len(canonical_events), len(events)))
    bad = sorted(e for e in events if e not in canonical_events)
    for name in bad:
        tag = "[declared]" if name in gap_events else "[UNDECLARED]"
        if name in gap_events:
            declared += 1
        else:
            undeclared += 1
        target = aliases.get(name, "no alias target in schema")
        print("MISMATCH event: %r not canonical -> %s %s" % (name, target, tag))
    if not bad:
        print("OK: all emitted event names are canonical")

    print("== game_state keys ==")
    print("schema canonical keys: %d, emitted by Logging.cs: %d"
          % (len(canonical_keys), len(keys)))
    badk = sorted(k for k in keys if k not in canonical_keys)
    for name in badk:
        tag = "[declared]" if name in gap_gs else "[UNDECLARED]"
        if name in gap_gs:
            declared += 1
        else:
            undeclared += 1
        target = gs_pairs.get(name, "no known target in schema")
        print("MISMATCH game_state: %r not canonical -> %s %s" % (name, target, tag))
    missing = sorted(canonical_keys - keys)
    for name in missing:
        tag = "[declared]" if name in gap_gs else "[UNDECLARED]"
        if name in gap_gs:
            declared += 1
        else:
            undeclared += 1
        print("MISSING game_state: %r not emitted (ADD) %s" % (name, tag))
    if not badk and not missing:
        print("OK: all game_state keys match the canonical schema")

    print("declared mismatches: %d, undeclared mismatches: %d" % (declared, undeclared))
    return 1 if undeclared else 0


if __name__ == "__main__":
    sys.exit(main())
