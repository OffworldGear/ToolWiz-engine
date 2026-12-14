"""Export the CAM rule book (cam_rules/*.md) as data for other AIs and tools.

    python3 tools/export_cam_rules.py          # rewrite cam_rules/rules.json
    python3 tools/export_cam_rules.py --check  # exit 1 if rules.json is stale

The Markdown files are the source; rules.json is generated. Format: cam_rules/README.md.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES_DIR = ROOT / "cam_rules"
OUT = RULES_DIR / "rules.json"

RULE_HEADING = re.compile(r"^### (CAM-([A-Z]+)-\d{3}): (.+)$")
FIELD = re.compile(r"^- \*\*([A-Za-z ]+):\*\* (.*)$")
RULE_ID = re.compile(r"\bCAM-[A-Z]+-\d{3}\b")
SOURCE_TYPE = re.compile(r"^(owner|field-log|field|repo|fusion-docs|vendor|antigravity|practice)\b:?\s*(.*)$", re.S)
KEYS = {"Status": "status", "Source": "sources", "Applies when": "applies_when", "Rule": "rule", "Why": "why",
        "Check": "check"}
AREAS = {
    "PROC": "process", "EXT": "extensions and entitlements", "SETUP": "setup strategy",
    "CAD": "modeling for manufacture", "STOCK": "stock", "MACH": "machine", "TOOL": "tooling",
    "MAT": "material strategy", "SUB": "tool substitution", "HOLE": "holes and threads", "LINK": "linking and entry", "FEED": "feeds and speeds",
    "LIFE": "tool life and production pace", "VER": "verification", "API": "Fusion API",
}
STATUSES = {
    "vetted": "Confirmed by the owner or proven on a real cut. Follow it; deviating needs the owner's say-so.",
    "provisional": "Sound documented practice not yet proven in this shop. Follow it and name it in the hand-off.",
    "proposed": "A draft. Do not rely on it alone; mention it as a suggestion.",
    "retired": "No longer applies. Ignore, except as history.",
}


def _split_top_level(text):
    """Split on ';' but not inside parentheses or double quotes (owner quotes contain semicolons)."""
    parts, buf, depth, quoted = [], [], 0, False
    for ch in text:
        if ch == '"':
            quoted = not quoted
        elif ch == "(" and not quoted:
            depth += 1
        elif ch == ")" and not quoted and depth:
            depth -= 1
        if ch == ";" and depth == 0 and not quoted:
            parts.append("".join(buf))
            buf = []
        else:
            buf.append(ch)
    parts.append("".join(buf))
    return parts


def _sources(text):
    out = []
    for part in (p.strip() for p in _split_top_level(text)):
        if not part:
            continue
        m = SOURCE_TYPE.match(part)
        if m:
            out.append({"type": m.group(1), "text": m.group(2).strip() or m.group(1)})
        elif RULE_ID.match(part):
            out.append({"type": "rule", "text": part})
        else:
            out.append({"type": "other", "text": part})
    return out


def parse_rules():
    rules = []
    for path in sorted(RULES_DIR.glob("[0-9][0-9]_*.md")):
        in_code = False
        current = None
        key = None
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            m = RULE_HEADING.match(line)
            if m:
                current = {"id": m.group(1), "area": m.group(2), "title": m.group(3), "file": path.name}
                rules.append(current)
                key = None
                continue
            if line.startswith("## ") or line.startswith("### "):
                current = None
                continue
            if current is None:
                continue
            f = FIELD.match(line)
            if f and f.group(1) in KEYS:
                key = KEYS[f.group(1)]
                current[key] = f.group(2).strip()
            elif key and line.startswith("  ") and line.strip():
                current[key] += "\n" + line.strip()  # indented continuation (numbered or bulleted sub-steps)
            elif not line.strip():
                key = None
    for r in rules:
        body = " ".join(str(r.get(k, "")) for k in ("applies_when", "rule", "why", "check"))
        r["sources"] = _sources(r.get("sources", ""))
        for k in ("status", "applies_when", "rule", "why", "check"):
            r.setdefault(k, "")
        r["references"] = sorted(set(RULE_ID.findall(body)) - {r["id"]})
        if r["status"] == "retired":
            repl = RULE_ID.findall(r["title"] + " " + r["rule"])
            r["replaced_by"] = [i for i in dict.fromkeys(repl) if i != r["id"]]
    return rules


def build():
    return {
        "schema_version": 1,
        "description": "CAM rule book for AI agents and tools driving Autodesk Fusion CAM. Generated from "
                       "cam_rules/*.md by tools/export_cam_rules.py; edit the Markdown, not this file.",
        "read_first": ["cam_rules/README.md", "cam_rules/00_PROCESS.md"],
        "statuses": STATUSES,
        "areas": AREAS,
        "rules": parse_rules(),
    }


def render():
    return json.dumps(build(), indent=2, ensure_ascii=False) + "\n"


if __name__ == "__main__":
    text = render()
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            print("cam_rules/rules.json is stale: run python3 tools/export_cam_rules.py")
            sys.exit(1)
        print("cam_rules/rules.json is up to date")
    else:
        OUT.write_text(text, encoding="utf-8")
        print(f"wrote {OUT.relative_to(ROOT)}: {len(build()['rules'])} rules")
