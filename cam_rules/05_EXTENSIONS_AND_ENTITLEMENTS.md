# 05 Extensions and entitlements

Many Fusion capabilities depend on what the licence includes, not only on the software version. Today they come as
extensions (Manufacturing Extension, Design Extension, Simulation Extension and others). Autodesk has announced four
plans (Starter, Standard, Professional, Enterprise) for January 2027 that "bring together capabilities previously spread
across subscriptions, extensions, and bundles", so the extension names may disappear while the features stay gated.
Claude therefore checks **capabilities**, not names.

## Known gated features

Starting list, to be completed by the docs sweep (`sources/FUSION_DOCS.md`, area `EXT`) and corrected by what the shop's
Fusion actually offers. "Fallback" is what Claude does when the feature is not available.

| Feature | Gated by (as of 2026-12) | Fallback without it |
|---|---|---|
| Toolpath trimming / editing (toolpath modifications) | Manufacturing Extension | Machining boundaries, contact-point boundaries, splitting into separate ops, avoid / model surfaces (CAM-CAD-002) |
| Probe Geometry, in-process probing, part inspection | Manufacturing Extension | WCS probing (standard), Probe WCS ops; inspection at the machine or on the bench |
| Part alignment (setup from probed part) | Manufacturing Extension | Conventional WCS probing and fixturing |
| Deburr | Manufacturing Extension | 2D Chamfer, or Trace with a chamfer mill or ball (CAM-SETUP-013) |
| 4- and 5-axis simultaneous, rotary strategies | Manufacturing Extension | 3+2 positional work, if the licence and machine allow it; otherwise extra setups |
| Steep and Shallow, including cusp-based stepdowns | Manufacturing Extension | Contour for steep areas plus Parallel / Scallop for shallow areas, split by contact angle |
| Hole recognition, automated machining, batch process simulation | Manufacturing Extension | Manual hole selection and drilling ops; simulate setup by setup |
| Associative and multi-sheet nesting | Manufacturing Extension | Not used in this shop's milling work |
| Model-Based Definition authoring | Design Extension or Manufacturing Extension | 2D drawings |
| AutoTimeline, configuration rules, Find Similar for configurations | Design Extension | Manual timeline and configuration work |
| Advanced simulation studies | Simulation Extension or cloud credits | Ask the owner; out of scope for CAM rules |

Sources: [Manufacturing Extension page](https://www.autodesk.com/products/fusion-360/manufacturing-extension.html)
(milling and turning, automated machining, toolpath modifications, part inspection and setup, 3/4/5-axis, steep and
shallow, hole recognition, rotary, in-process probing; includes the former Machining, Nesting & Fabrication and Additive
Build extensions), [November 2026 product update](https://www.autodesk.com/products/fusion-360/blog/november-2026-product-update-whats-new/)
(Steep and Shallow cusp stepdowns and batch process simulation: Manufacturing Extension; MBD: Design or Manufacturing
Extension; new plans in January 2027). Both retrieved 2026-12-11.

## Rules

### CAM-EXT-001: Find out what the licence allows before planning
- **Status:** vetted
- **Source:** owner:2026-12-11 ("ensure the rules are aware of Fusion add-on's/extensions ... be aware of what extra capabilities may be in place")
- **Applies when:** the first CAM or CAD task in a session, and after any licence or Fusion update
- **Rule:** Check which gated features are available before writing a plan: through MCP, read the strategies the setup offers (`compatibleStrategies`) and whether generation is allowed for them (`isGenerationAllowed`), and whether the gated commands exist in the workspace. Where the API cannot tell, ask the owner once. Record the result in `SHOP_ENTITLEMENTS.md` with the date and the Fusion version.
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

### CAM-EXT-004: Multi-axis needs both the licence and the machine
- **Status:** provisional
- **Source:** practice; repo:machines/speedio_s500x2.json (3-axis profile, no rotary recorded)
- **Applies when:** planning 4th-axis or 5-axis work
- **Rule:** Use 4-axis continuous or rotary strategies only when the entitlement is present **and** the setup's machine definition has the rotary axis with a post that supports it. The shop's Speedio profile has no rotary axis recorded; ask the owner before planning rotary work.
- **Check:** Machine definition shows the axis; machine simulation passes (CAM-MACH-010).

### CAM-EXT-005: Ops that use gated features may not be editable on another seat
- **Status:** proposed
- **Source:** practice (to confirm by the docs sweep)
- **Applies when:** a document will be opened by a seat or plan without the same entitlements
- **Rule:** List in the hand-off every op that relies on a gated feature, so the owner knows which ops may not regenerate or edit on a seat without that feature.
- **Check:** Hand-off lists them.
