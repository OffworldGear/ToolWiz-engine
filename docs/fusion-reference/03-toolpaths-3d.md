# 3D toolpaths (TP3-)

### TP3-01 3D Adaptive Roughing — role and engagement
Constant-engagement roughing with Optimal Load as the main control. Autodesk's cutting-condition guidance: **steel** depth up to flute length, sideways step up to 20% D; **hardened steel** depth up to flute length, step 5% D; **aluminum** depth 1.5–2× D (up to flute length), step 30% (up to 50%); multi-flute cutters half or less of these steps. `[SRC-14 DOC]`

### TP3-02 3D Adaptive Roughing — geometry
Machining Boundary (bounding box, silhouette, selection, none = setup stock); Tool Containment (inside / centre / outside) + Additional Offset; Rest Machining from previous operations, file, bodies or setup stock, with Ignore Stock Less Than; Model override; Include Setup Model (on by default; turn off to cut only selected surfaces). `[SRC-14 DOC]`

### TP3-03 3D Adaptive Roughing — passes
Maximum Roughing Stepdown; **Fine Stepdown** (intermediate steps, reduces stair-step stock left for semi-finish); **Flat Area Detection** (cuts at flats/peaks, with Minimum Stepdown and Minimum Axial Engagement; may increase calculation time considerably); Order by Depth / Area; **Machine Shallow Areas** (extra Z levels; Minimum Shallow Stepdown, Maximum Shallow Stepover); **Machine Cavities** (off = outside-in only, pockets left uncut); Use Slot Clearing; Direction climb/conventional/both; Minimum Cutting Radius; Fillets. Mar 2026 `[EXT]`: Trim, Delete Passes and Leads and Links modifications for 3D Adaptive and 3D Pocket. `[SRC-14 DOC] [SRC-52 DOC]`

### TP3-04 3D Adaptive Roughing — linking
Retraction policy Full / Minimum / **Shortest path** (do not use on machines that do not linearize rapids). Stay-Down Level 0–100% (more stay-down, more calc time), Maximum Stay-Down Distance, Minimum Stay-Down Clearance, Lift Height, No-Engagement Feedrate. Ramp: Predrill, Plunge, Helix; helical ramp diameter ≈ tool diameter, minimum ramp diameter smaller. `[SRC-14 DOC]`

### TP3-05 3D Offset Roughing (formerly Pocket Clearing)
Constant-Z layers cleared from the middle outward with offset passes; transitions smoothed to a minimum radius for HSM. Minimum cutting radius, max/fine stepdown, flat area detection, ramp types (helix/zig-zag/profile; use helix or ramp for tools that cannot plunge). May 2026 improved flat area detection in 3D Pocket. `[SRC-15 DOC] [SRC-52 DOC]`

### TP3-06 Steep and Shallow `[EXT]`
Semi-finish and finish in one operation: steep areas get Z-level (contour) passes, shallow areas get Parallel or Scallop passes. Key parameters:
- **Threshold Angle** (from horizontal) splits steep/shallow; e.g. 21° makes 20° slopes shallow.
- Shallow passes: Parallel (adds Wall Clearance from steep walls) or Scallop (fewer lifts, better finish).
- Steep Stepdown Mode: Constant stepdown, or **Constant Cusp** (stepdown from tool geometry, cusp height and local slope; put each slope region in its own closed boundary).
- Cusp Height drives stepover/stepdown; Overlap Distance blends regions (example 2× stepover); Smooth Offsets; Remove Cusps at Junctions; Continuous (spiral-like, needs Scallop for shallow); Steep First ordering; Maximum Remaining Stock reorders walls.
- Avoid Flat Areas: skip flats with a ball mill, then finish flats with a flat end mill.
- Leads are arcs normal to the surface.
2026 changes: angle threshold incl. perpendicular passes (Apr); cusp-based stepdown near vertical walls and raster ordering improved (Sep); **automatic cusp-based stepdown** (Nov, v.2707). Tapered mills not meeting cusp height fixed in Mar. `[SRC-16 DOC] [SRC-17 DOC] [SRC-52 DOC] [SRC-78 BLOG]`

### TP3-07 Steep and Shallow undercuts `[EXT]`
3-axis undercuts with lollipop, disc, barrel or dovetail cutters: set Threshold Angle = 0° → **Machine Undercuts** checkbox appears under Steep Passes → set Stepdown. 5-axis undercuts with ball-nosed tools: same, plus Multi-Axis tab Primary Mode set to a non-vertical option. `[SRC-18 DOC]`

### TP3-08 Scallop
Constant-stepover finishing that follows sloping and vertical walls; most often used for rest areas, combined with contour and parallel. Stepover default 95% D minus corner radius; Limit Number of Stepovers (off = collapse to a pencil finish); **Contact Only**; slope from/to angles (Scallop for steep, Parallel for shallow); rest machining from previous ops, a tool, file, solids or setup stock; Up/Down milling for insert cutters. Smoothing reduces 3D scallop code less than planar paths. Can run in 4-axis mode (`MAX-04`). `[SRC-19 DOC] [SRC-32 DOC]`

### TP3-09 Ramp finishing
Finishes steep areas by ramping down walls instead of constant-Z steps, so the tool never leaves engagement (Autodesk notes this matters for materials like ceramics). Slope angle limits, max stepdown, Machine Shallow Areas, flat area detection, ramp settings. Jul 2026 added Machine Shallow Areas for Ramp. `[SRC-20 DOC] [SRC-52 DOC]`

### TP3-10 Horizontal
Finds flat areas and clears them with an offset path; moves past the edge of raised flats; staged multiple depths let it rough and finish. `[SRC-21 DOC]`

### TP3-11 Flat
Auto-detects flat areas; Type Offset (complex), Parallel (simple rectangular), Profile (floor-to-wall). Finishing stepover and finishing pass where floor meets walls; Pass Direction manual to avoid repeated wall touches; **Machine Over and Into Holes/Pockets** with Max Hole Size; rest machining with Detection Limit and Extension; turning off Optimize Open Pockets can avoid fixtures (adds lifts). `[SRC-22 DOC]`

### TP3-12 Morphed Spiral
Spiral generated from the selected boundary (Spiral trims to the boundary instead); smoother than Scallop on free-form/organic surfaces; **not for steep areas**. `[SRC-23 DOC]`

### TP3-13 Other 3D finishing patterns
Parallel (shallow areas, rectangular/open parts; poor on near-vertical), Contour/Z-level (near-vertical walls, consistent depth of cut), Spiral, Radial, Pencil (single trace in corners between non-tangent surfaces), Flow (from a flowline surface), Project, Corner. Descriptions here come from the legacy strategy list and need confirming against current reference pages before rules rely on parameters. `[SRC-24 DOC]`

### TP3-14 3D chamfers
Use **Scallop with a ball end mill**, not 2D Chamfer (doesn't apply to 3D chamfers) or Trace (can gouge): boundary = outer chamfer edges with Additional Offset −0.0003 in, **Contact Point Boundary** on, Boundary Overlap 0, tolerance 0.0001 in, stepover = 3× chamfer width. `[SRC-74 BLOG]`

### TP3-15 Blend `[EXT for 5-axis]`
Offset passes across drive surfaces from the surface boundary or chosen start/intermediate/end curves. Stepover from tool tip or **On surface** (detects undercuts). Entry/exit passes (added Jul 2026); intermediate drive curves (Mar 2026). Undercuts need lollipop, dovetail or slot tools. Recommended by Autodesk staff (with Geodesic) for grooves on curved surfaces. `[SRC-29 DOC] [SRC-52 DOC] [SRC-94 STAFF]`

### TP3-16 Geodesic `[EXT for 4/5-axis]`
Finishing of free-form surfaces and difficult undercuts with smooth paths. Patterns: Blend (between two curves, variable stepover) or Scallop (constant stepover, may have sharp corners); offset from machining boundary, surface boundary, a centre circle/line, or curves. Needs drive surfaces. Sep 2026: Straighten Cuts at Boundaries. `[SRC-28 DOC] [SRC-52 DOC]`

### TP3-17 Deburr `[EXT]`
Auto-detects edges (minimum edge angle filter) or uses selected edges; tools ball, lollipop, flat, chamfer, tapered, spot drill; 3/4/5-axis motion; edge shape, unreachable-corner handling, loops, and a contact point along the flute to spread wear. Sep 2026 removes redundant points; Nov 2026 fixed Deburr ignoring tool-axis limits. `[SRC-73 BLOG] [SRC-52 DOC]`
