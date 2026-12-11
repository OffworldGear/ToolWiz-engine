# 30 Machine awareness

The shop's machine is a Brother Speedio S500X2 (BT30, non-dual-contact on the 16k spindle option) with a CNC-C00
controller and a Brother T-200A rotary table (owner, 2026-12-11). Its ToolWiz profile is `machines/speedio_s500x2.json`;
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
- **Status:** proposed
- **Source:** practice
- **Applies when:** tall parts, long tools, or fixtures near the table edge
- **Rule:** Check that the longest tool plus holder clears the part, fixture and the spindle's Z travel at the clearance height, and that every move stays within X, Y and Z travel. Add the travel limits to `machines/speedio_s500x2.json` (not there yet) once the owner confirms them.
- **Check:** Machine simulation reports no over-travel; or, without a machine model, the hand-off states the highest Z needed and the longest tool gauge length.

### CAM-MACH-005: Rotary table limits and clearance
- **Status:** provisional
- **Source:** vendor:Brother T-200A specification (https://machinetool.global.brother/all-products/rotary-table-t-200a-t200ad, retrieved 2026-12-11); owner:2026-12-11
- **Applies when:** any setup on the T-200A
- **Rule:** Respect the table's limits from `machines/speedio_s500x2.json` (`rotary_axes`): 100 rpm (50 in high-inertia mode), 100 kg workpiece (200 kg with a support table), 280 N m clamp torque, 170 mm centre height. Cut heavy indexed operations clamped; model the table, chuck or fixture and tailstock so simulation sees them; check tool reach over the centre height with the longest tool (CAM-MACH-004).
- **Check:** Fixture on the table is modelled; Simulate with Machine (or stock simulation with the table modelled) shows no collision.

### CAM-MACH-010: Simulate with the machine when a model exists
- **Status:** provisional
- **Source:** fusion-docs:https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/GUID76F8D8EF-2725-4203-944B-B9345936DDDB.htm (catalogue SIM-04 to SIM-07)
- **Applies when:** the setup has a machine definition with kinematics
- **Rule:** Run "Simulate with Machine": it uses the machine's kinematics and post and checks machine against stock and fixture, internal collisions, axis over-travel and rapids into stock. Clear "Skip Collision Detection for Visual Stock Simulation", or collisions are not checked during the animation. Read the issues (timeline red / orange, Process Issues). If the machine has no kinematic model, use stock simulation with the fixture modelled and "Stock Simulation Improvements" on, and say so.
- **Check:** The simulation report is in the hand-off with collisions = 0.

### CAM-MACH-020: Post with the shop's post and read the code
- **Status:** provisional
- **Source:** practice
- **Applies when:** the owner asks for NC code, or a substitution is used
- **Rule:** Post with the shop's Brother post. Read the start of the program and every tool change: tool number, H and D offset numbers, spindle speed and direction, coolant, work offset, first move (a safe Z before XY). For substituted tools, check the comment names the real tool.
- **Check:** The hand-off quotes the tool-change blocks for any substituted or new tool.

## Slots for imported techniques

Machine-simulation, post and machine-definition procedures confirmed from Autodesk documentation go here, from
`sources/FUSION_DOCS.md`.
