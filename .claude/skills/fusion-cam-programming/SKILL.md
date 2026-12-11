---
name: fusion-cam-programming
description: Use when creating, changing or checking CAM setups, toolpaths, tools or CAD-for-CAM geometry in Autodesk Fusion through the Fusion MCP server or the ToolWiz add-in.
---

# Fusion CAM programming

1. Read `cam_rules/README.md`, `cam_rules/00_PROCESS.md` and `cam_rules/05_EXTENSIONS_AND_ENTITLEMENTS.md`, then the numbered rule files the task touches.
2. Follow the process: understand, inventory, plan (template in `00_PROCESS.md`), build, numbers from the maker's data checked with ToolWiz (CAM-FEED-010 to 012),
   verify (`80_VERIFICATION.md`), hand off (template in `80_VERIFICATION.md`).
3. A tool declared as another type is a substitution: apply every general rule in `50_TOOL_SUBSTITUTION.md` and
   verify with a Form Mill copy of the real tool.
4. Never write to an existing operation without showing the owner the before and after values (CAM-PROC-004).
5. After a Fusion update, run "After a Fusion update" in `90_FUSION_API_GOTCHAS.md` first.
6. Log what you learn in `cam_rules/LESSONS_LEARNED.md` and update the affected rule.
