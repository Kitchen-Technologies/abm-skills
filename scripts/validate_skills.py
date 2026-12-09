#!/usr/bin/env python3
"""Strict repo validator for the Kitchen ABM skills repo. Needs PyYAML.

Checks every skills/*/SKILL.md (and the plugin copies under plugins/*/skills/) against the
Agent Skills spec (https://agentskills.io/specification) plus this repo's own rules, and checks
that every plugin/marketplace manifest is valid JSON and points at real skill folders.

Usage: python3 scripts/validate_skills.py [repo_root]     exit code 0 = all pass
"""
import json
import os
import re
import sys

import yaml

ALLOWED = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
REQ_META = {"topic", "tier", "published", "source_page", "content_url", "publisher"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
FORBIDDEN = ["DIR=", "cat > ", "<< EOF", "$WANT", "/Users/", "Want Kitchen to run", "Book a discovery call"]


def check_skill(d):
    errs = []
    p = os.path.join(d, "SKILL.md")
    if not os.path.isfile(p):
        return [f"{d}: missing SKILL.md"]
    b = open(p, "rb").read()
    if b.startswith(b"\xef\xbb\xbf"):
        errs.append("UTF-8 BOM")
    if b"\r" in b:
        errs.append("CR/CRLF line endings")
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError as e:
        return [f"{p}: not UTF-8 ({e})"]
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", t, re.S)
    if not m:
        return [f"{p}: no frontmatter"]
    try:
        fm = yaml.safe_load(m.group(1))
    except yaml.YAMLError as e:
        return [f"{p}: YAML error {e}"]
    if not isinstance(fm, dict):
        return [f"{p}: frontmatter is not a mapping"]
    extra = set(fm) - ALLOWED
    if extra:
        errs.append(f"unexpected top-level keys {sorted(extra)}")
    name = fm.get("name")
    if not isinstance(name, str) or not NAME_RE.match(name) or len(name) > 64:
        errs.append(f"bad name {name!r}")
    if name != os.path.basename(os.path.normpath(d)):
        errs.append(f"name {name!r} != folder {os.path.basename(d)!r}")
    desc = fm.get("description")
    if not isinstance(desc, str) or not (1 <= len(desc) <= 1024):
        errs.append(f"description length {len(desc) if isinstance(desc, str) else desc!r}")
    elif "Use when" not in desc:
        errs.append("description lacks 'Use when'")
    if not isinstance(fm.get("license"), str) or not fm["license"]:
        errs.append("missing license")
    md = fm.get("metadata")
    if not isinstance(md, dict):
        errs.append("metadata missing or not a map")
    else:
        bad = {k: type(v).__name__ for k, v in md.items() if not isinstance(k, str) or not isinstance(v, str)}
        if bad:
            errs.append(f"metadata values must be strings: {bad}")
        if REQ_META - set(md):
            errs.append(f"metadata missing {sorted(REQ_META - set(md))}")
    body = m.group(2)
    if len(body.splitlines()) > 500:
        errs.append("body > 500 lines")
    if len(body) / 4 > 5000:
        errs.append(f"body ~{int(len(body) / 4)} tokens > 5000")
    if "## About the publisher" not in body:
        errs.append("missing '## About the publisher'")
    for f in FORBIDDEN:
        if f in t:
            errs.append(f"forbidden text {f!r}")
    return [f"{p}: {e}" for e in errs]


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    errors, n = [], 0
    canon = os.path.join(root, "skills")
    names = sorted(x for x in os.listdir(canon) if os.path.isdir(os.path.join(canon, x)))
    for s in names:
        n += 1
        errors += check_skill(os.path.join(canon, s))
    # plugins: copies must be byte-identical to canonical skills/
    pdir = os.path.join(root, "plugins")
    plugin_counts = {}
    for p in sorted(os.listdir(pdir)):
        sd = os.path.join(pdir, p, "skills")
        members = sorted(os.listdir(sd))
        plugin_counts[p] = len(members)
        for s in members:
            for dp, _, fns in os.walk(os.path.join(sd, s)):
                for fn in fns:
                    a = os.path.join(dp, fn)
                    c = os.path.join(canon, os.path.relpath(a, sd))
                    if not os.path.exists(c) or open(a, "rb").read() != open(c, "rb").read():
                        errors.append(f"{a}: differs from canonical {c}")
        for mf in ("plugin.json", ".claude-plugin/plugin.json", ".cursor-plugin/plugin.json"):
            try:
                j = json.load(open(os.path.join(pdir, p, mf), encoding="utf-8"))
                if j.get("name") != p:
                    errors.append(f"plugins/{p}/{mf}: name {j.get('name')!r} != folder")
            except Exception as e:
                errors.append(f"plugins/{p}/{mf}: {e}")
    for mf in (".claude-plugin/marketplace.json", ".cursor-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
        try:
            j = json.load(open(os.path.join(root, mf), encoding="utf-8"))
            for e in j["plugins"]:
                src = e["source"] if isinstance(e["source"], str) else e["source"]["path"]
                if ".." in src or not os.path.isdir(os.path.join(root, src)):
                    errors.append(f"{mf}: bad source {src}")
                if os.path.basename(src.rstrip("/")) != e["name"]:
                    errors.append(f"{mf}: entry {e['name']} != source dir")
        except Exception as e:
            errors.append(f"{mf}: {e}")
    sk = json.load(open(os.path.join(root, "skills.sh.json"), encoding="utf-8"))
    for g in sk["groupings"]:
        for s in g["skills"]:
            if s not in names:
                errors.append(f"skills.sh.json: unknown skill {s}")
    print(f"canonical skills checked: {n}; plugin skill counts: {plugin_counts}")
    for e in errors:
        print("FAIL", e)
    print("RESULT:", "PASS" if not errors else f"FAIL ({len(errors)} errors)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
