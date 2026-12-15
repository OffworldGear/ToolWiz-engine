# 30 Machine awareness

The shop's machine is a Brother Speedio S500X2 (BT30, non-dual-contact on the 16k spindle option) with a CNC-C00
controller (simultaneous 4-axis, High Accuracy, Sub-micron and G54.2 options installed; metric only), a 16k
non-dual-contact spindle (16,000 rpm max), and a Brother
T-200A rotary table on the A axis, right side of the table (owner, 2026-12-11). Facts from the shop's Brother manuals,
machine backup and post are in `sources/BROTHER_S500X2_T200A.md`. Its ToolWiz profile is `machines/speedio_s500x2.json`;
read limits from there, not from memory.

### CAM-MACH-001: Every setup names its machine
- **Status:** provisional
- **Source:** practice
- **Applies when:** creating a setup
- **Rule:** Assign the Fusion machine definition for the machine the part will run on, with the shop's post. If the document has no machine definition, say so in the hand-off; machine simulation and travel checks are then not done.
- **Why:** Machine simulation, rapid moves, travel limits and the post all depend on it.
- **Check:** Setup > Machine is set; the hand-off names it.

### CAM-MACH-002: Respect the spindle and feed limits
- **Status:** vetted
- **Source:** repo:machines/speedio_s500x2.json; repo:docs/SETUP_ADVISOR.md (STOP `rpm_over_machine`)
- **Applies when:** setting speeds and feeds
- **Rule:** Spindle speed never above the installed spindle's `max_rpm` (16,000 on the 16k option); cutting feed never above `max_cutting_feed_mm_min`. Spindle power on the 16k option is low (5.1 kW continuous, 40 N m only up to about 4,500 rpm): heavy cuts with large tools at low rpm are torque-limited, so let ToolWiz check power.
- **Check:** No `rpm_over_machine` finding; ToolWiz shows the cut feasible on the selected spindle option.

### CAM-MACH-003: BT30 means light, fast cuts
- **Status:** provisional
- **Source:** repo:docs/MACHINE_PROFILES.md (BT30 single-contact holder stiffness estimate); repo:docs/PHYSICS_VS_CHARTS_STUDY.md (charts break a machine limit in half the groups above 1/8 in, mostly spindle power)
- **Applies when:** choosing strategies and tools
- **Rule:** Favour strategies that use the Speedio's acceleration and feed (adaptive, high-feed tools where charted, slotting at modest depth) over heavy, slow, high-torque cuts. Treat vendor chart numbers above 1/8 in as possibly beyond the machine until ToolWiz checks them.
- **Check:** ToolWiz's limiting constraint is stated per roughing op.

### CAM-MACH-004: Travel limits and tool reach in the machine
- **Status:** provisional
- **Source:** repo:cam_rules/sources/BROTHER_S500X2_T200A.md (SX2 advanced manual 2.3.2 and p.3-24)
- **Applies when:** tall parts, long tools, fixtures near the table edge, and every rotary setup
- **Rule:** Every move stays within X 500 (+-250) / Y 400 (+-200) / Z 300 mm. Tools fit the 21-tool magazine: length L1 <= 160 mm, L2 <= 145 mm, diameter <= 40 mm, neighbour-pocket and mass limits by spindle option (`tool_magazine` in the machine profile). Pockets 20 (probe) and 21 (master gauge) are taken. The longest tool plus holder must clear part, fixture and rotary centre height at the clearance height.
- **Check:** Machine simulation reports no over-travel; or, without a machine model, the hand-off states the X/Y extents, the highest Z needed and the longest tool's gauge length against these limits.

### CAM-MACH-005: Rotary table limits and clearance
- **Status:** provisional
- **Source:** vendor:Brother T-200A specification (https://machinetool.global.brother/all-products/rotary-table-t-200a-t200ad, retrieved 2026-12-11); repo:cam_rules/sources/BROTHER_S500X2_T200A.md (T-200A catalog); owner:2026-12-11
- **Applies when:** any setup on the T-200A
- **Rule:** The rotary is the A axis, parallel to X. Respect its limits from `machines/speedio_s500x2.json` (`rotary_axes`): 100 rpm (50 in high-inertia mode), 100 kg workpiece (200 kg with a support table), work inertia 1.0 kg m2, unbalance 5.0 kg m, 170 mm centre height. Clamp torque is 280 N m on Brother's web page and 480 N m in the catalog on the shop PC: plan with 280 until resolved. Cut indexed operations clamped; run unclamped only for light cuts. Model the table, chuck or fixture and tailstock so simulation sees them, and enter heavy fixtures in user parameter 0125 (table load weight).
- **Check:** Fixture on the table is modelled; Simulate with Machine (or stock simulation with the table modelled) shows no collision.

### CAM-MACH-006: A-axis clamp codes and indexing on the C00
- **Status:** provisional
- **Source:** repo:cam_rules/sources/BROTHER_S500X2_T200A.md (NC Programming manual 12.5.2 to 12.5.4; OWG post lines ~2109-2135)
- **Applies when:** any posted program that moves A
- **Rule:** M442 unclamps A and turns automatic clamping off until M443; M443 clamps and turns it back on. Never put an A move in the same block as M442 or M443 (alarm). For indexed work leave clamping automatic (the control clamps around each A move; every clamp / unclamp forces an exact stop, about 1 s per 180 deg index). For simultaneous cuts the post emits M442 before and M443 after. Shop practice before an A move: `G91 G28 Z0`, then approach the angle in +A from 2 deg below (unidirectional); the reason given (backlash) is unverified, so keep it as the shop's habit.
- **Check:** Posted code: no A in an M442/M443 block; Z retract before each index; M443 after any simultaneous section.

### CAM-MACH-007: Simultaneous 4-axis output limits
- **Status:** provisional
- **Source:** owner:2026-12-14 (4-axis option ON); repo:cam_rules/sources/BROTHER_S500X2_T200A.md (NC Programming manual 3.3.1, 3.3.2.5, 9.1.3)
- **Applies when:** simultaneous XYZA toolpaths
- **Rule:** The C00 accepts 3 linear axes plus one additional axis per G01 block (two rotary axes in one block alarm); rotary feed is deg/min. With inverse-time feed (G93) the control rejects helical, spiral, conical and circle-cutting moves, so the post must linearise arcs in those sections. The post has no TCP for the A axis. The simultaneous 4-axis option is on (owner, 2026-12-14); still air-cut the first simultaneous program before a real job.
- **Check:** Posted simultaneous sections contain no G02/G03 under G93; the first program was air-cut.

### CAM-MACH-008: Rotary work offsets (G54.2)
- **Status:** provisional
- **Source:** owner:2026-12-11 (G54.2 is on); repo:cam_rules/sources/BROTHER_S500X2_T200A.md (C00 Rotary Fixture Offset Function ch.12-14; Calibration_Macros README; post lines 522-531, 2212-2217)
- **Applies when:** rotary setups whose work zero must follow the A rotation
- **Rule:** The G54.2 rotary fixture offset option is installed (owner, 2026-12-11). Use the shop convention: centre of rotation stored in G58, `G54.2 Pn` (P1 to P8) on its own line after the work offset, cancelled with `G54.2 P0` at the end of each section (the post does this). Choose the WCS option "G5x + G54.2 Pn" in the post.
- **Check:** Posted code shows the G5x / G54.2 Pn pair and the P0 cancel.

### CAM-MACH-010: Simulate with the machine when a model exists
- **Status:** provisional
- **Source:** fusion-docs:https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/GUID76F8D8EF-2725-4203-944B-B9345936DDDB.htm (catalogue SIM-04 to SIM-07)
- **Applies when:** the setup has a machine definition with kinematics
- **Rule:** Run "Simulate with Machine": it uses the machine's kinematics and post and checks machine against stock and fixture, internal collisions, axis over-travel and rapids into stock. Clear "Skip Collision Detection for Visual Stock Simulation", or collisions are not checked during the animation. Read the issues (timeline red / orange, Process Issues). If the machine has no kinematic model, use stock simulation with the fixture modelled and "Stock Simulation Improvements" on, and say so.
- **Check:** The simulation report is in the hand-off with collisions = 0.

### CAM-MACH-011: Simulate with a Machine Definition built on "SpeedioWithRotary"
- **Status:** vetted
- **Source:** owner:2026-12-14 (picked "Speedio S500X2 T200A"); repo:cam_rules/sources/FUSION_MACHINE_DEFINITIONS.md; owner:2026-12-11 (rotary on the right, correct in the Fusion model); owner:2026-12-14 ("SpeedioWithRotary" is the intended simulation model); repo:cam_rules/sources/POST_GUIDE_AND_UNITS.md (guide 1.5.3, 9.1)
- **Applies when:** every setup for the Speedio
- **Rule:** Assign a Machine Definition for the S500X2 with the T-200A, built on the owner's Fusion design "SpeedioWithRotary" (rotary on the right side of the table facing the machine), with the A axis in its kinematics. Do not post from "Generic 3-axis". The definitions are in the owner's cloud machine library (local library empty). The reference definition is **"Speedio S500X2 T200A"** in the owner's cloud machine library (owner, 2026-12-14). All 15 production setups already use a document copy of it. It still needs the fixes in `sources/MACHINE_DEFINITION_FIXES.md` (spindle 16,000 rpm, 21-tool limits, inverse-time feed for simultaneous A, one current post, riser attach); until they are made, say which are missing in the hand-off. Do not use the other Brother definitions in the library. Place the part with the setup's Part Attach Point and Table Attach Point.
- **Check:** Setup > Machine is "Speedio S500X2 T200A" and it shows the A axis.

### CAM-MACH-013: Rotary axis from the Machine Definition, not the post property
- **Status:** provisional
- **Source:** repo:cam_rules/sources/POST_GUIDE_AND_UNITS.md (guide 9.1, 8.7; OWG post lines 682-704)
- **Applies when:** any 4-axis work that should be simulation-aware
- **Rule:** Autodesk: a rotary axis defined by a post property cannot be used with machine simulation. In the OWG post the `hasAAxis` path calls setMachineConfiguration and errors when a CAM machine is also set. So: `hasAAxis` off, A axis defined in the Machine Definition. With a received definition the post skips its own feed-mode setup, so set the multi-axis feed mode (degrees per minute or inverse time) on the definition's Multi-Axis tab. If inverse time is chosen, the C00 rejects arcs under G93, so arcs in simultaneous sections must be linearised (CAM-MACH-007).
- **Check:** Post properties show `hasAAxis` off; the definition's Multi-Axis tab names the feed mode; no G02 / G03 under G93 in the posted code.

### CAM-MACH-015: The definition must match the machine before simulation counts
- **Status:** provisional
- **Source:** repo:cam_rules/sources/FUSION_MACHINE_DEFINITIONS.md; repo:cam_rules/sources/POST_GUIDE_AND_UNITS.md (guide 8.7)
- **Applies when:** creating or using a Speedio Machine Definition
- **Rule:** The definition must have: A along X with its pivot on the real rotary centreline (the design puts it on the table's Y centreline, 220 mm above the table top), travels X 500 / Y 400 / Z 300, spindle 16,000 rpm, 21 tools with L1 <= 160 mm, the current OWG post (v3_8_6), and the fixture parts that rotate with A attached under A. With TCP off, the multi-axis feed mode must be degrees per minute or inverse time, never "programmed feedrate"; the proposed setting for the reference definition is inverse time (arcs then linearised, CAM-MACH-007). Fixture parts that do not ride on the rotary (the zero-point riser) must not be attached under A. Mismatches are reported, not silently accepted.
- **Check:** A one-line comparison of the definition against this list in the hand-off.

### CAM-MACH-016: Every 4-axis setup names the machine; one post for all setups
- **Status:** vetted
- **Source:** repo:cam_rules/sources/MACHINE_DEFINITION_FIXES.md (update 2026-12-14: the older 4axisTest rotary programs had no machine selected and used hasAAxis on, so they were never machine-simulated; setups and programs use six different posts)
- **Applies when:** any setup using the A axis, and every NC program
- **Rule:** A setup that moves A names the reference definition (CAM-MACH-011) and posts with `hasAAxis` off (CAM-MACH-013). Programs use the one current post (v3_8_6, CAM-MACH-020); a program posted with another post is flagged in the hand-off.
- **Check:** For each setup: machine named, `hasAAxis` off, post name = the current post.

### CAM-MACH-014: Metric output for the Brother
- **Status:** vetted
- **Source:** owner:2026-12-14 ("Machine runs metric only"); repo:cam_rules/sources/POST_GUIDE_AND_UNITS.md (guide 1.5.1, 5.2.1)
- **Applies when:** every post for the Speedio
- **Rule:** Output is always millimetres (G21). Either the post forces `unit = MM` in onOpen, or the Post dialog's unit is checked as mm every time (it defaults to the model's unit and can be overridden). Numeric post properties are unitless unless declared spatial, so properties such as `safeProbeFeedrate` and `toolBreakageTolerance` must be entered in mm.
- **Check:** First lines of the posted program show G21; no inch values in properties.

### CAM-MACH-012: The laser tool setter is not in the model
- **Status:** vetted
- **Source:** owner:2026-12-11 ("I have not modeled the laser tool setter in the machine model which is in the back left corner")
- **Applies when:** any setup with fixtures, stock or moves near the back-left corner of the table, and every rapid at low Z there
- **Rule:** Machine simulation cannot see the Blum laser tool setter in the back-left corner. Keep the part, fixtures and tool moves clear of that corner, or model the setter as a fixture body in the setup until it is added to the machine model. Say in the hand-off whether any move comes near it.
- **Check:** The hand-off states the minimum distance of fixtures and moves from the back-left corner, or that the setter was modelled as a fixture.

### CAM-MACH-020: Post with the shop's post and read the code
- **Status:** provisional
- **Source:** owner:2026-12-14 (v3_8_6 in use; Blum laser and Z-Nano updates untested); practice; repo:cam_rules/sources/BROTHER_S500X2_T200A.md (post section 7)
- **Applies when:** the owner asks for NC code, or a substitution is used
- **Rule:** In post edits, convert real dimensions with `toPreciseUnit()` (25.4 mm/in), never `toUnit()` (25 mm/in, guide 3.3.1). Post with the shop's current Brother post, v3_8_6 (owner, 2026-12-14). The owner named `C:\Users\matti\OneDrive\CNC\Brother\PostProcessors`, but the v3_8_6 file was found in `C:\Users\matti\OneDrive\SoftwareDevelopment\fusion-360-post-processors-EdWildgoose-`, next to a newer v3_8_7 (2026-12-13): confirm with the owner which file is current before posting. Its latest updates to the Blum laser and Z-Nano tool-measurement functions are **untested**: treat any tool-setting or tool-measurement blocks they output as unverified, read them by eye, and run them on the machine only when the owner says so. The facts below were read from the older v3_3 in "LatestOWGPost-USE THIS" on the shop PC; recheck them against v3_8_6. It needs user parameters 0039 and 0053 on; tool change is one `G100 T.. X Y G43 Z H D S M3` block; G49 is only output after a `G91 G28 Z0` retract (else alarm SM4054); M298 smoothing level is chosen from stock to leave. Read the start of the program and every tool change: tool number, H and D offset numbers, spindle speed and direction, coolant, work offset, first move (a safe Z before XY). For substituted tools, check the comment names the real tool.
- **Check:** The hand-off quotes the tool-change blocks for any substituted or new tool.

## Slots for imported techniques

Machine-simulation, post and machine-definition procedures confirmed from Autodesk documentation go here, from
`sources/FUSION_DOCS.md`.
