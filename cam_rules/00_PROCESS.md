# 00 Process: how the agent programs a setup in Fusion

This is the workflow every CAM task follows, from a single operation change to a full part. Each step ends in a gate.
The agent does not move past a gate that fails; it fixes the cause or asks the owner.

The owner's own workflow (`docs/WORKFLOW.md`) is the base: master tool library, program the toolpaths, link a preset per
toolpath, regenerate, run the Setup Advisor, apply what is accepted, repeat. These rules describe how the agent does the
same through MCP.

## The steps

| Step | What the agent does | Gate |
|---|---|---|
| 1. Understand | Read the part, the stock, the fixture and the owner's notes. List every feature to cut and its tolerance / finish. | Every feature has a size, a depth, a tolerance or a note "no tolerance given". |
| 2. Inventory | Check the seat's gated features (`05_EXTENSIONS_AND_ENTITLEMENTS.md`, `SHOP_ENTITLEMENTS.md`). Read the machine definition, the tools in the document and the master library, the holders and stickouts. | Every tool the agent plans to use exists, matches the real tool (CAM-TOOL-001) and fits the machine. |
| 3. Plan | Write the setup plan (below) before creating anything. | The plan names, per feature: strategy, tool, holder, stickout, stock left, verification. Substitutions (`50_`) are flagged. |
| 4. Build | Create or change setups and operations through MCP, in the plan's order. | Each operation generates with no errors or warnings left unexplained. |
| 5. Numbers | Start from the maker's published data for the tool's part number, check it with ToolWiz (`toolwiz_calculate_cut`, the Speeds & Feeds add-in, or presets), resolve gaps (CAM-FEED-010 to 015). | No operation keeps a number the agent made up. |
| 6. Verify | Run `80_VERIFICATION.md`. | All STOP checks pass; every CAUTION is explained in the hand-off. |
| 7. Hand off | Report to the owner: what was built, what was verified and how, what was not, open questions. | The report names every provisional / proposed rule and every substitution used. |
| 8. Learn | After the owner runs the part, record what happened in `LESSONS_LEARNED.md`. | — |

## Rules

### CAM-PROC-001: Plan before building
- **Status:** provisional
- **Source:** practice; repo:docs/WORKFLOW.md
- **Applies when:** any new setup, or a change to more than one operation
- **Rule:** Write a setup plan first: feature list, operation order, tool per operation (with holder and stickout), strategy, stock to leave in and out of each operation, linking choices, and the verification the agent will run. Show it to the owner for a new part; for a small change, put it in the hand-off.
- **Why:** Most errors found in field tests came from an operation whose purpose was inferred after the fact (field log entries 3, 4, 10).
- **Check:** The plan exists in the hand-off and every operation in the document traces to a line in it.

### CAM-PROC-002: Declare the strategy, do not infer it
- **Status:** vetted
- **Source:** owner:2026-11-15 ("make things a little simpler and less subject to interpretation"); repo:docs/STRATEGY_DEFINITIONS.md
- **Applies when:** creating or changing any cutting operation
- **Rule:** Each cutting operation gets one declared strategy from the list in `docs/STRATEGY_DEFINITIONS.md` (Adaptive Roughing, Slotting, Wall Finishing, ...), carried by the linked preset name "<material> - <strategy>". The operation's Fusion type must be one that strategy allows (table in that document).
- **Why:** A 2D Contour can be a slot, a wall finish or a roughing pass and nothing in Fusion says which.
- **Check:** Every cutting operation's preset name parses to a known material and strategy, and the pair is allowed.

### CAM-PROC-003: Never invent numbers
- **Status:** vetted
- **Source:** repo:docs/SETUP_ADVISOR.md ("The LLM never produces numbers"); repo:mcp_server.py instructions
- **Applies when:** always
- **Rule:** Every speed, feed, chip load, depth, stepover, stock and ramp value the agent writes comes from a ToolWiz call, the tool maker's chart for that tool, a value the owner gave, or arithmetic on those. The agent states the source of each in the hand-off.
- **Why:** The guard exists because model-made numbers were wrong in ways that looked plausible.
- **Check:** The hand-off lists each written number with its source.

### CAM-PROC-004: Preview before writing to Fusion
- **Status:** vetted
- **Source:** owner:2026-11-15 (field log entry 20: "you never see a suggested feed rate that is then accepted")
- **Applies when:** the agent changes parameters on operations that already exist in the owner's document
- **Rule:** Show the owner the before and after values and get an OK before writing, unless the owner has said in this session to go ahead with that change.
- **Why:** The owner wants to see what changes; silent writes broke trust in the Speeds & Feeds dialog.
- **Check:** The conversation holds the preview and the owner's OK.

### CAM-PROC-005: Work on a copy for big changes
- **Status:** provisional
- **Source:** practice
- **Applies when:** re-programming a whole setup, trying a substitution, or any experiment
- **Rule:** Duplicate the setup (or the operation) and work on the copy; suppress the original only when the owner agrees. Name the copy with a suffix, e.g. "Op1 (agent draft)".
- **Why:** A Fusion undo through MCP is not reliable across many commands; the owner's working setup must survive.
- **Check:** The original setup is unchanged at hand-off.

### CAM-PROC-006: Say what was and was not verified
- **Status:** vetted
- **Source:** repo:docs/HANDOFF.md (owner preference: "Plain-language reports; say what was and was not verified")
- **Applies when:** every hand-off
- **Rule:** The hand-off has three lists: verified (and how), not verified (and why), open questions. Nothing is called safe that was not simulated.
- **Check:** The three lists are present.

### CAM-PROC-007: One rule source per decision
- **Status:** provisional
- **Source:** repo:docs/HANDOFF.md ("the web calculator, the dialog and the advisor each chose their calculation separately")
- **Applies when:** adding a rule, a strategy or a calculation path
- **Rule:** A rule lives in one place in this folder. Code, add-in and advisor cite the rule ID instead of restating it.
- **Why:** Three copies of the strategy list drifted apart and produced three different feeds for the same cut.
- **Check:** `grep` for the rule text finds it once.

### CAM-PROC-008: Keep manufacturing documents lean; review, then ask before removing
- **Status:** vetted
- **Source:** repo:cam_rules/sources/FILE_REVIEW_2026-12-14.md; owner:2026-12-14 ("Fusion can take a long time to process CAM regenerations ... We should be conscious of trimming older manufacturing models and setups that are no longer being used ... You can review and then ask me if things need to be removed")
- **Applies when:** every job (as part of step 2, Inventory), and whenever regeneration is slow or the design has changed
- **Rule:** Fusion can take a long time to regenerate CAM after a design change, or for no clear reason, and every stale setup, manufacturing model or suppressed op adds to it. Review the document and list candidates: setups and ops not used or posted recently, suppressed or invalid ops, old manufacturing models no op references, duplicate setups (for example old "(Claude draft)" copies, CAM-PROC-005), NC programs for setups that no longer exist or were replaced, empty NC programs, document machines no setup uses, and duplicate or unused document tools. Report the count of out-of-date toolpaths per setup, and calculation tolerances tighter than needed (CAM-SETUP-025). A 2026-12-14 review of one shop file found 30 empty NC programs, 2 unused models, 2 unused machines and 508 document tool entries for 41 distinct tools. Report the list with what each is and why it looks stale, and ask the owner. **Never delete, suppress or move anything for hygiene without the owner's yes on that item.** Prefer suggesting a saved copy (version or a "_archive" document) before removal.
- **Why:** Slow regeneration costs time on every change and hides real errors among stale ones.
- **Check:** The hand-off includes the hygiene list (or "nothing stale found") and the owner's answer for anything removed.

## Setup plan template

```markdown
## Setup plan: <part> / <setup name>
Machine: <machine definition>  Material: <ToolWiz family / alloy>  Stock: <size, from where>
WCS: <origin, orientation, probe or touch-off>   Fixture: <vise / plate / soft jaws, clamping height>

| # | Feature | Strategy (declared) | Fusion op | Tool (T#, desc) | Holder / stickout | Stock in -> out (radial / axial) | Notes |
|---|---|---|---|---|---|---|---|

Substitutions used: <none | rule IDs and real vs declared tool>
Verification planned: <list from 80_VERIFICATION.md>
Rules used that are provisional or proposed: <IDs>
```
