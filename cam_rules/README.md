# CAM rules for Claude + Fusion MCP

This folder is the rule book Claude follows when it plans, builds, changes or checks CAM work in Autodesk Fusion through
the Fusion MCP server (and the ToolWiz MCP server for numbers). The goal is setups that are **effective, fast and safe**,
and toolpaths that are **stock aware, machine aware and tooling-capability aware**.

It is meant to grow. Every rule has an ID, a status and a source, so a rule can be proven, corrected or retired without
losing its history, and every lesson from a real cut has a place to land.

## Read order

When Claude starts any Fusion CAM or CAD task, read in this order and stop at what the task needs:

| File | What it covers |
|---|---|
| [00_PROCESS.md](00_PROCESS.md) | The mandatory workflow and its gates: plan, build, verify, hand off. **Always read.** |
| [05_EXTENSIONS_AND_ENTITLEMENTS.md](05_EXTENSIONS_AND_ENTITLEMENTS.md) | Which gated features (Manufacturing / Design / Simulation extensions, future plans) the seat has, and the fallbacks. **Read before planning.** |
| [10_SETUP_STRATEGY.md](10_SETUP_STRATEGY.md) | Setups, WCS, operation order, roughing / semi / finish, rest machining, choosing the strategy |
| [15_CAD_FOR_MANUFACTURE.md](15_CAD_FOR_MANUFACTURE.md) | Modeling for CAM: helper geometry, selections, fixture and stock models, corner radii |
| [20_STOCK_AWARENESS.md](20_STOCK_AWARENESS.md) | Stock definition, stock to leave, in-process stock, rest material |
| [30_MACHINE_AWARENESS.md](30_MACHINE_AWARENESS.md) | Machine limits, machine definition, simulation with the machine, post |
| [40_TOOLING_CAPABILITY.md](40_TOOLING_CAPABILITY.md) | Tool geometry fidelity, holders, stickout, necks, reach, tool library rules |
| [50_TOOL_SUBSTITUTION.md](50_TOOL_SUBSTITUTION.md) | Declaring a tool as another type to get a toolpath Fusion will not otherwise make, and the checks each one needs |
| [60_LINKING_AND_ENTRY.md](60_LINKING_AND_ENTRY.md) | Heights, ramps, lead-ins, linking and retracts |
| [70_FEEDS_AND_SPEEDS.md](70_FEEDS_AND_SPEEDS.md) | Where numbers come from (maker first, ToolWiz as the check), discrepancies, presets, the rules already agreed with the owner |
| [80_VERIFICATION.md](80_VERIFICATION.md) | What must pass before a setup is handed to the owner |
| [90_FUSION_API_GOTCHAS.md](90_FUSION_API_GOTCHAS.md) | API and version traps that broke things before (parameters, heights, embedded tools, Fusion updates) |
| [SHOP_ENTITLEMENTS.md](SHOP_ENTITLEMENTS.md) | What this shop's Fusion seat can do, as last checked |
| [LESSONS_LEARNED.md](LESSONS_LEARNED.md) | Dated log of what happened on real parts; the feed for new and changed rules |
| [sources/FUSION_DOCS.md](sources/FUSION_DOCS.md) | Techniques from Autodesk's manuals, blog and AskFusion videos (CAD and CAM), with links |
| [sources/BROTHER_S500X2_T200A.md](sources/BROTHER_S500X2_T200A.md) | Speedio S500X2, CNC-C00 and T-200A facts from the shop's Brother manuals, machine backup and post, each with its file |
| [sources/POST_GUIDE_AND_UNITS.md](sources/POST_GUIDE_AND_UNITS.md) | Autodesk Post Processor Training Guide facts and the owner's unit and machine answers (2026-12-14) |
| [sources/FUSION_MACHINE_DEFINITIONS.md](sources/FUSION_MACHINE_DEFINITIONS.md) | The owner's Fusion machine definitions and the SpeedioWithRotary design, as read on 2026-12-14 |
| [sources/MACHINE_DEFINITION_FIXES.md](sources/MACHINE_DEFINITION_FIXES.md) | Proposed corrections to the reference definition "Speedio S500X2 T200A" |
| [sources/FILE_REVIEW_2026-12-14.md](sources/FILE_REVIEW_2026-12-14.md) | Read-only cleanup review of FLSHSliderPawlsManufacture and 4axisTest (2026-12-14) |
| [sources/ANTIGRAVITY_IMPORT.md](sources/ANTIGRAVITY_IMPORT.md) | Rules reviewed from the owner's Antigravity (Gemini) skills, with keep / fix / drop |
| [UPDATE_RUNBOOK.md](UPDATE_RUNBOOK.md) | The weekly scheduled check of official Fusion updates and how it changes this book |
| [MCP_SETUP.md](MCP_SETUP.md) | How to connect Claude Code to the Fusion MCP server and the ToolWiz MCP server |

Higher-numbered files never override `00_PROCESS.md`. Where two rules conflict, the one with the stronger status wins
(`vetted` over `provisional` over `proposed`); if both are equal, stop and ask the owner, then log the answer.

## Rule format

Each rule is a level-3 heading with its ID and title, followed by fields. `tests/test_cam_rules.py` checks the format.

```markdown
### CAM-SUB-001: Declared geometry must envelope the real tool
- **Status:** vetted | provisional | proposed | retired
- **Source:** where it came from (see "Sources" below); more than one is fine
- **Applies when:** the situation that triggers the rule
- **Rule:** what to do, stated so it can be checked
- **Why:** the reason, in a line or two
- **Check:** how Claude proves the rule was followed (a Fusion query, a simulation, a ToolWiz call, a look at the post)
```

`Status`, `Source` and `Rule` are required. `Applies when`, `Why` and `Check` are expected on every new rule.

### IDs

`CAM-<AREA>-<NNN>`. Areas: `PROC` process, `SETUP` setup strategy, `STOCK` stock, `MACH` machine, `TOOL` tooling,
`SUB` substitution, `EXT` extensions and entitlements, `LINK` linking and entry, `FEED` feeds and speeds, `VER` verification, `API` Fusion API,
`CAD` modeling for manufacture. An ID is never reused. A rule that is replaced is marked `retired` with a line saying
which rule replaced it; it is not deleted.

### Status

| Status | Meaning | How Claude treats it |
|---|---|---|
| `vetted` | The owner confirmed it, or it was proven on a real cut on the owner's machine | Follow it. Deviating needs the owner's say-so. |
| `provisional` | Sound, documented practice (Autodesk docs, vendor data, established shop practice) not yet proven here | Follow it, and say in the hand-off which provisional rules shaped the setup. |
| `proposed` | A draft: from an unvetted source, or Claude's own inference | Do not rely on it alone. Mention it as a suggestion. |
| `retired` | No longer applies | Ignore, except as history. |

A rule moves up only on evidence: the owner's answer, a logged cut, or a cited Autodesk / vendor source. The move is a
one-line edit of the `Status` field plus a `LESSONS_LEARNED.md` entry naming the evidence.

### Sources

Write sources so they can be followed:

- `owner:YYYY-MM-DD` the owner said so (quote or summarise in the rule)
- `field:LESSONS-NNN` or `field-log:<file>#entry-N` a logged event on a real part
- `repo:<path>` an existing ToolWiz document or test
- `fusion-docs:<url>` Autodesk help, blog, AskFusion or Autodesk University material
- `vendor:<maker> <document>` tool maker data
- `antigravity:<file>` the owner's Antigravity skills (start as `proposed` until reviewed)
- `practice` general machining practice with no specific citation (never above `provisional`)

## How the rule book evolves

1. **Something happens** (a crash in simulation, a bad finish, a broken tool, the owner corrects Claude, Fusion updates
   and an operation breaks). Claude adds an entry to `LESSONS_LEARNED.md` the same day: what, where, evidence, cause.
2. **The lesson changes a rule or adds one.** The entry names the rule ID it created or changed. New rules from a single
   event start as `proposed`, unless the owner confirms them.
3. **Promotion and retirement** happen only with evidence, as above.
4. **Fusion updates.** After any Fusion update, run the checks in `90_FUSION_API_GOTCHAS.md` ("After a Fusion update")
   before trusting an existing setup.
5. Keep files short enough to read in one pass. When a file passes about 400 lines, split it by topic and update the
   table above.

## What this is not

- It is not a source of numbers. Speeds, feeds, chip loads, depths and stepovers come from the tool maker's published data or ToolWiz
  calls (see `70_FEEDS_AND_SPEEDS.md`), never from memory.
- It does not replace the owner's judgment at the machine. Claude hands off a setup with its verification report; the
  owner decides what runs.
