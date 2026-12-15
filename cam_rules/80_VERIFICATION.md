# 80 Verification

Nothing is handed to the owner as ready to run until these checks pass. STOP checks must pass; a CAUTION may remain if
the hand-off explains it. Each check says how the agent runs it through MCP; where a check cannot be run through MCP,
The agent asks the owner to run it and says so.

## The checklist

| ID | Check | Severity |
|---|---|---|
| CAM-VER-001 | Every op generated, none invalid or out of date | STOP |
| CAM-VER-002 | No generation warnings left unexplained | CAUTION |
| CAM-VER-010 | Stock simulation: no collisions, no gouges, expected stock left | STOP |
| CAM-VER-011 | Holder and shaft collisions checked | STOP |
| CAM-VER-012 | Machine simulation (when a machine model exists) | STOP if run; CAUTION if no model |
| CAM-VER-020 | Setup Advisor on the whole setup | STOP findings block |
| CAM-VER-021 | Numbers traced to sources | STOP |
| CAM-VER-030 | Post and read the tool changes | CAUTION (STOP for substitutions) |
| CAM-VER-031 | NC program numbers unique in the output folder | STOP |
| CAM-VER-040 | Cycle time recorded and the longest ops reviewed | INFO |
| CAM-VER-050 | First-run prove-out plan in the hand-off | STOP for a new or changed program |

### CAM-VER-001: All toolpaths valid and current
- **Status:** vetted
- **Source:** repo:docs/SETUP_ADVISOR.md (an op that is regenerating or invalid is "not measured"); repo:docs/WORKFLOW.md ("Do not apply a plan while toolpaths are regenerating")
- **Applies when:** before any other check and before any write
- **Rule:** Regenerate the setup and wait for it to finish. Every non-suppressed op must have a valid, up-to-date toolpath. Suppressed ops are listed with the reason.
- **Check:** Toolpath status query returns valid for every active op.

### CAM-VER-002: Generation warnings read
- **Status:** provisional
- **Source:** practice
- **Applies when:** after generation
- **Rule:** Read each op's warnings (empty toolpath, tool too large for the selection, stepover exceeds, etc.). Each one is fixed or explained in the hand-off.
- **Check:** Warnings listed in the hand-off with what was done.

### CAM-VER-010: Stock simulation
- **Status:** vetted
- **Source:** practice; repo:cam_rules/20_STOCK_AWARENESS.md (CAM-STOCK-030)
- **Applies when:** every setup
- **Rule:** Simulate the whole setup with stock, the fixture and collision detection on (tool, holder, rapid moves). Compare the final stock with the model: no gouge into the part; remaining stock only where the plan says (finishing stock, features cut in a later setup).
- **Check:** Collision count 0; stock comparison shows no negative (gouge) colours beyond tolerance.

### CAM-VER-011: Holder and shaft clearance
- **Status:** vetted
- **Source:** repo:cam_rules/40_TOOLING_CAPABILITY.md (CAM-TOOL-004, CAM-TOOL-005); fusion-docs:https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/GUIDD505C759-C325-4C99-BBDD-35FE39B3761F.htm (shaft and holder modes; catalogue SIM-01, SIM-02)
- **Applies when:** every op deeper than about 2 x the tool diameter, or near the fixture
- **Rule:** Holder and shaft are included in the collision check. On deep ops set the op's shaft and holder mode: Fail on collision to find problems, Pull away or Trimmed only when the result is reviewed, Detect tool length to size stickout. For drilling with a short then a long tool, use Trimmed plus the remaining-holes option. Since Fusion v.2707.1.23, machine spindle and table are also checked during calculation when the machine is set.
- **Check:** Simulation reports no holder or shaft contact.

### CAM-VER-012: Machine simulation
- **Status:** provisional
- **Source:** practice; see CAM-MACH-010
- **Applies when:** the setup has a machine with kinematics
- **Rule:** Run machine simulation; check over-travel and collisions with machine parts. If there is no machine model, say so.
- **Check:** Report in the hand-off.

### CAM-VER-020: Setup Advisor clean
- **Status:** vetted
- **Source:** repo:docs/WORKFLOW.md (step 5); repo:docs/SETUP_ADVISOR.md
- **Applies when:** every setup with cutting ops
- **Rule:** Run `toolwiz_setup_advisor` on the live setup. No STOP findings remain. CAUTIONs are fixed or explained. Ops marked `SUB:` are excluded from its plans (CAM-SUB-006).
- **Check:** Advisor verdict and the list of remaining CAUTIONs in the hand-off.

### CAM-VER-021: Every number has a source
- **Status:** vetted
- **Source:** CAM-PROC-003
- **Applies when:** every hand-off
- **Rule:** Table of every op's rpm, cutting / ramp / plunge feed, stepdown, stepover and stock, each with its source.
- **Check:** Table present and complete.

### CAM-VER-030: Post check
- **Status:** provisional
- **Source:** CAM-MACH-020; CAM-SUB-005
- **Applies when:** when NC code is produced, and always when a substitution is used
- **Rule:** Post with the shop post, then read the tool changes, offsets, spindle direction, coolant, work offset and first moves.
- **Check:** Relevant code blocks quoted in the hand-off.

### CAM-VER-031: NC program numbers are unique
- **Status:** vetted
- **Source:** repo:cam_rules/sources/FILE_REVIEW_2026-12-14.md (three O-numbers shared across jobs in one output folder; the files on disk belonged to the other job)
- **Applies when:** before posting any NC program
- **Rule:** No two NC programs that post to the same output folder share an O-number, across all documents that use that folder. If one does, stop and ask the owner which job keeps the number; never overwrite a file on disk that belongs to another job.
- **Check:** List O-numbers of every NC program targeting the folder, plus the files already there; no duplicates.

### CAM-VER-040: Cycle time
- **Status:** provisional
- **Source:** field-log:docs/FIELD_TEST_LOG.md (entry 11, cycle time before and after)
- **Applies when:** every hand-off that changes ops
- **Rule:** Record the setup cycle time before and after the change and per changed op. List the three longest ops and, for each, what was checked to shorten it: a faster tool (CAM-TOOL-040), a better strategy (`toolwiz_strategy_compare`), air cutting and linking (CAM-LINK-020, CAM-STOCK-001), tool-change order (CAM-SETUP-012).
- **Check:** Times in the hand-off, with the three longest ops and what was checked.

### CAM-VER-050: First-run prove-out
- **Status:** provisional
- **Source:** practice; repo:cam_rules/30_MACHINE_AWARENESS.md (CAM-MACH-007 air-cut for first simultaneous programs); owner:2026-12-13 (review delegated to the agent; promoted as sound practice, LESSONS-013)
- **Applies when:** the first run of any new program, any program with a changed tool, offset, fixture or post, and every substitution
- **Rule:** Simulation cannot see a wrong work offset, tool length or fixture position. The hand-off includes a prove-out list for the operator: confirm work offset and each tool's measured length and diameter against the setup sheet; run the first approach of every tool in single block with rapid override low and check distance-to-go above the part; run new substitutions, first rotary moves and first use of a probing or laser cycle as an air cut above the part first; measure the first part's toleranced features before the run continues. The agent writes the list; the owner decides how much of it to run.
- **Why:** Most crashes on a verified program come from the setup at the machine, not from the toolpath.
- **Check:** The hand-off has the prove-out list with the tools and blocks to watch.

## Hand-off report template

```markdown
## Hand-off: <part> / <setup>
Result: ready to prove out | needs the owner's decision | not ready
Verified: <check IDs and how>
Not verified: <check IDs and why>
Substitutions: <none | SUB rule IDs, real vs declared tool, verify-copy result>
Rules relied on that are provisional or proposed: <IDs>
Numbers and their sources: <table>
Cycle time: <before -> after>
Open questions: <list>
```
