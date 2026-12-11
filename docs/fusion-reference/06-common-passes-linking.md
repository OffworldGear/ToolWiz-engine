# Common passes and linking parameters (PAS-, LNK-)

These parameters appear on most milling toolpaths with the same meaning.

## Passes

### PAS-01 Tolerance and data starving
Tolerance = max chord deviation when linearizing splines/ellipses (3D: sum of toolpath and triangulation tolerance). Loose example .100, tight .001. Very tight tolerance → many short moves → with high feed the control **data-starves** and pauses between moves; also longer calc and larger G-code. `[SRC-01 DOC] [SRC-14 DOC]`

### PAS-02 Smoothing
Replaces collinear lines with single lines and fits arcs within the smoothing tolerance; can cut G-code size 50%+ on planar paths (less on 3D scallop). `[SRC-01 DOC] [SRC-19 DOC]`

### PAS-03 Feed Optimization
Reduces feed at corners: Maximum Directional Change, Reduced Feed Radius, Reduced Feed Distance, Reduced Feedrate, Only Inner Corners. `[SRC-01 DOC]`

### PAS-04 Stock to Leave
Positive leaves stock; zero cuts to geometry; negative cuts beyond (e.g. EDM electrode spark gap). Radial (walls) and Axial (floors) — changing radial also sets axial unless axial was entered manually; interpolated on non-vertical surfaces. Negative radial must be < tool radius; with ball/bull tools negative axial is limited by the corner radius. `[SRC-01 DOC] [SRC-14 DOC] [SRC-10 DOC]`

### PAS-05 Compensation type
In computer (Fusion offsets, no G41/G42); In control (no offset, G41/G42 output; operator sets radius); Wear (computer offset + G41/G42, wear entered negative); Inverse wear (same, wear entered positive). Control compensation applies **only to finishing passes**. Linear Lead-In Distance is where controller comp activates. `[SRC-02 DOC]`

### PAS-06 Minimum Cutting Radius
Blends inside corners so the tool is not forced into them. Leaves corner material that needs rest machining with a smaller tool; a radius equal to the tool radius can chatter. `[SRC-01 DOC] [SRC-03 DOC]`

### PAS-07 Direction
Climb / Conventional / Both ways; climb usually gives a better finish in metal but needs a rigid machine; a single direction cannot always be maintained. `[SRC-02 DOC] [SRC-14 DOC]`

### PAS-08 Repeat finishing pass / spring pass
Repeat Finishing Pass (Contour, Slot) and Repeat Passes (Bore, Circular, Thread) re-run the last finishing pass to remove stock left by tool deflection. `[SRC-02 DOC] [SRC-05 DOC] [SRC-10 DOC]`

## Linking

### LNK-01 Retraction policy
Full retract (to Retract Height), Minimum retract (lowest clear height + safe distance), **Shortest path** — do not use on machines that do not linearize G0 (simulation won't match, crash risk). `[SRC-14 DOC] [SRC-19 DOC]`

### LNK-02 High Feedrate Mode (dog-leg rapids)
Choose which rapids stay G0 and which become G1 at High Feedrate: preserve rapid, preserve axial and radial, axial only, radial only, single axis, always use high feed. Used to avoid collisions on machines whose rapids dog-leg. Allow Rapid Retract off = retracts at lead-out feed. `[SRC-01 DOC] [SRC-02 DOC]`

### LNK-03 Safe Distance and negative stock
Safe Distance is the minimum clearance on retracts **measured after stock to leave**; with negative stock to leave, increase it. `[SRC-02 DOC] [SRC-05 DOC]`

### LNK-04 Stay-down
Keep Tool Down / Maximum Stay-Down Distance (2D); adaptive adds Minimum Stay-Down Distance/Clearance and **Stay-Down Level** 0–100% (higher stays down more; use on machines that retract slowly; costs calc time), Lift Height, No-Engagement Feedrate. `[SRC-01 DOC] [SRC-14 DOC]`

### LNK-05 Leads
Horizontal lead-in/out radius, lead-in sweep angle, linear lead distance, perpendicular lead, vertical lead-in/out radius, Same as Lead-In; Lead to Center on Bore/Circular/Thread; helical leads on Thread; Leads on all finishing passes; Lead End Distance. Steep and Shallow uses arc leads normal to the surface. `[SRC-02 DOC] [SRC-09 DOC] [SRC-17 DOC]`

### LNK-06 Ramp types
Plunge Outside Stock, Zig-Zag, Predrill (needs predrill positions), Profile, Smooth Profile, Plunge, Helix. Ramping Angle, Ramp Taper Angle (conical helix, chip clearance), Maximum Ramp Stepdown (limits load on full-width ramps), Ramp Clearance Height, Helical Ramp Diameter (ideal overlaps tool centre: ~1.8×D in 2D Pocket, ~1×D in 3D Adaptive; too large leaves a boss), Minimum Ramp Diameter (smaller → poor chip evacuation, breakage risk). Entry Positions pick where the tool enters. `[SRC-01 DOC] [SRC-03 DOC] [SRC-14 DOC]`

### LNK-07 Editing leads and links after generation `[EXT]`
Toolpath modifications edit leads/links and reduce retracts directly in the canvas, associatively; Trim, Delete Passes and Leads and Links for 3D Adaptive and 3D Pocket since Mar 2026. Fusion highlights candidate faces in red after a model change creates ambiguous selections (Nov 2026). `[SRC-80 BLOG] [SRC-52 DOC] [SRC-78 BLOG]`

### LNK-08 Cycle-time levers (Autodesk community spotlight)
Turn on Show Operation Machining Time; drive operations from tool presets for bulk edits; raise ramp/plunge feeds where safe (e.g. chamfer ops plunging in air); lower 2D Adaptive ramp clearance height; pre-drill pockets/slots. `[SRC-75 BLOG]`
