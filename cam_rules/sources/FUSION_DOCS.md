# Source: Autodesk Fusion documentation (CAD and CAM)

Techniques and procedures from Autodesk's Fusion manuals, the Fusion blog, AskFusion videos and Autodesk University
material. Each entry is a candidate rule: it lands here first with its link, then is promoted into the numbered rule
files (usually as `provisional`, since it is documented but not yet proven on the owner's machine).

Status of this file: **first sweep landed 2026-12-11** (Fusion v.2707.1.23). The full catalogue with every source and its
trust tier is `docs/fusion-reference/` (PR 2); `SRC-NN` IDs below are rows of its `sources.md`. Areas not yet promoted
into rules: SETUP (`SET-`, `STK-`, `HGT-`), 2D (`TP2-`), 3D (`TP3-`), multi-axis (`MAX-`), HOLE (`DRL-`), passes
(`PAS-`), POST / MACHINE (`MCH-`), probing (`PRB-`), CAD (`CAD-`), versions (`VER-`). Known gaps: stock-vs-model
colour comparison, AskFusion video transcripts.

## Entry format

```markdown
### DOC-<AREA>-NNN: short title
- **URL:** https://help.autodesk.com/... (or blog / video URL with timestamp)
- **Retrieved:** YYYY-MM-DD, Fusion version if stated
- **Technique:** what Autodesk says to do, in our words, with the key settings
- **Applies to:** operation / tool type / workspace
- **Promoted to:** rule ID, or "not yet"
```

Areas: `EXT`, `SETUP`, `STOCK`, `2D`, `3D`, `HOLE`, `LINK`, `TOOL`, `SIM`, `POST`, `MACHINE`, `CAD`, `MCP`.

## Coverage plan

So the rule book ends up exhaustive, the sweep should fill each of these areas:

| Area | Topics to cover |
|---|---|
| SETUP | Setup creation, WCS options, stock modes (box, cylinder, solid, from preceding setup), fixtures, multiple setups, templates |
| 2D | 2D Adaptive, Pocket, Contour, Slot, Trace, Thread, Bore, Circular, Engrave, 2D Chamfer, Face; heights, passes, multiple depths, tabs |
| 3D | Adaptive, Pocket, Steep and Shallow, Scallop, Parallel, Contour, Pencil, Flat, Horizontal, Ramp, Morph, Flow, Spiral, Radial, Blend, Project, Deburr; rest machining; machining boundaries; tolerances and smoothing |
| HOLE | Drill cycles, hole recognition, peck / chip break, tapping, thread milling, boring |
| LINK | Linking tab: retracts, stay-down, lead-in / out, ramp types, transitions, high-feed linking |
| TOOL | Tool types and which ops accept each (form mill, slot mill, lollipop, dovetail, thread mill, tapered, chamfer), shaft and holder definitions, presets, libraries |
| SIM | Simulate, stock comparison, collision options, Simulate with Machine, machine-limit checks |
| POST | Post processing, NC programs, tool tables, setup sheets |
| MACHINE | Machine library, machine definitions with kinematics |
| CAD | Modeling for CAM: patch surfaces, boundaries, sketches, components for fixtures, design changes and CAM regeneration |
| MCP | What the Fusion MCP server exposes and how to drive CAM through it |
| EXT | Which features each extension / plan gates (Manufacturing, Design, Simulation and others), how to detect them through the API, and whether gated ops stay editable on other seats |

## Entries so far

### DOC-MCP-001: Connecting to the Fusion desktop MCP server
- **URL:** https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_connecting_to_the_fusion_mcp_server_html.html
- **Retrieved:** 2026-12-11
- **Technique:** Enable in Fusion Preferences > General > API, "Fusion MCP Server (runs locally on this device)". The server listens at `http://127.0.0.1:27182/mcp` (default port 27182, changeable in the preference), Streamable HTTP, no sign-in. Fusion must be open. Claude Desktop uses the "Autodesk Fusion" connector instead of a URL.
- **Applies to:** MCP
- **Promoted to:** cam_rules/MCP_SETUP.md

### DOC-MCP-002: Fusion MCP servers overview
- **URL:** https://help.autodesk.com/cloudhelp/ENU/Fusion-MCP/files/FMCP-OVERVIEW.htm
- **Retrieved:** 2026-12-11
- **Technique:** Two servers: the desktop Fusion MCP (live modeling, command execution, inspecting the active document; local only, no auth; tools discovered at connection time and may change between releases) and the cloud Fusion Data MCP (hubs, projects, items; Autodesk sign-in; Fusion need not run).
- **Applies to:** MCP
- **Promoted to:** CAM-API-001 (re-list tools after an update)

### DOC-TOOL-001: Form mill tools
- **URL:** https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/FORM-MILL-OVERVIEW.htm
- **Retrieved:** 2026-12-11
- **Technique:** A form mill is defined by a closed half-profile sketch, revolved. Compensation point set by the user or automatic (level with the tip, at the widest diameter); cutting height changed with Tip Offset in the Tool Library. Works with most 2D and 3D strategies, not most multi-axis ones. The toolpath is computed from an approximated end mill, but simulation shows the form.
- **Applies to:** TOOL, SIM
- **Promoted to:** CAM-SUB-004

### DOC-TOOL-002: Which operations accept which tool types
- **URL:** SRC-44, SRC-07, SRC-08, SRC-05, SRC-18, SRC-29, SRC-26, SRC-47, SRC-93, SRC-91
- **Retrieved:** 2026-12-11, v.2707.1.23
- **Technique:** No official compatibility matrix exists. Documented constraints: 2D Chamfer needs a tapered tool; 2D Contour chamfer fields appear only with a chamfer tool; Engrave needs a V/chamfer tool; Trace prefers chamfer/engrave mills and accepts form tools; Circular rejects form tools; Slot needs tool ≤ slot width; Swarf needs flat/bull/ball with enough flute; Steep & Shallow undercuts take lollipop/disc/barrel/dovetail (3-axis) or ball (5-axis); Blend undercuts take lollipop/dovetail/slot; Deburr takes ball/lollipop/flat/chamfer/tapered/spot drill; 3D Adaptive/Parallel reject chamfer/spot tools with a 0 tip (any tip > 0 works); form mills work in most 2D/3D, not most multi-axis. Fill unknown cells by testing and record them.
- **Applies to:** TOOL, all operations
- **Promoted to:** CAM-TOOL-030 (see catalogue `TL-02`)

### DOC-TOOL-003: Declare a disc cutter (keyseat, T-slot, saw, thread-mill relief) as a Slot Mill
- **URL:** SRC-92 (Autodesk staff), SRC-90, SRC-95
- **Retrieved:** 2026-12-11
- **Technique:** Define the real cutter as a Slot Mill: head diameter and thickness on the Cutter tab, neck and larger shank as stepped sections on the Shaft tab; set shoulder length = flute length (fixes "Cylinder must have smaller radius than top of cone"). Cut with 3D Contour (undercut faces), 2D Contour (groove edge), Blend, or Steep & Shallow Machine Undercuts [EXT]. Thread mill used for a plain relief = same idea with tooth OD/width (derivation, prove in sim). Simulate with collisions on; the operator must load the real tool.
- **Applies to:** TOOL, 2D, 3D, SIM
- **Promoted to:** CAM-SUB-101 (Slot Mill build details) (catalogue `WRK-01`, `WRK-02`)

### DOC-TOOL-004: Back chamfer with 2D Contour and stock-to-leave expressions
- **URL:** SRC-91 (Autodesk staff)
- **Retrieved:** 2026-12-11
- **Technique:** 2D Contour with the back-chamfer tool; radial and axial Stock to Leave set by expressions from tool diameter, tip diameter, taper angle, chamfer width, tip offset; save as a template. No lead-to-centre in 2D Contour, so use a horizontal lead with 135° sweep; Trace accepts form tools but has no lead-to-centre; Circular has it but rejects form tools. Simulate every time.
- **Applies to:** TOOL, 2D, LINK
- **Promoted to:** CAM-SUB-106 (catalogue `WRK-03`)

### DOC-TOOL-005: Zero-tip chamfer/spot tools are rejected by 3D strategies
- **URL:** SRC-93 (Autodesk staff)
- **Retrieved:** 2026-12-11
- **Technique:** "Invalid tool type for milling" in 3D Adaptive/Parallel with a chamfer mill or spot drill is caused by a 0 tip diameter; set e.g. 0.025 mm. A near-zero tip on a Tapered Mill makes calculation very slow.
- **Applies to:** TOOL, 3D
- **Promoted to:** CAM-TOOL-031 (catalogue `WRK-04`)

### DOC-TOOL-006: Tool axis is always Z; angle heads need Tool Orientation and post work
- **URL:** SRC-92 (Autodesk staff)
- **Retrieved:** 2026-12-11
- **Technique:** Library tools cannot be defined with the shaft in the blade plane. Define as Slot Mill, present with Tool Orientation; angle heads need post modification.
- **Applies to:** TOOL, POST
- **Promoted to:** CAM-SUB-107 (catalogue `TL-08`, `WRK-05`)

### DOC-STOCK-001: Rest machining sources
- **URL:** SRC-14, SRC-19, SRC-22, SRC-01, SRC-03, SRC-37, SRC-38
- **Retrieved:** 2026-12-11
- **Technique:** 3D strategies rest-machine from previous operation(s), a rest file, bodies, setup stock (Scallop also a reference tool), with Ignore Stock Less Than / Detection Limit (> tolerance). 2D strategies take only the previous tool's diameter and corner radius (2D Adaptive also taper and shoulder length). Between setups: Stock = From preceding setup + Continue rest machining (milling, same component, WCS flipped as mounted). Known 2026 bugs fixed: rest machining air-cutting with ball cutters (Jul), with angled WCS (Nov).
- **Applies to:** SETUP, 2D, 3D
- **Promoted to:** CAM-STOCK-020 (catalogue `STK-04`, `SET-04`)

### DOC-LINK-001: Stay-down, retract policy and dog-leg rapids
- **URL:** SRC-01, SRC-02, SRC-14, SRC-19
- **Retrieved:** 2026-12-11
- **Technique:** Retraction policy Full / Minimum / Shortest path (never Shortest path on machines that do not linearize G0). Stay-Down Level 0–100% (higher for slow-retracting machines; costs calc time), Max/Min Stay-Down Distance, Lift Height, No-Engagement Feedrate; 2D uses Keep Tool Down + Max Stay-Down Distance. High Feedrate Mode converts chosen rapids to G1 at High Feedrate to avoid dog-leg collisions. Safe Distance is measured after stock to leave (raise it with negative stock).
- **Applies to:** LINK
- **Promoted to:** CAM-LINK-020 (catalogue `LNK-01`..`LNK-04`)

### DOC-LINK-002: Ramp types and helix sizing
- **URL:** SRC-01, SRC-03, SRC-14
- **Retrieved:** 2026-12-11
- **Technique:** Plunge Outside Stock, Zig-Zag, Predrill, Profile, Smooth Profile, Plunge, Helix. Helix diameter should overlap the tool centre (~1.8×D in 2D Pocket, ~1×D in 3D Adaptive); too large leaves a boss; too small hurts chip evacuation. Ramp Taper Angle aids chips; Maximum Ramp Stepdown limits full-width load; lower Ramp Clearance Height to cut air time.
- **Applies to:** LINK
- **Promoted to:** CAM-LINK-016 (catalogue `LNK-06`, `HGT-04`)

### DOC-SIM-001: Simulate vs Simulate with Machine
- **URL:** SRC-41, SRC-42, SRC-71
- **Retrieved:** 2026-12-11
- **Technique:** Simulate with Machine uses the machine definition's kinematics and post; checks machine↔stock/fixture/internal collisions, axis overtravel, retract-and-reconfigure, rapids into stock. Collision detection is skipped during animation unless "Skip Collision Detection for Visual Stock Simulation" is cleared. Issues: timeline red/orange, Information > Issues, Process Issues tab, stop-on-error setting; collision pairs set on the machine Kinematics tab. Without a machine enable "Stock Simulation Improvements". Stock-vs-model colour comparison page not yet harvested.
- **Applies to:** SIM, MACHINE
- **Promoted to:** CAM-MACH-010 (catalogue `SIM-04`..`SIM-07`)

### DOC-SIM-002: Shaft/holder modes and machine-aware calculation
- **URL:** SRC-34, SRC-33, SRC-52
- **Retrieved:** 2026-12-11, v.2707.1.23
- **Technique:** Disabled / Pull away / Trimmed / Detect tool length / Fail on collision; shaft, holder, spindle, table clearances. Drilling: Trimmed + Remaining holes for short-then-long tool, Skip colliding holes, Use Flute. Since v.2707.1.23 Machine Builder spindle and table are checked during toolpath calculation.
- **Applies to:** SIM, TOOL, HOLE
- **Promoted to:** CAM-VER-011 (catalogue `SIM-01`, `SIM-02`, `DRL-02`)

### DOC-MCP-003: Driving CAM through the API (what MCP executes)
- **URL:** SRC-60, SRC-61, SRC-62, SRC-65
- **Retrieved:** 2026-12-11
- **Technique:** Operations created with `setup.operations.createInput('<strategy>')`; strategy availability from `compatibleStrategies`/`isGenerationAllowed`; parameters by name (Shift-hover to find), set `.expression` with units rather than `.value` (internal length unit is cm); generation is async (`GenerateToolpathFuture`); post via NC programs. Fusion Compute MCP (cloud beta) exposes setups, templates, toolpaths and posting with 1 h sessions.
- **Applies to:** MCP
- **Promoted to:** CAM-API-009 (catalogue `API-01`..`API-10`, `MCP-01`)
