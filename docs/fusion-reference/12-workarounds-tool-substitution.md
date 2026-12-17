# Creative workarounds and tool substitution (WRK-)

Fusion only offers a toolpath what its tool-type and geometry rules allow. Sometimes the right move is
to describe the physical tool to Fusion as a different, compatible tool type (or to drive a toolpath
with unusual geometry) and then prove the result in simulation.

**Safety contract for every WRK entry.** A substitution changes what Fusion *believes* about the
tool, so Fusion's own gouge and collision checks are only as good as that description. A rule that
uses a WRK technique must:
1. Model every part of the real tool that can touch the part (cutting head, neck, shank steps,
   holder) in the substitute definition, using the Shaft tab for stepped necks (`TL-07`).
2. Run Simulate (with Machine where available) with collision checks on, and compare stock to model.
3. Check the posted code for the axis moves you expect (a tool "called" a keyseat cutter still
   gets whatever compensation, lead and retract moves the toolpath generates).
4. Record the tool number/description so the operator loads the real tool, not the declared type.

Status per entry: **DOC/STAFF-backed** = Autodesk documented or an Autodesk employee proposed it;
**COMM** = community technique, a lead until proven.

### WRK-01 Undercut / internal groove with a non-standard cutter declared as a Slot Mill (STAFF-backed)
Any disc-shaped cutter (keyseat, T-slot, woodruff, slitting saw, and by extension a single-profile
thread mill used to cut a relief groove) can be defined as a **Slot Mill**: head diameter and
thickness on the Cutter tab, neck diameter/length and the larger shank on the **Shaft** tab. Autodesk
staff told a user to create a 200 mm saw as a Slot Mill. In the slot-mill undercut thread, setting
**shoulder length = flute length** and defining two shank sections fixed the
"Cylinder must have smaller radius than top of cone" error and produced a correct 3D Contour.
Typical toolpaths: 3D Contour on the undercut faces, 2D Contour on the groove edge (as in the keyhole
case), Blend (lists slot tools for undercuts), Steep & Shallow with Machine Undercuts `[EXT]` (lists
disc tools).
`[SRC-92 STAFF] [SRC-90 STAFF+COMM] [SRC-95 COMM] [SRC-29 DOC] [SRC-18 DOC]`
- **This is the user's "thread mill as keyseat cutter" case.** Fusion's Thread toolpath only makes helices; to cut a plain relief/undercut with a thread mill, define a second tool record as a Slot Mill using the thread mill's tooth OD as cutting diameter, tooth width as cutting thickness, and its neck as the shaft, then cut with 2D Contour or 3D Contour at the groove depth. Whether Circular/Bore accept a Slot Mill is not documented; test it. Status: a derivation from WRK-01, not an Autodesk tip; prove in simulation before trusting.

### WRK-02 Keyhole / T-slot cutters (COMM)
Defined as Slot Mill (head + neck; fat shank on the Shank/Shaft tab so simulation catches shank hits). Sequence: rough the slot with a normal end mill (3D Contour, profile ramp), cut the undercut with 3D Contour selecting undercut faces as faces to touch, open wide ends with Bore, then 2D Contour on the lower contour with leads off. For dog-leg keyholes, project the slot bottom to a sketch, draw arc-centre lines, and use **Trace** (check direction, both ways, repeat passes, leads off). Gotchas: set vertical lead radius to 0 on 3D Contour, turn leads off on 2D/Trace or they notch the slot wall, match slot width to cutter size. `[SRC-95 COMM]`

### WRK-03 Back chamfer / back deburr (STAFF-backed)
Use **2D Contour** with the tool defined so the chamfer geometry is right, and offset the cut with **Stock to Leave expressions** (radial and axial) computed from tool diameter, tip diameter, taper angle, chamfer width and tip offset (Autodesk's community manager posted the formulas; save them as a "Back-Deburring" template). Exit is the hazard: 2D Contour has no lead-to-centre, so set a horizontal lead with a 135° sweep, or use Trace (accepts form tools, no lead-to-centre). Circular has lead-to-centre but rejects form tools. Simulate every time (Autodesk PM warning). `[SRC-91 STAFF]`

### WRK-04 Chamfer mill / spot drill in 3D toolpaths (STAFF)
3D Adaptive/Parallel reject a chamfer mill or spot drill with a **0 tip diameter** ("Invalid tool type for milling"). Give the tip a tiny non-zero diameter (e.g. 0.025 mm / 0.001 in) or define it as a Tapered Mill; a near-zero tip on a tapered mill can make calculation very slow. `[SRC-93 STAFF]`

### WRK-05 Saw blades and angle heads (STAFF)
Library tools always have their axis on Z. Define the saw as a Slot Mill and present it at the needed angle with Tool Orientation; angle-head (aggregate) output needs a post modification. `[SRC-92 STAFF]`

### WRK-06 Form tools in 3D (DOC)
Form mills work in most 2D/3D strategies, but 3D toolpaths are computed with an approximated end mill while simulation shows the true form. For 3D shapes, prefer a standard tool type that matches the cutting envelope, or confirm with simulation. `[SRC-47 DOC]`

### WRK-07 3D chamfers with a ball mill (BLOG)
Scallop + ball end mill + Contact Point Boundary, as in `TP3-14`. `[SRC-74 BLOG]`

### WRK-08 Grooves on curved surfaces (STAFF)
For an O-ring groove that wraps a curved surface, Autodesk staff recommended 3D Blend or Geodesic rather than 3D Contour/Parallel. `[SRC-94 STAFF]`

### WRK-09 Rest machining with a "previous tool" that never existed
2D toolpaths' Rest Machining asks only for a previous tool's diameter and corner radius (plus taper/shoulder on 2D Adaptive), so you can enter a hypothetical tool to confine cutting to corners or leftover regions without a real prior operation. Documented parameter; the use as a confinement trick is a derivation, not an Autodesk tip. `[SRC-01 DOC] [SRC-02 DOC]`

### WRK-10 Compensation radius allowance for tool substitutes
2D Contour's Compensation Radius Allowance lets any tool from the programmed radius up to radius + allowance be used safely, so one program can cover reground or substitute tools. `[SRC-02 DOC]`

## Open leads to verify (not yet sourced)
- Lollipop vs slot-mill definitions for back-side features in Circular/Bore.
- Whether Thread (helical) accepts a Slot Mill definition to make a single-profile groove with pitch 0.
- Dovetail tool in 2D Contour for dovetail walls (check heights: the widest point is below the tool tip reference).
