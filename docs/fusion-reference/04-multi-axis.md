# Multi-axis (MAX-)

### MAX-01 3+2 vs simultaneous
3+2 (positional): rotary axes move, lock, then cut; stiffer than simultaneous. Simultaneous: tool orientation changes during the cut (impellers, blades, molds). Multi-axis strategies listed by Autodesk: swarf, multi-axis contour, flow, multi-axis clearing, steep & shallow, adaptive, 4-axis. Tool tilting includes lead, lag and side angles and tool-axis smoothing. `[SRC-72 BLOG]`

### MAX-02 3+2 Roughing (formerly 3+2 Clearing) `[EXT]`
Removes stock from several fixed orientations in one toolpath to reach overhangs and areas the holder would block. Orientation modes: Automatic (may not be most efficient), Semi-automatic (your orientations first, then searches), Selection (pick faces; best for prismatic). Sub-strategy guidance: Offset Roughing with indexable inserts for large complex parts; Parallel for large soft (foam/resin) parts; Adaptive for smaller parts and thin walls; Polar when holder/fixtures block access or XY travel is limited. Virtual Fixture applies only to 5-axis; 3-axis mode only machines within a machining boundary. Added Jul 2026. `[SRC-27 DOC] [SRC-52 DOC]`

### MAX-03 Multi-Axis Roughing (formerly Multi-Axis Clearing) `[EXT]`
Clears pockets with curved floors by offsetting from a required **floor** surface (optional ceiling) instead of constant-Z slicing; fewer fragments and retracts. With no ceiling, large holes get a tangential cap. `[SRC-30 DOC]`

### MAX-04 4-axis mode on 3D toolpaths `[EXT]`
Align the setup X axis with the machine rotary axis and put the WCS origin on the rotary centreline. In the operation's Multi-Axis tab: Machining Type = 4-axis, Rotary Axis = Setup X Axis, Origin = Setup WCS origin, Tool Axis Primary Mode e.g. **To Rotary Axis**. Clearance Geometry Plane/Cylinder/Sphere. `[SRC-32 DOC]`

### MAX-05 Rotary Parallel
Finishing on a 4th axis for revolved/centreline parts. Styles: **Spiral** (continuous, needs simultaneous 4-axis, best finish), **Line** (along the axis, indexing between passes; works on 3.5-axis indexers; angular stepover must exceed the indexer's minimum step), **Circular** (one cross-section at a time; partial angle ranges). With ball mills, cut off-centre rather than on the slow-moving centre. Other rotary strategies exist (Rotary Pocket, Rotary Contour, Rotary Offset Roughing; Surface Manager support added Sep 2026). `[SRC-31 DOC] [SRC-52 DOC]`

### MAX-06 Swarf `[EXT]`
Cuts with the side of the tool; drive mode Contours or Faces; requires a flat (ruled) edge between driving geometry and a flute long enough to cover the face; flat, bull or ball end mills. Cutting Mode single pass or multiple stepdowns; Sideways Tilt; Maximum Tool Axis Sweep and Maximum Segment Length reduce NC size. Works only on developable surfaces (non-developable gives leftover stock or fragments). `[SRC-26 DOC] [SRC-24 DOC]`

### MAX-07 Multi-Axis Contour `[EXT]`
Follows 3D curves (model edges or curves projected onto a face); default tool axis normal to the surface with tilting controls on the Multi-Axis tab. `[SRC-25 DOC]`

### MAX-08 Tool-axis collision avoidance `[EXT]`
Multi-Axis tab: Machining Type 4- or 5-axis → Collision Avoidance on → Avoidance Mode (tilt direction; From/To Point or Curve need a guiding point or curve, sketchable in Design) → Smoothing Distance. Tool tab: Shaft & Holder with shaft and holder clearances; on machine-linked setups, Check Machine Spindle / Check Machine Table. Apr 2026 added box clearance for multi-axis. `[SRC-33 DOC] [SRC-52 DOC]`

### MAX-09 Polar machining
Sep 2026: new polar options in Toolpath Operations and optimized polar links for selected strategies. Polar is the 3+2 sub-option for limited XY travel or blocked access. `[SRC-52 DOC] [SRC-27 DOC]`

### MAX-10 Hole recognition on any plane `[EXT]`
With Multi-Axis Machining enabled, Hole Recognition finds holes on any face/plane (4th/5th axis); min/max angle measured from the vertical spindle axis. `[SRC-13 DOC]`
