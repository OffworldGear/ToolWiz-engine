# 15 CAD for manufacture

Modeling work the agent does in the Design workspace to make CAM reliable: selections that survive edits, geometry that
gives toolpaths clean boundaries, and fixture models for simulation. Techniques from Autodesk's manuals go in
`sources/FUSION_DOCS.md` first and are promoted here.

### CAM-CAD-001: Never change the owner's part geometry to make CAM easier
- **Status:** provisional
- **Source:** practice
- **Applies when:** any CAD change in a document with CAM
- **Rule:** Do not edit the part's features to suit a toolpath. Add helper geometry instead (sketches, boundaries, patch surfaces, construction planes) in a separate, clearly named component or folder, e.g. "CAM helpers".
- **Why:** The part model is the owner's design of record.
- **Check:** The part's timeline features are unchanged; helpers live in their own component.

### CAM-CAD-002: Helper geometry for clean toolpaths
- **Status:** provisional
- **Source:** practice; to confirm in sources/FUSION_DOCS.md
- **Applies when:** a toolpath needs a boundary or must ignore holes and slots
- **Rule:** Use sketch boundaries or patch surfaces over holes and slots (with the op's model / avoid selections) instead of fighting the op's settings. Name each helper by the op it serves.
- **Check:** Each helper is named and used by at least one op.

### CAM-CAD-003: Selections that survive edits
- **Status:** proposed
- **Source:** practice
- **Applies when:** selecting geometry for ops
- **Rule:** Prefer selections that survive model changes (faces and edges of stable features, sketch geometry) over chains of small edges; after any model change, regenerate and check that every op still selects what it should.
- **Check:** No op shows a missing selection after regeneration.

### CAM-CAD-004: Model the fixture and the stock
- **Status:** provisional
- **Source:** CAM-SETUP-002; CAM-STOCK-001
- **Applies when:** a setup that needs collision checking against workholding or a non-box blank
- **Rule:** Keep fixture bodies (vise, jaws, plates, clamps) and non-box stock bodies as their own components, positioned as on the machine, so setups can select them.
- **Check:** Setup > Fixture and Setup > Stock reference these components.

### CAM-CAD-005: Internal corners need a tool that fits
- **Status:** provisional
- **Source:** repo:docs/SETUP_ADVISOR.md (`pocket_min_corner_radius_in` limits the tool)
- **Applies when:** reviewing a part for machinability
- **Rule:** The smallest internal corner radius sets the largest tool that can finish it (diameter <= 2 x radius, a little less for a smooth path). Report corners that force a micro tool, so the owner can decide whether the design can open them up.
- **Check:** The plan lists the smallest internal radius per pocket and the tool chosen for it.

### CAM-CAD-006: Leftover workholding and joints in the design
- **Status:** vetted
- **Source:** owner:2026-12-14 ("Fusion can take a long time to process CAM regenerations ... We should be conscious of trimming older manufacturing models and setups that are no longer being used ... the CAD design file ... might have workholding and joints that are no longer needed ... You can review and then ask me if things need to be removed")
- **Applies when:** working in the design behind a manufacturing document, or when CAM regeneration is slow
- **Rule:** List workholding components, fixtures, joints and helper bodies in the linked design that no current setup uses (by Setup > Fixture, Stock, Model and op selections), components hidden or suppressed for a long time, and broken joints (they stay in the timeline and cost compute). Ask the owner before removing any of them; never remove on your own. Removing a component a setup still references breaks that setup, so check references first.
- **Check:** The hand-off lists the unused items with the setups checked, and the owner's answer.

