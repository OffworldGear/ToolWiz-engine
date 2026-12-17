# Extensions and entitlements (EXT-)

Which Fusion features need a paid extension (or, from 28 Jan 2027, a higher plan), how to detect that
through the API, and what happens to operations on a seat that lacks the entitlement.
Retrieved 2026-12-11.

### EXT-01 Features gated by the Fusion Manufacturing Extension
Autodesk's extension page lists:
- **Automated whole-part machining:** 3-axis Hole Recognition, 3-axis Steep and Shallow, Corner, Deburr, 3+2 Clearing.
- **4/5-axis simultaneous:** Rotary Pocket, Multi-Axis Clearing, Swarf, Advanced Swarf, Multi-Axis Contour, Rotary Parallel, Rotary Contour, Multi-Axis Finishing, 4-axis machining, 5-axis machining and collision avoidance, multi-axis 3D Contour, multi-axis Blend, multi-axis Flow, Inclined Flat machining, multi-axis Deburr.
- **Toolpath modifications:** trimming, deleting passes or segments, replacing a tool, moving a tool's entry position, modifying leads and links.
- **Inspection and setup:** Probe Geometry, Inspect Surface, Part Alignment, Live Part Alignment, Live Connection.
- **Additive:** MPBF/eBeam/deposition setups, supports, build files, additive process simulation, multi-axis Feature Construction (DED).
- **Nesting and fabrication:** Advanced Arrange, nest studies/comparisons/export, materials and packaging, presets.
- **PMI authoring:** Hole and Thread, Leader Note.
The former Machining, Additive Build and Nesting & Fabrication extensions were merged into it. `[SRC-100 DOC]`

### EXT-02 Base Fusion manufacturing (no extension)
Autodesk's comparison table puts these in base Fusion: 3-axis hole drilling, 2D to 3-axis milling, **machine simulation**, 2-axis and turn-mill turning, NC post processing, basic single-sheet nesting, FDM and binder jetting. Since 29 Mar 2022, **3+1 / 3+2 tool-axis orientation** controls (align to view, surface normal, turn and tilt) are in base Fusion; the *3+2 Clearing* strategy itself is extension. Probe WCS is not marked as extension in the inspection overview. Geodesic and Blend are base in 3-axis and need the extension for 4/5-axis. `[SRC-104 BLOG] [SRC-109 DOC] [SRC-49 DOC] [SRC-28 DOC] [SRC-29 DOC]`

### EXT-03 Feature-by-feature quick map
| Feature | Base | Needs extension | Source |
|---|---|---|---|
| 2D toolpaths, 3D Adaptive/Pocket/Scallop/Parallel/Contour/etc. (3-axis) | ✓ | | SRC-104 |
| 3+2 positional tool orientation on operations | ✓ | | SRC-109 |
| 3+2 Clearing/Roughing strategy | | ✓ | SRC-100, SRC-27 |
| Steep and Shallow, Corner, Deburr | | ✓ | SRC-100 |
| Hole Recognition | | ✓ | SRC-100, SRC-13 |
| Simultaneous 4/5-axis, rotary strategies, Swarf, Multi-Axis Contour/Clearing | | ✓ | SRC-100 |
| Multi-axis collision avoidance (tool tilt) | | ✓ | SRC-100, SRC-33 |
| Geodesic / Blend 3-axis | ✓ | 4/5-axis | SRC-28, SRC-29 |
| Shaft & holder checks, Surface Manager | ✓ (saved selection sets need ext.) | | SRC-34, SRC-35 |
| Simulate / Simulate with Machine | ✓ | | SRC-104 |
| Toolpath trim / delete passes / leads & links edits / replace tool | | ✓ | SRC-100 |
| Probe WCS | ✓ (not marked) | | SRC-49 |
| Probe Geometry, Inspect Surface, Part Alignment, Live Connection | | ✓ | SRC-100, SRC-49 |
| PMI Hole/Thread authoring | | ✓ (Manufacturing or Design ext.) | SRC-100, SRC-101 |

### EXT-04 Design Extension features relevant to CAD-for-CAM
Of the Design Extension's features, three matter for CAM: **PMI Authoring** (feeds automated hole machining and inspection downstream), **Design Advice** (flags manufacturability issues against best practices and company standards), and **Configuration Rules** (limit configurations to valid, manufacturable combinations). Others (plastic rules/tools, lattice, mesh conversion, geometric pattern, presets, find similar, generate timeline) are not CAM-specific. Manufacture setups and toolpaths can be created per Configuration with cached toolpaths per configuration; the configurations page does not state an extension requirement. The Simulation Extension is FEA-focused; no CAM-prep features were found. `[SRC-101 DOC] [SRC-102 DOC]`

### EXT-05 January 2027 plans (effective 28 Jan 2027)
Extensions are being retired; capabilities move into four plans. Autodesk's published wording (no full feature matrix yet):
| Plan | Price (USD/yr) | Manufacturing as described |
|---|---|---|
| Starter | free, non-commercial | core manufacturing, 3D printing (ex Personal Use) |
| Standard | $680 | commercial CAD, electronics, **CAM** |
| Professional | $1,150 | adds **3+2 machining**, turn-mill, nesting, advanced design/simulation |
| Enterprise | $2,250 | adds **5-axis**, advanced inspection, generative design, "complete manufacturing and simulation" |
Mapping of current subscriptions: Fusion → Professional; **Manufacturing Extension, Simulation Extension, Fusion for Manufacturing, Fusion for Design → Enterprise**; Design Extension → Professional; Personal Use → Starter; monthly Fusion → Standard at first renewal. Flex tokens give day access to Enterprise capabilities. Existing data needs no migration; each user works within their plan's capabilities. **Unknown:** exactly where hole recognition, Steep and Shallow, Deburr, toolpath editing, Probe Geometry and 4-axis land between Professional and Enterprise. Treat "today's extension features" as Enterprise until Autodesk publishes the matrix. `[SRC-105 BLOG] [SRC-106 BLOG] [SRC-107 DOC] [SRC-108 COMM]`

### EXT-06 Detecting availability through the API
`OperationStrategy.isGenerationAllowed` returns true only if licensing and enabled preview features allow generating that strategy; Autodesk notes some strategies also require an active machining extension. Strategies are listed by `Operations.compatibleStrategies`. Autodesk's own workflow sample checks `isGenerationAllowed` before creating `steep_and_shallow`, which implies gated strategies are still listed with `isGenerationAllowed == false`; this is inferred from the sample, not stated outright. Rule: always check `isGenerationAllowed` for the chosen strategy, and after generation check the operation for license errors, because gating also applies to *features inside* an operation (e.g. tool orientation, multi-axis tilting), which `isGenerationAllowed` on the strategy does not cover. `[SRC-103 DOC] [SRC-62 DOC] [SRC-111 STAFF]`

### EXT-07 Operations made with extension features on a seat without it
Per Autodesk: files **open**; extension-based operations **cannot be edited** and **cannot be regenerated** (other operations in the file stay editable); existing toolpaths **can still be post-processed**. If a model change invalidates an extension toolpath, it cannot be rebuilt; Autodesk suggests protecting those toolpaths so they are not marked out of date. Simulation of them is not addressed. `[SRC-109 DOC] [SRC-110 STAFF]`

### EXT-08 Known bug: stray license flags lock ordinary 3-axis operations
Error "Your license does not allow generating operations using 'Tool Orientation'" appears on plain 2D/3-axis operations that were edited while an extension was active or that came from older templates. Staff fix (2020): in Compare and Edit set Tool Orientation to No and "set as default". Feb 2026: reported again after an extension session; Autodesk says it is a known bug fixed internally for an upcoming release, with no workaround other than recreating the operations. Rule: when sharing files or templates between seats with and without the extension, regenerate on the lower seat before relying on them. `[SRC-111 STAFF] [SRC-112 STAFF]`
