# 10 Setup strategy

How to lay out setups and choose strategies so the part comes out right in the fewest, safest cycles.
Techniques from Autodesk's documentation are being collected in `sources/FUSION_DOCS.md`; rules here link to them as
they are confirmed.

## Setups and work coordinates

### CAM-SETUP-001: WCS matches how the operator zeroes the part
- **Status:** vetted
- **Source:** field-log:docs/FIELD_TEST_LOG.md (2026-11-15, "the WCS origin is the bottom centre of his self-centring vise")
- **Applies when:** creating or checking a setup
- **Rule:** Set the WCS origin and axes where the operator will actually touch off or probe. On the owner's self-centring vise jobs that is the vise's bottom centre, so the part top sits about 3 in up. Never move the owner's WCS without asking.
- **Why:** A WCS that disagrees with the machine zero is the fastest way to crash.
- **Check:** The setup's WCS origin and orientation are stated in the plan and agree with the fixture notes.

### CAM-SETUP-002: Model the fixture
- **Status:** provisional
- **Source:** practice
- **Applies when:** any setup where tools pass near the vise jaws, clamps or plate
- **Rule:** Include the fixture bodies (vise jaws, clamps, soft jaws) in the setup's Fixture selection so simulation checks collisions against them. If no fixture model exists, say so and state the clearance assumed.
- **Why:** Simulation can only report collisions with geometry it knows about.
- **Check:** Setup > Fixture has a selection, or the hand-off names the gap.

### CAM-SETUP-003: One setup per workholding
- **Status:** provisional
- **Source:** practice
- **Applies when:** planning a part that is flipped, re-clamped or moved to a fixture
- **Rule:** Each workholding position is its own setup with its own WCS and stock. Later setups use the previous setup's result as stock ("From preceding setup") so rest material carries over.
- **Check:** Each setup's stock mode is set and the second-op stock is not a fresh box unless the part is re-sawn.

## Operation order

### CAM-SETUP-010: Rough, then semi-finish, then finish
- **Status:** vetted
- **Source:** repo:docs/SETUP_ADVISOR.md (setup findings "finishing before roughing"); owner:2026-11-16 ("Scallop is not run until roughing is completely finished")
- **Applies when:** ordering operations
- **Rule:** All roughing that affects a region comes before any finishing of that region. A 3D finishing pass (scallop, parallel, contour) runs only after every roughing and rest roughing that touches its surfaces.
- **Why:** A finishing tool that meets roughing stock is overloaded and leaves a bad surface or breaks.
- **Check:** The Setup Advisor's sequence findings are clear; simulation shows no finishing op removing more than the expected finishing stock.

### CAM-SETUP-011: Small tool after a large one needs rest machining
- **Status:** vetted
- **Source:** repo:oversight_engine.py (rest-machining check); repo:docs/SETUP_ADVISOR.md
- **Applies when:** a tool 2.5x or more smaller than the previous rougher works the same region
- **Rule:** Turn on Rest Machining (from previous operations or from the setup's stock) on the smaller tool's operation, or use a dedicated rest roughing strategy.
- **Why:** Without it the small tool cuts air for most of the path and then hits full-width corners left by the big tool.
- **Check:** `restMachining` (or the op's rest option) is on; the advisor's rest finding is clear.

### CAM-SETUP-012: Group by tool where order allows
- **Status:** provisional
- **Source:** repo:docs/SETUP_ADVISOR.md ("avoidable tool changes")
- **Applies when:** the operation order has a tool used, put away and used again with nothing in between that depends on it
- **Rule:** Merge those uses so the tool loads once, unless a finishing op must wait for roughing elsewhere.
- **Check:** No avoidable tool changes in the advisor's setup findings.

### CAM-SETUP-013: Chamfers and deburrs are finishing operations
- **Status:** vetted
- **Source:** owner:2026-11-15 ("chamfers are always finishing paths"); repo:docs/WORKFLOW.md
- **Applies when:** placing chamfer or deburr operations
- **Rule:** Chamfer and deburr ops run after the walls and floors they break are finished, and always have a lead-in.
- **Check:** Chamfer ops come after the finishing ops of the same edges; lead-in is on.

## Choosing the strategy

### CAM-SETUP-020: Tool-width slot: slot it, do not adaptive it
- **Status:** vetted
- **Source:** repo:docs/SLOT_ROUGHING_STUDY.md ("Slotting beats HEM for this feature, by a lot")
- **Applies when:** a slot whose width is about one tool diameter
- **Rule:** Use Slot / 2D Contour slotting with the tool that fits the slot, in stepdowns from the Slotting strategy. Adaptive is for pockets and channels clearly wider than the tool (from about 1.5 x D up).
- **Why:** In a tool-width slot, adaptive is forced onto a smaller tool with a tiny trochoid: 7 to 30 min against 1 to 5 min.
- **Check:** The plan's strategy for tool-width slots is Slotting.

### CAM-SETUP-021: High-feed tools are a tool choice, not a strategy
- **Status:** vetted
- **Source:** repo:docs/STRATEGY_DEFINITIONS.md ("Not strategies: High feed"); repo:docs/SLOT_ROUGHING_STUDY.md
- **Applies when:** using a high-feed end mill
- **Rule:** Use it under Adaptive Roughing, Standard Roughing or Slotting, with the maker's depth of cut. Without maker data, do not program it. At 1/16 in class on a 16k spindle, prefer a charted square end mill (study: no data basis for 1/16 in high-feed).
- **Check:** The op's preset cites the maker's data for that tool.

### CAM-SETUP-022: 2D for prismatic, 3D only where the surface is 3D
- **Status:** provisional
- **Source:** practice
- **Applies when:** choosing between 2D and 3D operations
- **Rule:** Use 2D operations (2D Adaptive, 2D Contour, Pocket, Face, Bore, Chamfer) for flat floors and vertical walls; they are faster to compute, easier to control and post shorter code. Use 3D strategies only on sculpted, drafted or filleted surfaces, and use Flat / Horizontal to finish flat floors found inside 3D work.
- **Check:** No 3D finishing op covers only flat floors and vertical walls.

### CAM-SETUP-023: Multi-stepover contours need two feeds
- **Status:** vetted
- **Source:** repo:docs/SETUP_ADVISOR.md ("Multiple stepovers (2D Contour)")
- **Applies when:** a 2D Contour uses several roughing passes, so its first pass is a full-width slot
- **Rule:** Run the op at the slot feed, or split it into a slot op plus a side-pass op so each gets its own feed.
- **Check:** No `multi_stepover_overload` finding.

### CAM-SETUP-024: Bores: helix from solid or drill then bore
- **Status:** proposed
- **Source:** repo:docs/STRATEGY_DEFINITIONS.md (Bore Roughing, owner decision 4 open)
- **Applies when:** a round hole larger than the drills on hand
- **Rule:** Prefer drilling a pilot and finishing with Bore or Circular. Helical bore roughing from solid is allowed at a 1 to 3 deg helix with the feed corrected for the bore: programmed feed = edge feed x (bore D - tool D) / bore D.
- **Check:** The op's helix angle and feed are stated in the hand-off with this formula.

### CAM-SETUP-025: Calculation tolerance no tighter than the operation needs
- **Status:** provisional
- **Source:** repo:cam_rules/sources/FILE_REVIEW_2026-12-14.md (adaptives at 0.005 mm slow calculation); practice
- **Applies when:** setting an op's tolerance
- **Rule:** Roughing and adaptive ops use a tolerance of about 0.01 mm or coarser; finishing ops use what the surface needs (the shop's finishing passes run 0.005 mm). A roughing tolerance tighter than about 0.01 mm is flagged, because it slows calculation without improving the part.
- **Check:** No roughing op below about 0.01 mm tolerance, or the reason is stated.

## From tolerance to pass plan

### CAM-SETUP-030: The feature's tolerance sets the number of passes
- **Status:** provisional
- **Source:** practice; repo:cam_rules/00_PROCESS.md (step 1 collects each feature's tolerance and finish); fusion-docs:docs/fusion-reference/06-common-passes-linking.md PAS-08; owner:2026-12-13 (review delegated to the agent; promoted as sound practice, LESSONS-013)
- **Applies when:** planning any feature with a tolerance or finish requirement
- **Rule:** Classify each feature in the plan and give it the matching pass plan. **Open** (no tolerance given, clearance features): rough to size where the rougher's predicted error allows, else one finishing pass. **Standard** (the drawing's general tolerance): rough, then one finishing pass at the stock CAM-STOCK-010 and CAM-STOCK-012 give. **Tight** (anything the owner or drawing calls out tighter than general, fits, bearing bores, sealing faces): rough, semi-finish to an even stock, finish with wear compensation (CAM-TOOL-009), and a repeat finishing pass only where the material allows it (not a rubbing pass in stainless or titanium, CAM-MAT-012). Until measured parts say otherwise, "tight" starts at a total tolerance band of 0.002 in (0.05 mm, that is +-0.001 in) or narrower, and includes any fit, bearing bore or sealing face whatever its band (set by the agent under the owner's delegation, 2026-12-13; the owner may change it).
- **Why:** Extra passes on open features waste cycle time; a single pass on a tight feature leaves the rougher's uneven stock and deflection in the result.
- **Check:** The plan's feature table has class, tolerance and pass plan for every feature.

### CAM-SETUP-031: Predicted deflection on the finishing pass fits inside the tolerance
- **Status:** provisional
- **Source:** repo:mcp_server.py (`toolwiz_predict_stock_compensation`, `toolwiz_calculate_cut` deflection output); practice; owner:2026-12-13 (review delegated to the agent; promoted as sound practice, LESSONS-013)
- **Applies when:** finishing walls and bores with a tolerance
- **Rule:** Get ToolWiz's predicted wall error for the finishing pass at its real engagement (CAM-FEED-002). It must use no more than the share of the tolerance band allotted to deflection: 25 % by default, alongside 25 % for wear (CAM-LIFE-003), which leaves half the band for the machine, temperature, workholding and measurement. Both shares are starting values set by the agent under the owner's delegation (2026-12-13) and are tuned from measured parts. If it does not fit: shorten stickout, use a larger or stiffer tool, reduce the finishing stock with a semi-finish pass, or reduce axial depth per pass, in that order, before lowering the feed (CAM-FEED-003).
- **Check:** The plan shows predicted wall error against the allotted share for each toleranced wall.

### CAM-SETUP-032: Toolpath tolerance and smoothing match the operation
- **Status:** provisional
- **Source:** fusion-docs:docs/fusion-reference/06-common-passes-linking.md PAS-01, PAS-02; repo:cam_rules/sources/BROTHER_S500X2_T200A.md (M298 smoothing level chosen by the post from stock to leave); owner:2026-12-13 (review delegated to the agent; promoted as sound practice, LESSONS-013)
- **Applies when:** every op, most of all 3D finishing
- **Rule:** Roughing uses a loose toolpath tolerance with smoothing on; finishing uses a tolerance several times tighter than the feature tolerance, never tighter than needed (very tight tolerance at high feed makes short moves that starve the control and lengthens calculation and code). Take the values from the owner's templates or presets, not from memory. Keep stock to leave set so the post picks the matching M298 level, and check the M298 line in the posted code for finishing ops (CAM-VER-030).
- **Why:** Tolerance and smoothing decide both surface accuracy and whether the machine can hold its programmed feed.
- **Check:** The plan lists toolpath tolerance and smoothing per finishing op with their source.

### CAM-SETUP-033: Probe critical features in process
- **Status:** provisional
- **Source:** fusion-docs:docs/fusion-reference/09-probing-inspection.md (Probe WCS, Probe Geometry); repo:cam_rules/05_EXTENSIONS_AND_ENTITLEMENTS.md (gated features need a fallback); owner:2026-12-13 (review delegated to the agent; promoted as sound practice, LESSONS-013)
- **Applies when:** production runs with tight features, and second setups located from first-setup features
- **Rule:** Where the seat and post support it, probe the WCS on each part or fixture load and measure tight features after semi-finishing so the finishing pass can be adjusted, at an interval the owner agrees (every part, or every Nth). Where probing ops are not available, say so and state how the owner checks the feature.
- **Check:** The plan names each probing step, or the manual check that replaces it.

## Slots for imported techniques

Rules confirmed from Autodesk documentation go here (from `sources/FUSION_DOCS.md`) with `fusion-docs:` sources, for
example: when Adaptive should use "Machine shallow areas", how Steep and Shallow divides the surface, when to use
Rest Machining from a setup vs from previous operations. Leave them out until the docs sweep confirms them.
