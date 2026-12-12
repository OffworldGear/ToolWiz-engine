# Notes for AI agents

These notes apply to any AI assistant or automated tool working in this repository (the same content as `CLAUDE.md`).

- For any Fusion CAD or CAM work (through the Fusion MCP server or the ToolWiz add-in), read
  `cam_rules/README.md` and `cam_rules/00_PROCESS.md` first and follow them. Programs can load the same rules as data
  from `cam_rules/rules.json`. Speeds, feeds and depths come from the tool maker's published data (checked with
  ToolWiz) or ToolWiz, never from the model's memory (CAM-PROC-003, CAM-FEED-010).
- When a real cut, a simulation or the owner teaches something, add an entry to `cam_rules/LESSONS_LEARNED.md` and
  update the rule it affects. After a production run, add rows to `cam_rules/TOOL_LIFE_LOG.md`. After editing rules run
  `python3 tools/export_cam_rules.py` and `python3 -m pytest -q --noconftest tests/test_cam_rules.py`.
- Project history and branch rules: `docs/HANDOFF.md`.
