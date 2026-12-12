# 20 Stock awareness

Every operation must know what material is actually in front of the tool: the raw stock, what earlier operations left,
and what this operation must leave for the next one.

### CAM-STOCK-001: Stock is defined from the real blank
- **Status:** provisional
- **Source:** practice
- **Applies when:** creating a setup
- **Rule:** Set the setup's stock to the real blank: a sized box or cylinder with the actual offsets, or a solid body of the saw-cut / previous-op shape. Do not leave Fusion's default "relative size box" with zero offsets unless the blank is truly that size.
- **Why:** Adaptive, rest machining, Face and simulation all plan from the stock; a wrong stock means air cutting or a full-width surprise.
- **Check:** Setup > Stock mode and sizes are stated in the plan and match the owner's blank.

### CAM-STOCK-002: Second-op stock comes from the first op
- **Status:** provisional
- **Source:** practice
- **Applies when:** a part is flipped or re-clamped
- **Rule:** Use "From preceding setup" for the stock of the next setup (where Fusion offers it for this workflow), so the second op knows what the first left.
- **Check:** Simulation of the second setup starts from the first setup's result.

### CAM-STOCK-010: Roughing leaves stock thicker than its own errors
- **Status:** provisional
- **Source:** repo:docs/USER_GUIDE_AND_CAVEATS.md (B.2); repo:docs/STRATEGY_DEFINITIONS.md (stock-to-leave proposal)
- **Applies when:** setting stock to leave on a roughing op
- **Rule:** Radial stock after roughing must exceed the rougher's predicted deflection plus its scallops (ToolWiz `recommended_radial_stock_in`). Starting values by the tool that removes it: 1/16 in 0.002 in, 1/8 in 0.004 in, 1/4 in 0.006 in, 3/8 in and over 0.008 in; more in stainless and titanium. Where ToolWiz predicts more, use ToolWiz.
- **Why:** Too little stock leaves bare or work-hardened patches; too much loads a small finishing tool like a rougher.
- **Check:** Each roughing op's stock is at least ToolWiz's recommendation; no `stock_radial_low` finding.

### CAM-STOCK-011: The owner's stock to leave is kept
- **Status:** vetted
- **Source:** owner:2026-11-13 (repo:docs/HANDOFF.md: "the owner's stock to leave is kept")
- **Applies when:** changing an existing op
- **Rule:** Never change stock to leave the owner set, including negative stock (for example -0.005 in for anodize allowance). The agent may propose stock only on a roughing op with stock enabled and zero.
- **Check:** Stock values on existing ops are unchanged in the write preview.

### CAM-STOCK-012: A finishing pass gets the stock it expects
- **Status:** vetted
- **Source:** repo:docs/STRATEGY_DEFINITIONS.md (check "A finishing pass finds the stock it expects"); field-log:docs/FIELD_TEST_LOG.md (scallop planned at 0.003 in, roughing left 0.0059 in)
- **Applies when:** a finishing or semi-finishing op follows roughing
- **Rule:** The stock the finishing op is calculated for equals what the previous op leaves, including corners the rougher could not reach. If roughing leaves more than the finishing pass is meant to take, add a semi-finishing pass or reduce the roughing stock.
- **Check:** For each finishing op, state "expects X, receives Y" in the plan; Y within the strategy's range.

### CAM-STOCK-013: Thin finishing stock in tough alloys
- **Status:** provisional
- **Source:** repo:docs/STRATEGY_DEFINITIONS.md ("0.02 mm ... too thin for stainless and titanium")
- **Applies when:** finishing stainless or titanium
- **Rule:** Never leave a finishing stock thinner than several times the holder's runout plus the edge radius (in practice not under about 0.001 in on small tools in these alloys); the finishing tool must cut a real chip on every flute.
- **Why:** Rubbing work-hardens the surface and wears the tool.
- **Check:** The finishing op's radial stock is at or above the semi-finishing table value for stainless and titanium.

### CAM-STOCK-014: Negative stock is for straight walls only
- **Status:** provisional
- **Source:** repo:docs/USER_GUIDE_AND_CAVEATS.md (B.1)
- **Applies when:** a negative stock to leave is used to compensate push-off
- **Rule:** Prefer a zero-stock spring pass or cutter wear compensation at the control. If negative stock is used, check corners, lead-ins and dwell points in simulation for overcut.
- **Why:** Where the tool slows, it deflects less and the negative stock overcuts.
- **Check:** Simulation comparison shows no gouge at corners and entries.

### CAM-STOCK-020: Rest machining uses the right source
- **Status:** provisional
- **Source:** fusion-docs:https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/GUID09E44604-DAD8-47D6-ADC6-C100869DE724.htm (3D Adaptive reference; catalogue STK-04, SET-04)
- **Applies when:** a rest machining or rest roughing op
- **Rule:** 3D ops: use "From previous operation(s)" when earlier ops define the remaining material, "From setup stock" only when it is truly the blank (also rest file, bodies, or a reference tool on Scallop); set Ignore Stock Less Than / Detection Limit above the tolerance. 2D ops know only the previous tool's diameter and corner radius (2D Adaptive also its taper and shoulder length), not real stock: check corners in simulation. Between setups use Stock "From preceding setup" with "Continue rest machining". Check the rest stock preview before generating.
- **Check:** The rest source is named in the plan.

### CAM-STOCK-021: Thin walls are cut while supported
- **Status:** provisional
- **Source:** repo:docs/USER_GUIDE_AND_CAVEATS.md (B.3)
- **Applies when:** walls under about 0.080 in or floors under about 0.060 in
- **Rule:** Rough both sides in stepped Z levels so uncut stock supports the wall from behind; finish each side in alternating steps where the wall is tall. Leave the thin-wall finishing until last.
- **Check:** The plan notes the thin walls and the order chosen.

### CAM-STOCK-030: Simulate against stock, every time
- **Status:** vetted
- **Source:** practice; see `80_VERIFICATION.md` CAM-VER-010
- **Applies when:** before any hand-off
- **Rule:** Run Simulate with stock on and collisions on; compare the result to the model. The setup is not done until the comparison shows no gouge and only the expected stock left.
- **Check:** See CAM-VER-010.
