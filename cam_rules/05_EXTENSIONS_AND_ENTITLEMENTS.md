# 05 Extensions and entitlements

Many Fusion capabilities depend on what the licence includes, not only on the software version. Today they come as
extensions (Manufacturing Extension, Design Extension, Simulation Extension and others). Autodesk has announced four
plans (Starter, Standard, Professional, Enterprise) for January 2027 that "bring together capabilities previously spread
across subscriptions, extensions, and bundles", so the extension names may disappear while the features stay gated.
The agent therefore checks **capabilities**, not names.

## Known gated features

From the docs sweep (`sources/FUSION_DOCS.md` DOC-EXT-001 to 006; catalogue `docs/fusion-reference/14-extensions-entitlements.md`
EXT-01 to EXT-08, Fusion v.2707.1.23, retrieved 2026-12-11). Correct it from what the shop's Fusion actually offers.

**Base Fusion (no extension):** 2D through 3-axis milling, 3-axis drilling, Simulate and Simulate with Machine, shaft and
holder checks, turning and turn-mill, posting, Probe WCS, and 3+1 / 3+2 tool-axis orientation on operations (since March
2022). Geodesic and Blend in 3-axis.

| Feature | Needs | Fallback without it |
|---|---|---|
| Toolpath modifications: trim, delete passes or segments, replace tool, move entry, edit leads and links | Manufacturing Extension | Machining or contact-point boundaries, splitting into separate ops, avoid / model surfaces (CAM-CAD-002), edit the op's linking parameters and regenerate |
| Steep and Shallow (incl. cusp-based stepdowns) | Manufacturing Extension | Contour for steep areas plus Parallel / Scallop for shallow areas, split by slope (contact angle) limits |
| Corner | Manufacturing Extension | Pencil, or a rest-machining Contour / Parallel with a smaller tool |
| Deburr | Manufacturing Extension | 2D Chamfer, or Trace with a chamfer mill or ball (CAM-SETUP-013) |
| 3+2 Clearing strategy | Manufacturing Extension | Separate Adaptive ops with Tool Orientation (base) |
| Hole Recognition | Manufacturing Extension | Manual Drill / Bore / Thread ops with "Select same diameter" |
| Simultaneous 4/5-axis and rotary strategies, Swarf, Multi-Axis Clearing / Contour / Finishing, multi-axis modes of 3D Contour / Blend / Flow / Deburr, Inclined Flat, tool-tilt collision avoidance | Manufacturing Extension | 3+2 positional with Tool Orientation (base), or extra setups |
| Probe Geometry, Inspect Surface, Part Alignment, Live Part Alignment, Live Connection | Manufacturing Extension | Probe WCS (base), a control probing cycle via a Drill "Probing" op, inspection at the machine |
| Batch process simulation | Manufacturing Extension | Simulate setup by setup |
| PMI Hole / Thread authoring | Manufacturing or Design Extension | 2D drawing callouts |
| Design Advice (manufacturability checks), Configuration Rules | Design Extension | The agent's own review against CAM-CAD-005 |
| Simulation Extension | No CAM-prep features found | Not needed for CAM |

**From 28 January 2027** extensions are retired into plans: Starter (free, non-commercial), Standard (commercial CAD and
CAM), Professional (adds 3+2 machining, turn-mill, nesting), Enterprise (adds 5-axis, advanced inspection). The
Manufacturing Extension, Simulation Extension and Fusion for Manufacturing map to Enterprise; plain Fusion and the
Design Extension map to Professional. Autodesk has not published a feature matrix, so treat every feature in the
table above as Enterprise-only until it does.

## Rules

### CAM-EXT-001: Find out what the licence allows before planning
- **Status:** vetted
- **Source:** fusion-docs:docs/fusion-reference/14-extensions-entitlements.md EXT-06 (PR 2); owner:2026-12-11 ("ensure the rules are aware of Fusion add-on's/extensions ... be aware of what extra capabilities may be in place")
- **Applies when:** the first CAM or CAD task in a session, and after any licence or Fusion update
- **Rule:** Check which gated features are available before writing a plan: through MCP, read `Operations.compatibleStrategies` and each strategy's `isGenerationAllowed` (true only when licensing allows generating it; gated strategies appear to be listed with false, inferred from Autodesk's sample). `isGenerationAllowed` does not cover gated features inside an op (tool orientation, multi-axis tilt), so after the first generation also look for licence errors on the op. Where the API cannot tell, ask the owner once. Record the result in `SHOP_ENTITLEMENTS.md` with the date and the Fusion version.
- **Why:** A plan built on a feature the seat does not have fails at generation, or worse, produces ops the owner cannot edit.
- **Check:** `SHOP_ENTITLEMENTS.md` is dated within the current Fusion version; the plan cites it.

### CAM-EXT-002: Check by capability, not by product name
- **Status:** provisional
- **Source:** fusion-docs:https://www.autodesk.com/products/fusion-360/blog/november-2026-product-update-whats-new/ (new plans from January 2027)
- **Applies when:** reading licence information or Autodesk pages
- **Rule:** Treat "Manufacturing Extension", "Machining Extension", "Fusion for Manufacturing", "Enterprise" and future plan names as labels that may change. Decide availability from what the shop's Fusion actually offers (CAM-EXT-001).
- **Check:** The entitlement record lists features, not just a product name.

### CAM-EXT-003: Use a gated feature when it is the best tool, with a fallback in the plan
- **Status:** vetted
- **Source:** owner:2026-12-11
- **Applies when:** a plan step would benefit from a gated feature (toolpath trimming, Probe Geometry, Deburr, 4-axis continuous, Steep and Shallow, hole recognition, ...)
- **Rule:** If the feature is available and fits, use it and say so in the plan. If it is not available, use the fallback from the table above and say what was lost (cycle time, finish, an extra setup). Never leave a step that silently depends on a feature the seat lacks.
- **Check:** Each gated feature in the plan is marked "available" per `SHOP_ENTITLEMENTS.md` or replaced by its fallback.

### CAM-EXT-004: Multi-axis needs the licence, the machine and the post
- **Status:** provisional
- **Source:** owner:2026-12-11 (T200A rotary, CNC-C00); repo:cam_rules/sources/BROTHER_S500X2_T200A.md; repo:machines/speedio_s500x2.json (`rotary_axes`)
- **Applies when:** planning 4th-axis work on the Speedio
- **Rule:** The rotary is a Brother T-200A on the A axis, parallel to X. Indexed (3+1) work with Tool Orientation is base Fusion. Simultaneous 4-axis and rotary strategies need the extension (Enterprise after January 2027); the C00 accepts XYZ + A per block, but whether the option is enabled on this machine is unconfirmed (CAM-MACH-007). Either kind needs the shop's Speedio machine model with the A axis (rotary on the right side, CAM-MACH-011) and the post's A axis enabled. Plan indexed work only until the owner confirms the simultaneous 4-axis option, and say so.
- **Check:** Machine definition or post settings show the A axis; posted code follows CAM-MACH-006; simulation passes.

### CAM-EXT-005: Ops built with gated features are locked on a lower seat
- **Status:** provisional
- **Source:** fusion-docs:docs/fusion-reference/14-extensions-entitlements.md EXT-07, EXT-08 (Autodesk help and staff answers, PR 2)
- **Applies when:** a document or template will be opened on a seat or plan without the same entitlements, or the shop's entitlement lapses
- **Rule:** On a seat without the feature, the file opens, extension-based ops cannot be edited or regenerated, and their existing toolpaths can still be posted. List every op that relies on a gated feature in the hand-off, and protect those toolpaths so a model change does not mark them out of date. Before relying on a shared file or template on a lower seat, regenerate it there.
- **Why:** A known bug (staff-confirmed again in February 2026) leaves ordinary 3-axis ops edited during an extension session failing on a base seat with "Your license does not allow generating operations using 'Tool Orientation'". Fix: Compare and Edit, set Tool Orientation to No and set it as default; otherwise recreate the op.
- **Check:** Hand-off lists the gated ops; regeneration on the target seat succeeds.
