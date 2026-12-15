# 40 Tooling capability

A toolpath is only as safe as the tool definition behind it. Fusion checks gouges and holder clearance with the
geometry it is given; ToolWiz computes deflection and feeds from the same geometry.

## Tool definition fidelity

### CAM-TOOL-001: The Fusion tool matches the real tool
- **Status:** vetted
- **Source:** repo:docs/WORKFLOW.md (step 1); repo:docs/ADDIN_USER_GUIDE.md; owner:2026-11-16
- **Applies when:** any tool used in a setup
- **Rule:** Diameter, flute count, flute length, shank diameter, neck / shoulder length and diameter, corner radius, overall length, stickout (length below holder), holder, coating and brand match the real tool in the holder it will run in. Pick tools from the master library; do not edit a tool inside one document only.
- **Why:** Deflection scales with the cube of stickout: 0.75 in real stickout against 0.50 in in Fusion bends 3.4 times more than calculated.
- **Check:** Spot-check each tool's geometry against the master library and the owner's tool list; ask the owner for any stickout the agent cannot confirm.

### CAM-TOOL-002: Micro tools have a real shank and taper
- **Status:** vetted
- **Source:** repo:docs/MACHINE_PROFILES.md ("Shop shank rule"); repo:docs/SETUP_ADVISOR.md (INFO `shank_equals_diameter`)
- **Applies when:** tools of 1/8 in and smaller
- **Rule:** A small tool's shank is never equal to its cutting diameter unless the maker says so (shop rule: D <= 1/8 in on a 1/8 in shank; 1/8 < D < 1/4 on a 1/4 in shank). The shaft tab carries the neck taper, so Fusion's shaft and holder clearance sees it.
- **Why:** A tool modelled with a shank as thin as its flutes hides wall rubbing and holder collisions.
- **Check:** No `shank_suspect` / `shank_equals_diameter` findings.

### CAM-TOOL-003: Reduced-neck tools carry their neck
- **Status:** vetted
- **Source:** repo:docs/USER_GUIDE_AND_CAVEATS.md (A.1 "Relieved-Neck Tools")
- **Applies when:** long-reach or relieved-neck tools
- **Rule:** Enter the maker's shoulder length and neck diameter. Without them the taper is assumed to start at the top of the flutes, which is wrong for these tools.
- **Check:** Shoulder length and diameter are filled in on every reduced-neck tool.

### CAM-TOOL-004: Depth past the flutes needs a neck that clears
- **Status:** vetted
- **Source:** repo:oversight_engine.py (shaft rub); repo:docs/USER_GUIDE_AND_CAVEATS.md (C.2 "Shaft Taper Wall-Rubbing")
- **Applies when:** a wall or floor deeper than the flute length
- **Rule:** The tool's neck must be smaller than the cutting diameter all the way to the depth cut, plus clearance, or the operation must use Fusion's shaft and holder clearance. A tapered shaft (shank larger than the cutter) must not reach a vertical wall it is cutting.
- **Check:** No shaft-rub finding; simulation with collisions shows no shaft contact.

### CAM-TOOL-005: Holder and stickout clear the deepest feature
- **Status:** vetted
- **Source:** repo:docs/USER_GUIDE_AND_CAVEATS.md (A.2 "holder collision if feature_depth + 0.050 in > stickout")
- **Applies when:** every op
- **Rule:** Stickout at least the deepest feature the tool reaches plus 0.050 in, and no longer than needed (choke up when the stickout can be reduced by 0.25 in or more).
- **Check:** Holder collision check on in each op (Fusion "Use shaft and holder" or simulation); ToolWiz geometry inspection shows no holder collision.

### CAM-TOOL-006: Holder runout matches the cut
- **Status:** vetted
- **Source:** owner:2026-11-15 (SK / SX collet chucks 0.003 mm); repo:data/holders.json
- **Applies when:** micro tools, or finishing passes with thin stock
- **Rule:** Use the holder runout from `data/holders.json` in ToolWiz. For tools of 1/8 in and under, use a precision holder; a standard ER collet's runout can put the whole chip on one flute.
- **Check:** No `holder_runout` / `reduced_flutes` finding left unexplained.

### CAM-TOOL-007: One tool number, one definition
- **Status:** provisional
- **Source:** repo:docs/WORKFLOW.md ("One tool number with two definitions in the document", not yet checked by the advisor)
- **Applies when:** any setup
- **Rule:** A tool number appears with one geometry in the document. The only exception is a declared substitution (`50_TOOL_SUBSTITUTION.md`), which must be labelled as such.
- **Check:** List tools by number; any number with two geometries is either a labelled substitution or an error.

### CAM-TOOL-008: Coating and grade are recorded
- **Status:** vetted
- **Source:** owner:2026-11-16 (grade: name-brand tools are HP, unbranded standard); repo:oversight_engine.py (coating fit)
- **Applies when:** any tool
- **Rule:** The tool record names its coating and brand. Do not use AlTiN-class coatings in aluminium where a better tool exists (ZrN, DLC, uncoated); flag unknown coatings, never guess them.
- **Check:** No unknown-coating finding.

### CAM-TOOL-009: Cutter compensation in wear mode
- **Status:** provisional
- **Source:** repo:cam_rules/sources/BROTHER_S500X2_T200A.md (MACRO_VARIABLES_REFERENCE section 1: Tool Memory Type C)
- **Applies when:** any op with cutter compensation
- **Rule:** The C00 stores diameter wear as a diameter (#12000+T) and the geometry diameter (#13000+T) stays 0, so Fusion ops use compensation type "Wear" (or "Computer"), never "In control". The Blum probing macros overwrite #100 to #199.
- **Check:** No op posts with "In control" compensation.

## Tool library

### CAM-TOOL-020: The master library is the source
- **Status:** vetted
- **Source:** owner:2026-11-16 (repo:docs/WORKFLOW.md step 1; repo:docs/TOOL_SYSTEM_PROJECT_BRIEF.md)
- **Applies when:** adding or changing tools
- **Rule:** Changes go to the master library first, then to the document. A tool already in an open document keeps its own embedded copy until it is re-selected from the library (see CAM-API-004).
- **Check:** The document tool equals the master library tool.

### CAM-TOOL-021: Close the Tool Library dialog before writing library files
- **Status:** vetted
- **Source:** repo:docs/USER_GUIDE_AND_CAVEATS.md (C.1)
- **Applies when:** any script or MCP call that writes a tool library file
- **Rule:** Make sure the Fusion Tool Library dialog is closed first; Fusion overwrites the file when the dialog closes.
- **Check:** Ask the owner to close it, or confirm it is not open, before writing.

## Capability by tool type

### CAM-TOOL-030: Check the tool type is accepted before building the op
- **Status:** provisional
- **Source:** fusion-docs:docs/fusion-reference/07-tools-holders-library.md TL-02 (PR 2; Autodesk help pages for each strategy)
- **Applies when:** choosing a tool for an operation
- **Rule:** Autodesk publishes no full compatibility matrix. Known limits: 2D Chamfer needs a tapered tool; 2D Contour shows chamfer fields only with a chamfer tool; Engrave needs a V / chamfer tool; Trace accepts form tools; Circular rejects form tools; Slot needs a tool no wider than the slot; Steep and Shallow undercuts take lollipop, disc, barrel or dovetail on 3-axis; Blend undercuts take lollipop, dovetail or slot mill; Deburr takes ball, lollipop, flat, chamfer, tapered or spot drill; form mills work in most 2D and 3D ops but not most multi-axis. Through MCP, check `compatibleStrategies` / `isGenerationAllowed` before creating the op. Record any combination tested on the shop's Fusion in `LESSONS_LEARNED.md`.
- **Check:** The op generates without "invalid tool" errors.

### CAM-TOOL-031: Chamfer and spot tools need a tip above zero for 3D ops
- **Status:** provisional
- **Source:** fusion-docs:https://forums.autodesk.com/t5/fusion-manufacture/3d-adaptive-clearing-with-chamfer-mill/td-p/7631637 (Autodesk staff; catalogue WRK-04)
- **Applies when:** a chamfer mill or spot drill in 3D Adaptive, Parallel or other 3D strategies
- **Rule:** A tip diameter of 0 gives "Invalid tool type for milling". Set a small real tip (for example 0.025 mm) that is no larger than the real tool's tip. Avoid near-zero tips on tapered mills: calculation becomes very slow.
- **Check:** The declared tip is <= the real tip; the op generates.

## Choosing a faster tool

### CAM-TOOL-040: Ask ToolWiz whether another tool is much faster
- **Status:** provisional
- **Source:** repo:docs/TOOL_RECOMMENDER.md; owner:2026-12-12 (production: speed up the process as much as possible)
- **Applies when:** every roughing op, and the three longest ops of a setup by cycle time
- **Rule:** Run `toolwiz_alternative_tools` (HTTP: `POST /api/advice/alternative_tools`) for the cut with the feature's limits (`max_diameter_in`, `min_reach_in`, full slot or not) and sources `library` then `catalog`. Report any alternative it returns (gains of 30 % or more) with its "why". A library tool may be proposed for the plan; a catalog tool is a purchase suggestion only. A brand gain is that vendor's chart, not a test: it enters at CAM-FEED-013 like any other tool.
- **Why:** The largest gains in cycle time usually come from the tool choice (diameter, flute count, reach), not from the feed on the tool already picked.
- **Check:** The hand-off lists the ops checked and the alternatives found, or "none over 30 %".

