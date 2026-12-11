# CAD techniques that matter to CAM (CAD-)

### CAD-01 Manufacturing model
A CAM-side copy of the design, created and edited in the Manufacture workspace; edits don't change the Design workspace part, but later design changes flow into all manufacturing models. Use it for ease-of-manufacture edits. `[SRC-39 DOC]`

### CAD-02 Fixtures in the manufacturing model
Edit the manufacturing model → **Insert Derive** the vise/fixture components → position with Move/Copy → finish → add them to the Setup **Fixture** group so every toolpath avoids them. `[SRC-40 DOC]`

### CAD-03 Patch surfaces to stop dips
Use Surface > **Patch** in the manufacturing model to cover holes/pockets that a finishing pass should not dip into, then add the patches to that operation's Model group (or the setup's). Alternatives: Surface Manager "Machine Over Holes/Pockets" and Flat's "Machine Over and Into Holes/Pockets". `[SRC-40 DOC] [SRC-35 DOC] [SRC-22 DOC]`

### CAD-04 Internal corner radii vs tool size
Run **Minimum Radius Analysis** in Manufacture to find the smallest concave radius. Rule of thumb from Autodesk's blog: tool radius ≈ 80% of the minimum concave radius (equal radius spikes engagement; oversize leaves rest stock). If the design allows, enlarge small radii with Press/Pull. `[SRC-76 BLOG]`

### CAD-05 DFM rules (Autodesk blog)
Avoid excessive depth-to-diameter tool ratios; match internal radii to common cutters (sharp internal corners need smaller tools or EDM); design for secure workholding (small changes can remove setups); remove only the stock the function needs; apply tight tolerances only where needed. `[SRC-77 BLOG]`

### CAD-06 Sketches and curves as CAM geometry
2D toolpaths take sketches as geometry (Trace needs a negative axial offset to cut below the sketch plane); guiding points/curves for multi-axis collision avoidance can be sketched in Design; sketch a centreline path for Trace when a wall selection would round off corners (keyhole case). The CAM API cannot select sketch *profiles* for 2D contours. `[SRC-06 DOC] [SRC-33 DOC] [SRC-95 COMM] [SRC-61 DOC]`

### CAD-07 Model threads with the thread feature
Thread milling's Automatic method detects Fusion modelled threads; draw-size conventions (minor/major) change the Pitch Diameter Offset needed. `[SRC-09 DOC]`

### CAD-08 Stock from solids
Model irregular stock (forgings, castings, saw-cut blanks, previous-op shapes) as a body and use Stock mode From solid; use From preceding setup for in-process stock between setups. `[SRC-37 DOC] [SRC-38 DOC]`

### CAD-09 Associativity after model changes
Toolpaths update from revised geometry without re-export; when a change makes a selection ambiguous, Fusion (Nov 2026) highlights candidate faces/edges in red for repair. Check every operation's selections after design edits. `[SRC-77 BLOG] [SRC-78 BLOG]`
