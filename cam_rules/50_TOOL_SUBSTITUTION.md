# 50 Tool substitution: telling Fusion it is a different tool

Sometimes the right tool for a feature is not supported by the toolpath that would cut it. A machinist then declares
the tool to Fusion as another type whose toolpath does what is needed. Example from the owner: an undercut cut with a
thread mill, programmed as a keyseat (slot mill) because no thread-mill toolpath makes a plain groove.

This works and saves real time, but it removes Fusion's protection: Fusion checks gouges, holder clearance and
simulation against the **declared** geometry, and ToolWiz computes feeds for the **declared** type. Every substitution
therefore follows the general rules below, and then the specific pattern's checks.

## Terms

- **Real tool:** what is in the holder.
- **Declared tool:** the Fusion tool record the operation uses.
- **Cutting profile:** the part of the tool that touches finished surfaces.
- **Envelope:** everything else that could touch stock, part or fixture (neck, shank, holder).

## General rules (every substitution)

### CAM-SUB-001: Substitute only when no native path does the job
- **Status:** provisional
- **Source:** owner:2026-12-11 (substitution as a deliberate technique); practice
- **Applies when:** considering any substitution
- **Rule:** First check whether a native option exists: the real tool's own type in another operation, a Form Mill tool with the real profile (CAM-SUB-004), or a different strategy. Substitute only when none gives the needed path. Record why in the plan.
- **Why:** Each substitution moves checks from Fusion to the agent and the operator.
- **Check:** The plan names the native options tried and why each failed.

### CAM-SUB-002: Declared cutting profile equals the real one where it cuts
- **Status:** provisional
- **Source:** practice
- **Applies when:** every substitution
- **Rule:** Where the declared tool cuts finished surfaces, its profile must equal the real tool's: same cutting diameter, same edge position in Z, same corner shape at the surfaces that matter. Where it differs (for example a V-shaped thread-mill tooth declared as a flat-bottom slot mill), the finished shape will differ: model the real result and confirm the owner accepts it.
- **Why:** The toolpath is computed for the declared shape; the part gets the real shape.
- **Check:** A sketch or section of the real tool over the declared tool at the feature, in the hand-off.

### CAM-SUB-003: Declared envelope is never smaller than the real one
- **Status:** provisional
- **Source:** practice
- **Applies when:** every substitution
- **Rule:** Neck diameter, neck length, shank, overall length, stickout and holder in the declared record must be at least as large as the real tool's everywhere they could touch something. If the declared type cannot carry the real neck (for example no neck field), make its shank or holder geometry larger to cover it.
- **Why:** Fusion's collision checks only see the declared envelope; a thin declared neck hides a real collision.
- **Check:** Side-by-side dimensions of real and declared tools in the plan; every envelope dimension declared >= real.

### CAM-SUB-004: Verify with the real shape (Form Mill)
- **Status:** provisional
- **Source:** fusion-docs:https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/FORM-MILL-OVERVIEW.htm (form mill: half-profile sketch revolved; works with most 2D and 3D strategies; the path is computed from an approximated end mill but simulation shows the form)
- **Applies when:** every substitution, before hand-off
- **Rule:** Build a Form Mill tool from a half-profile sketch of the real tool (cutting teeth, neck, shank). Duplicate the substituted operation, switch the copy to the Form Mill tool without regenerating changes to the path where Fusion allows, or regenerate and compare, then run Simulate with stock and collisions on. Keep the copy suppressed and label it "VERIFY ONLY - do not post". If the Form Mill itself can drive the needed operation, prefer it over the substitution.
- **Why:** This is the only way to see the real tool against the stock inside Fusion.
- **Check:** Simulation report for the verify copy: no collisions, no gouges, removed material matches the plan.

### CAM-SUB-005: The posted tool is the real tool
- **Status:** provisional
- **Source:** practice
- **Applies when:** every substitution
- **Rule:** The declared record uses the real tool's number, length offset and diameter offset numbers, and its description starts with `SUB:` and names the real tool, e.g. `SUB: Thread mill T22 3/8-16 single-form, declared as slot mill`. The tool's Z reference (tip / compensation point / tip offset) is set so the programmed Z is where the operator's tool-length offset puts the real tool.
- **Why:** The machine knows only the tool number and offsets; the operator must see what the program really expects.
- **Check:** Posted code: tool-change block has the real T, H and D numbers and the `SUB:` comment; first cutting Z matches the plan.

### CAM-SUB-006: Feeds and speeds come from the real tool
- **Status:** provisional
- **Source:** repo:docs/SETUP_ADVISOR.md (operation kind follows the Fusion tool type); practice
- **Applies when:** every substitution
- **Rule:** Use the real tool maker's data for chip load, speed and engagement. ToolWiz and the Setup Advisor classify by the declared Fusion type, so their numbers for a substituted op are for the wrong tool: do not apply an advisor plan to a `SUB:` operation, and say so in the hand-off. Reduce from the maker's slotting or threading data when the substituted path loads more teeth or more width than the real tool's normal use.
- **Why:** A thread mill's teeth are weaker than a keyseat cutter's; feeding it as a keyseat breaks it.
- **Check:** The op's speed and feed cite the real tool's data; no advisor plan applied.

### CAM-SUB-007: Direction, rotation and coolant follow the real tool
- **Status:** provisional
- **Source:** practice
- **Applies when:** every substitution
- **Rule:** Spindle direction matches the real tool's hand of cut; climb or conventional is chosen for the real tool; coolant and through-spindle settings match the real tool.
- **Check:** Posted M03/M04 and coolant codes match the real tool.

### CAM-SUB-008: Library and documentation
- **Status:** provisional
- **Source:** repo:cam_rules/40_TOOLING_CAPABILITY.md (CAM-TOOL-007, CAM-TOOL-020)
- **Applies when:** a substitution is used more than once
- **Rule:** Store the declared record in the master library next to the real tool, with the `SUB:` description, so it is reused rather than re-invented. Never overwrite the real tool's record with the declared one. Log the first use of each substitution pattern in `LESSONS_LEARNED.md`, and promote its pattern below to `vetted` after a good cut.
- **Check:** Master library holds both records; lessons log has the entry.

## Patterns

Each pattern names the real tool, the declared type, the toolpath it enables, and its own extra checks. Add new patterns
at the end with the next ID.

### CAM-SUB-101: Thread mill declared as slot mill (keyseat) for an undercut or groove
- **Status:** proposed
- **Source:** owner:2026-12-11 (example given by the owner); fusion-docs:https://forums.autodesk.com/t5/fusion-manufacture/saw-blade-problem/td-p/12515148 (Autodesk staff: disc cutters defined as Slot Mill; catalogue WRK-01, WRK-02)
- **Applies when:** an internal or external undercut / relief groove that a thread mill can reach and no slot mill on hand fits
- **Rule:** Declare a Slot Mill with: cutting diameter = the thread mill's tooth tip diameter; cutting width (flute length) = the tooth width at the depth that matters (a single-form tooth is V-shaped: the groove floor is not flat); neck diameter and length = the thread mill's real neck (never declared smaller, CAM-SUB-003); Z reference at the tooth's tip line. Build the Slot Mill as Autodesk staff describe for disc cutters: head diameter and thickness on the Cutter tab, the neck and the larger shank as stepped sections on the Shaft tab, and shoulder length = flute length (this avoids the "Cylinder must have smaller radius than top of cone" error). Program with 2D Contour (groove edge), 3D Contour (undercut faces), Blend, or Steep and Shallow with Machine Undercuts, at the groove height, with a radial lead-in (no plunge into the wall) and the radial depth per pass from the thread mill maker.
- **Why:** A thread mill's profile cutter can cut a groove; the Thread operation cannot make one.
- **Check:** CAM-SUB-002 section shows the groove shape the V-tooth makes; Form Mill verify (CAM-SUB-004); real tool's neck clears the bore entry; radial passes small enough for thread-mill teeth.

### CAM-SUB-102: High-feed mill declared as a bull nose with the programming radius
- **Status:** proposed
- **Source:** practice (tool makers publish a "programming radius" for high-feed geometries); owner's high-feed plans in repo:docs/STRATEGY_DEFINITIONS.md
- **Applies when:** a high-feed end mill whose Fusion record would otherwise be a flat end mill
- **Rule:** Declare it as a Bull Nose end mill with the maker's programming radius and the maker's maximum depth of cut as flute length. Expect leftover material at walls and floors equal to the difference between the real profile and the programming radius (the maker gives it); leave at least that much as stock.
- **Check:** Stock to leave >= the maker's leftover; finishing pass planned to remove it.

### CAM-SUB-103: Spot drill or chamfer drill declared as a chamfer mill
- **Status:** proposed
- **Source:** practice
- **Applies when:** chamfering edges or engraving with a spot drill
- **Rule:** Declare a Chamfer Mill with the spot drill's included angle, a tip diameter of 0 (or the real web / flat), and the real shank. Use 2D Chamfer, Trace or Engrave. Keep the chamfer depth inside the angled flank (never into the shank step).
- **Check:** Chamfer width plus tip offset below the flank length; edge op has a lead-in (CAM-SETUP-013).

### CAM-SUB-104: Face mill or insert cutter declared as an end mill with its effective corner
- **Status:** proposed
- **Source:** practice
- **Applies when:** a face mill or indexable cutter is not in the library as its own type
- **Rule:** Declare a Face Mill if available; otherwise a Bull Nose with the insert's corner radius and the body diameter, flute length = maximum depth of cut. Never use it in a path that plunges or ramps beyond the maker's ramp angle.
- **Check:** Ramp angle at or below the maker's; no plunge moves.

### CAM-SUB-105: Ball end mill on a long neck declared as a lollipop
- **Status:** proposed
- **Source:** practice
- **Applies when:** a back-side undercut reached with a ball end mill whose neck is smaller than the ball
- **Rule:** Only when the neck really is smaller than the ball diameter. Declare a Lollipop with the ball diameter and the real neck; otherwise the substitution is invalid.
- **Check:** Neck diameter < ball diameter on the real tool; Form Mill verify.

### CAM-SUB-106: Back chamfer with 2D Contour and stock-to-leave expressions
- **Status:** provisional
- **Source:** fusion-docs:https://forums.autodesk.com/t5/fusion-manufacture-forum/back-chamfer-how-to/m-p/11797536 (Autodesk staff; catalogue WRK-03)
- **Applies when:** chamfering the underside of an edge with a back-chamfer (undercut chamfer) tool
- **Rule:** Use 2D Contour with the back-chamfer tool and drive the cut position with radial and axial Stock to Leave expressions built from tool diameter, tip diameter, taper angle, chamfer width and tip offset; save the op as a template once proven. 2D Contour has no lead-to-centre, so use a horizontal lead with a 135 deg sweep; Circular has lead-to-centre but rejects form tools.
- **Why:** No native back-chamfer operation exists; this is the documented staff workaround.
- **Check:** Simulate with collisions on; the tool body clears the hole on entry and exit; chamfer width measured on the simulated stock.

### CAM-SUB-107: Tools always point along Z; side-cutting needs Tool Orientation
- **Status:** provisional
- **Source:** fusion-docs:https://forums.autodesk.com/t5/fusion-manufacture/saw-blade-problem/td-p/12515148 (Autodesk staff; catalogue TL-08, WRK-05)
- **Applies when:** a cutter whose real axis is not the spindle axis (angle heads), or a blade defined in its own plane
- **Rule:** Library tools cannot be defined with the shaft in the blade plane. Define the cutter on the Z axis (usually as a Slot Mill) and present it with the op's Tool Orientation; angle heads need post changes and the owner's sign-off.
- **Check:** Posted code and machine simulation reviewed by the owner before any angle-head use.

## Slots for imported techniques

Substitution techniques found in Autodesk forums, blogs, AskFusion videos or the owner's Antigravity skills go here
as new patterns (`proposed` until a good cut), from `sources/FUSION_DOCS.md` and `sources/ANTIGRAVITY_IMPORT.md`.
