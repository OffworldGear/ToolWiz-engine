# 90 Fusion API and version gotchas

Traps in Fusion's API and behaviour that have broken work before. Read this before writing parameters through MCP or
the ToolWiz add-in, and after every Fusion update.

### CAM-API-001: After a Fusion update, re-verify before trusting a setup
- **Status:** vetted
- **Source:** field:LESSONS-004 (Fusion v90 update: a 2D Contour using `cleanCriticalEdgesToSize` and a Parallel op stopped working in the FLSHLockPawl setup and were suppressed)
- **Applies when:** Fusion has updated since the setup was last generated
- **Rule:** Regenerate every setup, list the ops that fail or change, and read their parameters. Do not suppress a broken op silently: record its name, the parameter involved and the error, and tell the owner. Re-check scripts and the add-in for parameter names that no longer exist (`op.parameters.itemByName` returning None) before writing.
- **Why:** Fusion updates can rename, remove or change the meaning of operation parameters without warning.
- **Check:** A short update report: Fusion version, ops regenerated, ops failed, parameters affected.

### CAM-API-002: Disabled parameters are not written unless forced
- **Status:** vetted
- **Source:** repo:CHANGELOG.md ("Fusion 360 CAM Parameter Disabling Trap (`isEnabled` fix)")
- **Applies when:** writing feeds through the API
- **Rule:** Fusion disables some parameters in the UI depending on others (for example `tool_feedPlunge` when helical ramping is on). Writing them requires bypassing the `isEnabled` check; otherwise the write is silently skipped and Fusion keeps 0. After any write, read the values back.
- **Check:** Read-back shows every intended value; no feed is 0.

### CAM-API-003: Relative heights are offsets
- **Status:** vetted
- **Source:** field-log:docs/FIELD_TEST_LOG.md (2026-11-15, "Depths of about 3 in"); see CAM-LINK-001
- **Applies when:** reading `topHeight_value` / `bottomHeight_value`
- **Rule:** Read the height's reference mode with its value. A value "from selection" or "from hole bottom" is an offset; convert to absolute Z before any arithmetic.
- **Check:** Depths in the plan are plausible against the flute length.

### CAM-API-004: Ops keep an embedded copy of the tool
- **Status:** vetted
- **Source:** repo:docs/USER_GUIDE_AND_CAVEATS.md (C.1)
- **Applies when:** a tool was changed in a library
- **Rule:** Operations in an open document keep their own copy of the tool until the tool is re-selected from the library (or updated through the add-in's `curate_setup_tools`). Never assume a library edit reached the document.
- **Check:** Compare the op's tool JSON to the library tool after any library change.

### CAM-API-005: Use the running server's MCP endpoint, not a stdio copy
- **Status:** vetted
- **Source:** repo:docs/HANDOFF.md ("A stdio `python mcp_server.py` has its own bridge queue that Fusion never polls")
- **Applies when:** connecting the agent to ToolWiz
- **Rule:** Connect to `http://127.0.0.1:5000/api/mcp` on the running ToolWiz server (`.mcp.json`), never to a separately started stdio server.
- **Check:** `fusion_get_setup_summary` returns the open document.

### CAM-API-006: Do not write while toolpaths regenerate
- **Status:** vetted
- **Source:** repo:docs/WORKFLOW.md ("Do not apply a plan while toolpaths are regenerating or right after editing a tool")
- **Applies when:** applying parameter changes
- **Rule:** Wait until generation finishes and re-read the setup before applying a plan; re-run the advisor after a tool edit.
- **Check:** Toolpath status is valid for all target ops before the write.

### CAM-API-007: Operation type does not say what the cut is
- **Status:** vetted
- **Source:** field-log:docs/FIELD_TEST_LOG.md (entries 4, 5: a chamfer-mill Trace and a ball scallop were computed as square end mill roughing)
- **Applies when:** classifying an op from the API
- **Rule:** The tool type decides form tools (chamfer, countersink, engraver, dovetail, lollipop, thread mill, slot mill): those are edge / form ops whatever the strategy. A ball end mill is a ball. The declared strategy (CAM-PROC-002) decides the rest.
- **Check:** Op classification uses tool type and preset, not strategy name alone.

### CAM-API-008: Tool type field names
- **Status:** proposed
- **Source:** repo:docs/SETUP_ADVISOR.md (tool JSON `geometry{DC,NOF,LCF,SFDM,LB,RE}`)
- **Applies when:** reading tool geometry through the API
- **Rule:** Fusion tool JSON uses short keys: DC cutting diameter, NOF flutes, LCF flute length, SFDM shank diameter, LB length below holder, RE corner radius, plus shoulder-length / shoulder-diameter for necks. Units follow the tool's `unit` field, not the document.
- **Check:** Units read from each tool.

### CAM-API-009: Create ops from the strategy list, set expressions, wait for generation
- **Status:** provisional
- **Source:** fusion-docs:https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/CAMIntroduction_UM.htm (catalogue API-01 to API-10)
- **Applies when:** creating or editing operations through MCP scripts
- **Rule:** Create ops with `setup.operations.createInput('<strategy>')` after checking `compatibleStrategies` / `isGenerationAllowed`. Set parameters by name through `.expression` with units ("0.25 in"), not `.value` (internal lengths are cm). Generation is asynchronous: wait on the `GenerateToolpathFuture` before reading results or simulating.
- **Check:** Read-back of each written parameter shows the intended value in the document's units.

### CAM-API-010: Check units on every tool, op and post value
- **Status:** vetted
- **Source:** owner:2026-12-14 ("Fusion documents mostly metric; tool library usually in inch"); repo:cam_rules/sources/POST_GUIDE_AND_UNITS.md (guide 3.3.1, 5.1.7, 5.11)
- **Applies when:** reading or writing tool geometry, feeds, speeds, stock, heights or post properties
- **Rule:** The machine is metric, documents are mostly metric, and the tool library is usually inch. Read each tool's own `unit` and each parameter's expression unit; never assume the document's unit, and never infer a tool's unit from its number or its neighbours (one shop setup mixes inch tools with a metric T99 and tools whose unit varies by copy). Write values as expressions with explicit units ("0.25 in", "6.35 mm"). Convert at exactly 25.4 mm/in. ToolWiz works in inches (CAM-FEED inputs and outputs): convert at the boundary and say so in the hand-off. Maker data comes in either unit; record which.
- **Why:** A wrong unit is a factor of 25.4: a feed or depth error no simulation flags as a collision.
- **Check:** The hand-off's numbers table (CAM-VER-021) states the unit of every value and its source unit.

### CAM-API-011: Use the WithInput hole-recognition calls, not the retired ones
- **Status:** proposed
- **Source:** fusion-docs:https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/WhatsNew.htm (November 2026 release, retrieved 2026-12-17; catalogue API-11)
- **Applies when:** a script or MCP call recognises holes or hole groups (hole templates, drilling automation)
- **Rule:** Call `RecognizedHole.recognizeHolesWithInput` and `RecognizedHoleGroup.recognizeHoleGroupsWithInput`, with partial-hole filtering set through `RecognizedHolesInput.arePartialHolesFiltered`. Do not write new code on `recognizeHoles`, `recognizeHoleGroups` or `filterPartialHoles`: Autodesk retired them in November 2026, and retired API can be removed in a later build. Where the recognised hole carries chamfer or fillet detail (`RecognizedChamfer`, `RecognizedFillet`), read it rather than inferring the edge break from the model by hand.
- **Why:** A retired call that disappears after an update breaks the hole workflow silently mid-setup (see CAM-API-001).
- **Check:** A search of the add-in and scripts finds no call to the three retired names.

## After a Fusion update

1. Note the Fusion version (Help > About) in `LESSONS_LEARNED.md`.
2. Open each active setup, regenerate all, and list failures (CAM-API-001).
3. Run the add-in's read path (`fusion_get_setup_summary`) and one harmless write with read-back on a copy (CAM-API-002).
4. Check the Fusion MCP server still connects (`MCP_SETUP.md`) and list its tools: tools are discovered at connection
   time and can change between releases.
5. Record what changed. If a parameter moved, add or update a rule here.
