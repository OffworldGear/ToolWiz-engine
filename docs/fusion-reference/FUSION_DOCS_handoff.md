# Hand-off to `cam_rules/sources/FUSION_DOCS.md`

Entries below use the rules book's `DOC-<AREA>-NNN` format, numbered after the three entries already in
that file (DOC-MCP-001, DOC-MCP-002, DOC-TOOL-001). Each points back to the full, cited entry in this
catalogue, which holds the detail and the source tier. Retrieved 2026-12-11, Fusion v.2707.1.23.
All URLs are in `sources.md`; the `SRC-` ID is given so the URL can be copied from there.

## Priority entries

### DOC-TOOL-002: Which operations accept which tool types
- **URL:** SRC-44, SRC-07, SRC-08, SRC-05, SRC-18, SRC-29, SRC-26, SRC-47, SRC-93, SRC-91
- **Retrieved:** 2026-12-11, v.2707.1.23
- **Technique:** No official compatibility matrix exists. Documented constraints: 2D Chamfer needs a tapered tool; 2D Contour chamfer fields appear only with a chamfer tool; Engrave needs a V/chamfer tool; Trace prefers chamfer/engrave mills and accepts form tools; Circular rejects form tools; Slot needs tool ≤ slot width; Swarf needs flat/bull/ball with enough flute; Steep & Shallow undercuts take lollipop/disc/barrel/dovetail (3-axis) or ball (5-axis); Blend undercuts take lollipop/dovetail/slot; Deburr takes ball/lollipop/flat/chamfer/tapered/spot drill; 3D Adaptive/Parallel reject chamfer/spot tools with a 0 tip (any tip > 0 works); form mills work in most 2D/3D, not most multi-axis. Fill unknown cells by testing and record them.
- **Applies to:** TOOL, all operations
- **Promoted to:** not yet (see catalogue `TL-02`)

### DOC-TOOL-003: Declare a disc cutter (keyseat, T-slot, saw, thread-mill relief) as a Slot Mill
- **URL:** SRC-92 (Autodesk staff), SRC-90, SRC-95
- **Retrieved:** 2026-12-11
- **Technique:** Define the real cutter as a Slot Mill: head diameter and thickness on the Cutter tab, neck and larger shank as stepped sections on the Shaft tab; set shoulder length = flute length (fixes "Cylinder must have smaller radius than top of cone"). Cut with 3D Contour (undercut faces), 2D Contour (groove edge), Blend, or Steep & Shallow Machine Undercuts [EXT]. Thread mill used for a plain relief = same idea with tooth OD/width (derivation, prove in sim). Simulate with collisions on; the operator must load the real tool.
- **Applies to:** TOOL, 2D, 3D, SIM
- **Promoted to:** not yet (catalogue `WRK-01`, `WRK-02`)

### DOC-TOOL-004: Back chamfer with 2D Contour and stock-to-leave expressions
- **URL:** SRC-91 (Autodesk staff)
- **Retrieved:** 2026-12-11
- **Technique:** 2D Contour with the back-chamfer tool; radial and axial Stock to Leave set by expressions from tool diameter, tip diameter, taper angle, chamfer width, tip offset; save as a template. No lead-to-centre in 2D Contour, so use a horizontal lead with 135° sweep; Trace accepts form tools but has no lead-to-centre; Circular has it but rejects form tools. Simulate every time.
- **Applies to:** TOOL, 2D, LINK
- **Promoted to:** not yet (catalogue `WRK-03`)

### DOC-TOOL-005: Zero-tip chamfer/spot tools are rejected by 3D strategies
- **URL:** SRC-93 (Autodesk staff)
- **Retrieved:** 2026-12-11
- **Technique:** "Invalid tool type for milling" in 3D Adaptive/Parallel with a chamfer mill or spot drill is caused by a 0 tip diameter; set e.g. 0.025 mm. A near-zero tip on a Tapered Mill makes calculation very slow.
- **Applies to:** TOOL, 3D
- **Promoted to:** not yet (catalogue `WRK-04`)

### DOC-TOOL-006: Tool axis is always Z; angle heads need Tool Orientation and post work
- **URL:** SRC-92 (Autodesk staff)
- **Retrieved:** 2026-12-11
- **Technique:** Library tools cannot be defined with the shaft in the blade plane. Define as Slot Mill, present with Tool Orientation; angle heads need post modification.
- **Applies to:** TOOL, POST
- **Promoted to:** not yet (catalogue `TL-08`, `WRK-05`)

### DOC-STOCK-001: Rest machining sources
- **URL:** SRC-14, SRC-19, SRC-22, SRC-01, SRC-03, SRC-37, SRC-38
- **Retrieved:** 2026-12-11
- **Technique:** 3D strategies rest-machine from previous operation(s), a rest file, bodies, setup stock (Scallop also a reference tool), with Ignore Stock Less Than / Detection Limit (> tolerance). 2D strategies take only the previous tool's diameter and corner radius (2D Adaptive also taper and shoulder length). Between setups: Stock = From preceding setup + Continue rest machining (milling, same component, WCS flipped as mounted). Known 2026 bugs fixed: rest machining air-cutting with ball cutters (Jul), with angled WCS (Nov).
- **Applies to:** SETUP, 2D, 3D
- **Promoted to:** not yet (catalogue `STK-04`, `SET-04`)

### DOC-LINK-001: Stay-down, retract policy and dog-leg rapids
- **URL:** SRC-01, SRC-02, SRC-14, SRC-19
- **Retrieved:** 2026-12-11
- **Technique:** Retraction policy Full / Minimum / Shortest path (never Shortest path on machines that do not linearize G0). Stay-Down Level 0–100% (higher for slow-retracting machines; costs calc time), Max/Min Stay-Down Distance, Lift Height, No-Engagement Feedrate; 2D uses Keep Tool Down + Max Stay-Down Distance. High Feedrate Mode converts chosen rapids to G1 at High Feedrate to avoid dog-leg collisions. Safe Distance is measured after stock to leave (raise it with negative stock).
- **Applies to:** LINK
- **Promoted to:** not yet (catalogue `LNK-01`..`LNK-04`)

### DOC-LINK-002: Ramp types and helix sizing
- **URL:** SRC-01, SRC-03, SRC-14
- **Retrieved:** 2026-12-11
- **Technique:** Plunge Outside Stock, Zig-Zag, Predrill, Profile, Smooth Profile, Plunge, Helix. Helix diameter should overlap the tool centre (~1.8×D in 2D Pocket, ~1×D in 3D Adaptive); too large leaves a boss; too small hurts chip evacuation. Ramp Taper Angle aids chips; Maximum Ramp Stepdown limits full-width load; lower Ramp Clearance Height to cut air time.
- **Applies to:** LINK
- **Promoted to:** not yet (catalogue `LNK-06`, `HGT-04`)

### DOC-SIM-001: Simulate vs Simulate with Machine
- **URL:** SRC-41, SRC-42, SRC-71
- **Retrieved:** 2026-12-11
- **Technique:** Simulate with Machine uses the machine definition's kinematics and post; checks machine↔stock/fixture/internal collisions, axis overtravel, retract-and-reconfigure, rapids into stock. Collision detection is skipped during animation unless "Skip Collision Detection for Visual Stock Simulation" is cleared. Issues: timeline red/orange, Information > Issues, Process Issues tab, stop-on-error setting; collision pairs set on the machine Kinematics tab. Without a machine enable "Stock Simulation Improvements". Stock-vs-model colour comparison page not yet harvested.
- **Applies to:** SIM, MACHINE
- **Promoted to:** not yet (catalogue `SIM-04`..`SIM-07`)

### DOC-SIM-002: Shaft/holder modes and machine-aware calculation
- **URL:** SRC-34, SRC-33, SRC-52
- **Retrieved:** 2026-12-11, v.2707.1.23
- **Technique:** Disabled / Pull away / Trimmed / Detect tool length / Fail on collision; shaft, holder, spindle, table clearances. Drilling: Trimmed + Remaining holes for short-then-long tool, Skip colliding holes, Use Flute. Since v.2707.1.23 Machine Builder spindle and table are checked during toolpath calculation.
- **Applies to:** SIM, TOOL, HOLE
- **Promoted to:** not yet (catalogue `SIM-01`, `SIM-02`, `DRL-02`)

### DOC-MCP-003: Driving CAM through the API (what MCP executes)
- **URL:** SRC-60, SRC-61, SRC-62, SRC-65
- **Retrieved:** 2026-12-11
- **Technique:** Operations created with `setup.operations.createInput('<strategy>')`; strategy availability from `compatibleStrategies`/`isGenerationAllowed`; parameters by name (Shift-hover to find), set `.expression` with units rather than `.value` (internal length unit is cm); generation is async (`GenerateToolpathFuture`); post via NC programs. Fusion Compute MCP (cloud beta) exposes setups, templates, toolpaths and posting with 1 h sessions.
- **Applies to:** MCP
- **Promoted to:** not yet (catalogue `API-01`..`API-10`, `MCP-01`)

## Extensions and entitlements (EXT)

### DOC-EXT-001: Features gated by the Manufacturing Extension
- **URL:** SRC-100
- **Retrieved:** 2026-12-11, v.2707.1.23
- **Technique:** Extension-only: Hole Recognition, Steep and Shallow, Corner, Deburr, 3+2 Clearing; all simultaneous 4/5-axis and rotary strategies (Rotary Pocket/Parallel/Contour, Multi-Axis Clearing/Contour/Finishing, Swarf, Advanced Swarf), multi-axis modes of 3D Contour/Blend/Flow/Deburr, Inclined Flat, 5-axis collision avoidance; toolpath modifications (trim, delete passes/segments, replace tool, move entry, edit leads/links); Probe Geometry, Inspect Surface, Part Alignment, Live Part Alignment, Live Connection; PMI Hole/Thread authoring; advanced additive and nesting.
- **Applies to:** EXT, all areas
- **Promoted to:** not yet (catalogue `EXT-01`, `EXT-03`)

### DOC-EXT-002: What base Fusion keeps
- **URL:** SRC-104, SRC-109, SRC-49
- **Retrieved:** 2026-12-11
- **Technique:** Base: 2D through 3-axis milling, 3-axis drilling, machine simulation (Simulate with Machine), turning and turn-mill, posting, Probe WCS, and (since Mar 2022) 3+1/3+2 tool-axis orientation on operations. Geodesic and Blend are base in 3-axis, extension for 4/5-axis. Fallbacks: Steep and Shallow → Contour + Parallel/Scallop with slope limits; Hole Recognition → manual Drill/Bore/Thread with Select Same Diameter; 3+2 Clearing → separate Adaptive ops with Tool Orientation; Probe Geometry → control probing cycle via Drill "Probing" or Probe WCS.
- **Applies to:** EXT
- **Promoted to:** not yet (catalogue `EXT-02`, `EXT-03`)

### DOC-EXT-003: Design Extension and configurations for CAD-for-CAM
- **URL:** SRC-101, SRC-102
- **Retrieved:** 2026-12-11
- **Technique:** CAM-relevant Design Extension features: PMI Authoring (drives automated hole machining and inspection), Design Advice (manufacturability checks), Configuration Rules. Setups/toolpaths can be made per Configuration with cached toolpaths; no extension requirement stated for that. Simulation Extension has no CAM-prep features found.
- **Applies to:** EXT, CAD
- **Promoted to:** not yet (catalogue `EXT-04`)

### DOC-EXT-004: January 2027 plans
- **URL:** SRC-105, SRC-106, SRC-107, SRC-108
- **Retrieved:** 2026-12-11
- **Technique:** From 28 Jan 2027 extensions go away; plans Starter (free, non-commercial), Standard ($680, CAM), Professional ($1,150, adds 3+2, turn-mill, nesting), Enterprise ($2,250, adds 5-axis, advanced inspection). Manufacturing/Simulation Extension and Fusion for Manufacturing map to Enterprise; plain Fusion to Professional; Design Extension to Professional; monthly to Standard. Full feature matrix not published: treat current extension features as Enterprise until it is.
- **Applies to:** EXT
- **Promoted to:** not yet (catalogue `EXT-05`)

### DOC-EXT-005: Detecting availability via the API
- **URL:** SRC-103, SRC-62, SRC-111
- **Retrieved:** 2026-12-11
- **Technique:** `OperationStrategy.isGenerationAllowed` is true only if licensing and preview features allow generating that strategy; strategies come from `Operations.compatibleStrategies`. Autodesk's sample checks it before `steep_and_shallow`, implying gated strategies are listed with false (inferred). It does not cover gated features inside an op (tool orientation, tilting), so also check generation results for license errors.
- **Applies to:** EXT, MCP
- **Promoted to:** not yet (catalogue `EXT-06`)

### DOC-EXT-006: Extension operations on a seat without the extension
- **URL:** SRC-109, SRC-110, SRC-111, SRC-112
- **Retrieved:** 2026-12-11
- **Technique:** File opens; extension operations cannot be edited or regenerated; existing toolpaths can still be posted; protect them so model changes don't mark them out of date. Known bug (staff-confirmed again Feb 2026): ops edited during an extension session can fail on a base seat with "Your license does not allow generating operations using 'Tool Orientation'"; staff fix was Compare and Edit → Tool Orientation = No → set as default; otherwise recreate. Regenerate shared files/templates on the lowest seat before relying on them.
- **Applies to:** EXT, SETUP, POST
- **Promoted to:** not yet (catalogue `EXT-07`, `EXT-08`)

## Everything else

The remaining areas are covered in the catalogue and can be promoted directly from there:
SETUP (`SET-`, `STK-`, `HGT-`), 2D (`TP2-01`..`TP2-15`), 3D (`TP3-01`..`TP3-17`), multi-axis (`MAX-`),
HOLE (`DRL-`), common passes (`PAS-`), POST/MACHINE (`MCH-`), probing (`PRB-`), CAD (`CAD-`),
versions (`VER-`).
