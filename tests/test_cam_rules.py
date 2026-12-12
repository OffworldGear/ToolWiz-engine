"""Format checks for the CAM rule book in cam_rules/ (see cam_rules/README.md, "Rule format")."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES_DIR = ROOT / "cam_rules"

RULE_HEADING = re.compile(r"^### (CAM-[A-Z]+-\d{3}): (.+)$")
ANY_ID_HEADING = re.compile(r"^### (CAM-\S+)")
FIELD = re.compile(r"^- \*\*([A-Za-z ]+):\*\* (.+)$")
AREAS = {"PROC", "SETUP", "STOCK", "MACH", "TOOL", "SUB", "LINK", "FEED", "VER", "API", "CAD", "EXT", "LIFE", "MAT", "HOLE"}
STATUSES = {"vetted", "provisional", "proposed", "retired"}
REQUIRED = {"Status", "Source", "Rule"}
SOURCE_PREFIXES = ("owner:", "field:", "field-log:", "repo:", "fusion-docs:", "vendor:", "antigravity:", "practice",
                   "CAM-")


def _rule_files():
    return sorted(p for p in RULES_DIR.glob("[0-9][0-9]_*.md"))


def _parse_rules():
    rules = []
    for path in _rule_files():
        lines = path.read_text(encoding="utf-8").splitlines()
        in_code = False
        current = None
        for line in lines:
            if line.startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            if line.startswith("### ") or line.startswith("## "):
                current = None
            m = RULE_HEADING.match(line)
            if m:
                current = {"id": m.group(1), "title": m.group(2), "file": path.name, "fields": {}}
                rules.append(current)
                continue
            if current is not None:
                f = FIELD.match(line)
                if f:
                    current["fields"][f.group(1)] = f.group(2)
    return rules


def test_rule_files_exist():
    names = {p.name for p in _rule_files()}
    for expected in ("00_PROCESS.md", "50_TOOL_SUBSTITUTION.md", "80_VERIFICATION.md"):
        assert expected in names


def test_every_cam_heading_is_a_well_formed_id():
    bad = []
    for path in _rule_files():
        in_code = False
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("```"):
                in_code = not in_code
            if not in_code and ANY_ID_HEADING.match(line) and not RULE_HEADING.match(line):
                bad.append(f"{path.name}: {line}")
    assert not bad, bad


def test_rule_ids_unique_and_areas_known():
    rules = _parse_rules()
    assert len(rules) > 40
    ids = [r["id"] for r in rules]
    dupes = {i for i in ids if ids.count(i) > 1}
    assert not dupes, dupes
    for r in rules:
        assert r["id"].split("-")[1] in AREAS, r["id"]


def test_required_fields_and_status():
    problems = []
    for r in _parse_rules():
        missing = REQUIRED - set(r["fields"])
        if missing:
            problems.append(f"{r['id']} missing {sorted(missing)}")
            continue
        status = r["fields"]["Status"].strip()
        if status not in STATUSES:
            problems.append(f"{r['id']} status {status!r}")
        sources = [s.strip() for s in re.split(r";", r["fields"]["Source"])]
        if not any(s.startswith(SOURCE_PREFIXES) for s in sources):
            problems.append(f"{r['id']} source has no known prefix: {r['fields']['Source']}")
        if status == "vetted" and all(s.startswith("practice") for s in sources):
            problems.append(f"{r['id']} is vetted on 'practice' alone")
    assert not problems, problems


def test_cross_references_resolve():
    ids = {r["id"] for r in _parse_rules()}
    text = "\n".join(p.read_text(encoding="utf-8") for p in RULES_DIR.rglob("*.md"))
    referenced = set(re.findall(r"\bCAM-[A-Z]+-\d{3}\b", text))
    template_ids = {"CAM-SUB-001"}  # used in the README's format example and also a real rule
    unknown = referenced - ids - template_ids
    assert not unknown, sorted(unknown)


def test_mcp_config_registers_fusion_and_toolwiz_without_secrets():
    cfg = json.loads((ROOT / ".mcp.json").read_text(encoding="utf-8"))
    servers = cfg["mcpServers"]
    assert servers["autodesk-fusion"]["url"] == "http://127.0.0.1:27182/mcp"
    assert servers["toolwiz"]["url"] == "http://127.0.0.1:5000/api/mcp"
    raw = json.dumps(cfg).lower()
    for word in ("key", "token", "secret", "password", "c:\\\\", "/users/"):
        assert word not in raw, word


def test_rules_json_matches_markdown():
    """cam_rules/rules.json (the export for other AIs and tools) is rebuilt whenever a rule changes."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("export_cam_rules", ROOT / "tools" / "export_cam_rules.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    exported = json.loads((RULES_DIR / "rules.json").read_text(encoding="utf-8"))
    assert exported == json.loads(mod.render()), "run: python3 tools/export_cam_rules.py"
    assert {r["id"] for r in exported["rules"]} == {r["id"] for r in _parse_rules()}
    assert set(exported["areas"]) == AREAS
    for r in exported["rules"]:
        assert r["status"] in STATUSES and r["rule"] and r["sources"], r["id"]
