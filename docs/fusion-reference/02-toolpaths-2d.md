# 2D toolpaths (TP2-)

Shared parameters (tolerance, smoothing, feed optimization, stock to leave, compensation, linking,
ramps) are in `06-common-passes-linking.md`. Entries below list what is specific to each strategy.

### TP2-01 2D Adaptive Clearing — when to use
Adaptive HSM roughing of pockets, open pockets and around bosses. Maintains a maximum engagement (**Optimal Load**) by varying stepover; Autodesk claims ~40% faster removal and allows deeper stepdowns than legacy 2D Pocket. `[SRC-01 DOC]`

### TP2-02 2D Adaptive Clearing — geometry
- Pocket Selection: faces, edges or sketches. Use edges for holes or pockets inside pockets. For standing bosses, select the outer boundary and check **Stock Contours**.
- Open pockets: Extension Method = Tangent (default), Closest boundary (try next), Parallel. If chains intersect before reaching the stock boundary, calculation fails.
- Stock Contours: compute against setup stock or a selected boundary (adds lead clearance). Leave unchecked for closed pockets. Stock selection is not a containment boundary.
- Rest Machining needs previous tool diameter, corner radius, taper angle, shoulder length.
`[SRC-01 DOC]`

### TP2-03 2D Adaptive Clearing — passes
Optimal Load; Both Ways (with Optimal Load Other Way and Other Way Feedrate); **Minimum Cutting Radius** (0 forces the tool into corners; equal to tool radius can chatter; larger leaves rest material); **Use Slot Clearing** (centre slot first, then spiral out); Direction climb/conventional (not always maintainable); Multiple Depths, Use Even Stepdowns, Maximum Stepdown; Order by Depth vs Order by Area. `[SRC-01 DOC]`

### TP2-04 2D Pocket (legacy offset pocket)
Offset roughing of closed/open pockets with finishing passes. Unlike adaptive, still sees full engagement at transitions. Specific: Contour Arrows (outer CW, inner CCW for climb; click to reverse); Maximum Stepover; **Use Morphed Spiral Machining**; Allow Stepover Cusps (by default stepover is reduced to avoid cusps with corner-radius tools); Finishing Passes (number, stepover, leads on all, finish feed, repeat pass, finishing overlap); Finishing Stepdowns; **Wall Taper Angle** (not geometry-driven, wrong value damages the part); Order by Depth / Order by Step. Helical ramp diameter ideally ~1.8× tool diameter; too large leaves a centre boss; small helices hurt chip evacuation. `[SRC-03 DOC]`

### TP2-05 Face
Faces setup stock with no selection needed (use Stock Selections only for a specific area). Pass Direction (angle), Pass Extension past the boundary, Stock Offset, Stepover (default 95% of diameter minus corner radius), Direction Both Ways default, Multiple Depths, Both Sides, optional finishing step/stepdown/feed. `[SRC-04 DOC]`

### TP2-06 2D Contour — geometry
Contour selection by face, edge or sketch (a face cuts all its edges; use edges when the face has holes; the selected lower edge sets depth). Tangential Extension Distance (separate end extension). Stock Contours for clearing excess stock with multiple cuts. **Tabs** (rectangular/triangular, width, height, by distance or count, manual placement). Rest Machining (previous tool diameter/corner radius). `[SRC-02 DOC]`

### TP2-07 2D Contour — passes
- Sideways compensation Left (climb) / Right (conventional).
- Compensation type In computer / In control / Wear / Inverse wear (see `PAS-05`). **Compensation Radius Allowance** lets tools up to radius + allowance be used safely.
- Multiple finishing passes (count, stepover), leads on all finishing passes, finish feedrate, **Repeat Finishing Pass** (deflection), **Finishing Overlap** (safe to make large), **Lead End Distance** (slow before breakthrough).
- Outer Corner Mode (In computer only): roll around, keep sharp, keep sharp with loop.
- Roughing passes with max stepover/count; min/max cutting radius; multiple depths; finishing stepdowns; Finish Only at Final Depth; Rough Final; Order by Depth / Islands / Step.
- **Use Thin Wall** machines both sides of a thin wall together to reduce chatter.
- Wall Taper Angle (not geometry-driven).
- Preserve Order; Both Ways (only multiple depths on one open contour).
`[SRC-02 DOC]`

### TP2-08 2D Contour — chamfer mode
With a **chamfer tool** selected, 2D Contour gains Chamfer Width and Chamfer Tip Offset. Select sharp edges (width = final width) or the bottom edge of a modelled chamfer. Do not mix both in one operation or modelled chamfers come out double size. `[SRC-02 DOC]`

### TP2-09 2D Chamfer
Dedicated chamfer toolpath; **a tapered tool is required**. Chamfer Width (final width on sharp edges; extra offset on modelled chamfers), Tip Offset (pushes the tip past the edge), Clearance (distance from non-chamfered geometry). Select the sharp edge, or the lower edge of a modelled chamfer. Nov 2026 fixed Model override unavailable on 2D Chamfer. `[SRC-07 DOC] [SRC-52 DOC]`

### TP2-10 Slot
Cuts a centreline channel only; not an area-clearing strategy. Tool must be the slot width or smaller (example: 10 mm slot, 10 mm tool). Open or closed edges/sketches of continuous width. Backoff Distance at end of cut; Repeat Finishing Pass; Multiple Depths; Ramp Type Profile (default), Predrill, Plunge at start. `[SRC-05 DOC]`

### TP2-11 Trace
Follows selected edges or sketch curves. Axial offset (negative = deeper than the sketch plane), sideways compensation for edge selections, tool orientation for inclined flats, multiple depths. Chamfer/engrave mills are best suited. Accepts form tools (see `WRK-03`). `[SRC-06 DOC] [SRC-91 STAFF]`

### TP2-12 Engrave
For text/artwork: clears with a V (chamfer) tool and sharpens corners with the tip. **Sharp Corner Angle** sets which corners get a sharpening pass. Multiple depths with max stepdown. `[SRC-08 DOC]`

### TP2-13 Bore
Helical milling of cylindrical holes and bosses (straight or tapered faces). Selection by face or diameter range (holes, bosses, both); Select Same Diameter (associative), Only Same Hole Depth, Only Same Z Top Height, containment boundary; Order. Pitch or ramp angle (larger pitch on straight walls; finer pitch on tapers for finish). Finishing passes for same-tool rough/finish; repeat passes; lead to centre. `[SRC-10 DOC]`

### TP2-14 Circular
Mills straight-walled cylindrical holes/bosses with discrete circular passes; ramps on and off each pass and does **not** stay in contact like Bore. Same selection filters as Bore. Multiple Passes (stepover default 95% of diameter less corner radius), multiple depths, lead to centre. Circular does **not** accept form tools. `[SRC-11 DOC] [SRC-91 STAFF]`

### TP2-15 Thread milling
- Definition Method: Manual, **Automatic** (detects Fusion modelled threads), **Standard** (fills pitch and major diameter) — Automatic/Standard added Apr 2026.
- Threading hand, pitch (inch = 1/TPI), **Pitch Diameter Offset** = thread depth, required if a hole is modelled at minor size or a boss at major size.
- Multiple threads (multi-start), multiple passes / stepovers, repeat passes, climb/conventional (start point depends on hand, hole/boss and direction).
- Linking: helical leads, lead to centre.
`[SRC-09 DOC] [SRC-52 DOC]`
