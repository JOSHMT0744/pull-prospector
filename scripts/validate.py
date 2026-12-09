#!/usr/bin/env python3
"""Validate a pull-workspace: frontmatter against the JSON schemas, plus cross-file checks.

Usage: python3 scripts/validate.py [path/to/pull-workspace]   (default: ./pull-workspace)
Needs: pip install pyyaml jsonschema
"""
import datetime
import json
import re
import sys
from pathlib import Path

try:
    import yaml
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:
    sys.exit("Install the dependencies first: pip install pyyaml jsonschema")

ROOT = Path(__file__).resolve().parent.parent
SCHEMAS = ROOT / "skills" / "pull-prospector" / "schemas"


def load_schema(name):
    schema = json.loads((SCHEMAS / name).read_text())
    return Draft202012Validator(schema, format_checker=FormatChecker())


def split(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        raise ValueError("no YAML frontmatter")
    data = yaml.safe_load(m.group(1)) or {}
    data = stringify_dates(data)
    # YAML 1.1 reads unquoted yes/no as booleans; accept them for `fit`.
    if isinstance(data.get("fit"), bool):
        data["fit"] = "yes" if data["fit"] else "no"
    return data, m.group(2)


def stringify_dates(obj):
    if isinstance(obj, dict):
        return {k: stringify_dates(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [stringify_dates(v) for v in obj]
    if isinstance(obj, (datetime.date, datetime.datetime)):
        return obj.isoformat()
    return obj


def section(body, heading):
    m = re.search(rf"^## {re.escape(heading)}\b.*?$(.*?)(?=^## |\Z)", body, re.M | re.S)
    return m.group(1).strip() if m else None


def main():
    ws = Path(sys.argv[1] if len(sys.argv) > 1 else "pull-workspace")
    if not ws.is_dir():
        sys.exit(f"Not a directory: {ws}")
    offer_v, dossier_v = load_schema("offer.schema.json"), load_schema("dossier.schema.json")
    errors, offers = [], {}

    def err(path, msg):
        errors.append(f"{path.relative_to(ws)}: {msg}")

    for path in sorted((ws / "offers").glob("*.md")):
        try:
            fm, _ = split(path)
        except Exception as e:  # noqa: BLE001
            err(path, e); continue
        for e in offer_v.iter_errors(fm):
            err(path, f"{'/'.join(map(str, e.path)) or '(root)'}: {e.message}")
        if fm.get("offer") != path.stem:
            err(path, f"offer '{fm.get('offer')}' doesn't match file name")
        offers[fm.get("offer")] = {h.get("id") for h in fm.get("hypotheses") or []}

    for path in sorted((ws / "prospects").glob("*.md")):
        try:
            fm, body = split(path)
        except Exception as e:  # noqa: BLE001
            err(path, e); continue
        for e in dossier_v.iter_errors(fm):
            err(path, f"{'/'.join(map(str, e.path)) or '(root)'}: {e.message}")
        offer = fm.get("offer")
        if offer not in offers:
            err(path, f"offer '{offer}' not found in offers/")
        elif fm.get("hypothesis") and fm["hypothesis"] not in offers[offer]:
            err(path, f"hypothesis {fm['hypothesis']} not in offer '{offer}'")
        sources = section(body, "Sources") or ""
        if any(fm.get(k) == "evidenced" for k in ("project", "unavoidable", "looking", "lacking")) and not re.search(r"https://|\bcall\b|\breply\b", sources):
            err(path, "has evidenced scores but no sources with a URL, call or reply")
        if section(body, "Scorecard") is None:
            err(path, "missing ## Scorecard")
        if fm.get("gate") in ("draft", "nurture") and fm.get("status") in ("drafted", "sent", "closed"):
            for h in ("Drafts", "Call guide"):
                if not section(body, h):
                    err(path, f"status {fm['status']} but ## {h} is empty")
        if fm.get("gate") == "disqualified" and section(body, "Drafts"):
            err(path, "disqualified prospect has drafts")

    if errors:
        print("\n".join(errors))
        sys.exit(f"\n{len(errors)} problem(s)")
    print(f"OK: {len(offers)} offer(s), {len(list((ws / 'prospects').glob('*.md')))} dossier(s)")


if __name__ == "__main__":
    main()
