# Notes for Claude

- For any Fusion CAD or CAM work (through the Fusion MCP server or the ToolWiz add-in), read
  `cam_rules/README.md` and `cam_rules/00_PROCESS.md` first and follow them. Speeds, feeds and depths come from
  the tool maker's published data (checked with ToolWiz) or ToolWiz, never from memory (CAM-PROC-003, CAM-FEED-010).
- When a real cut, a simulation or the owner teaches something, add an entry to `cam_rules/LESSONS_LEARNED.md` and
  update the rule it affects. After editing rules run `python3 tools/export_cam_rules.py`
  (rebuilds `cam_rules/rules.json`) and `python3 -m pytest -q tests/test_cam_rules.py`. After a production run, add rows
  to `cam_rules/TOOL_LIFE_LOG.md`.
- Project history and branch rules: `docs/HANDOFF.md`.
