# 45 Material strategy

How the material being cut changes the tool, the strategy and the coolant. These rules say **what kind** of choice to
make; every number (surface speed, chip load, depth, width) still comes from the maker's data and ToolWiz
(`70_FEEDS_AND_SPEEDS.md`). All rules here start as `proposed` or `provisional`: they are general practice, not yet
proven on the shop's parts. Promote them from `LESSONS_LEARNED.md` and `TOOL_LIFE_LOG.md`.

The material of a job is a ToolWiz family and alloy (`toolwiz_search_materials`, `data/material_sets.json`). Name it in
the plan; never plan from "aluminium" or "steel" alone.

## Choosing the tool for the material

### CAM-MAT-001: Use the maker's tool series for the material
- **Status:** provisional
- **Source:** practice; repo:docs/TOOL_RECOMMENDER.md; owner:2026-12-12 (tools that make the most sense for the materials being cut); owner:2026-12-13 (review delegated to the agent; promoted as sound practice, LESSONS-013)
- **Applies when:** choosing a tool for a cutting op
- **Rule:** Pick, from the master library, a tool whose maker lists this material group as a primary application for that series (geometry, flute count, helix, coating and grade are designed together). A general-purpose tool is the fallback and is flagged in the plan. If the library has no tool for the material, say so and propose one (`toolwiz_tool_advice`, `toolwiz_alternative_tools`) instead of running a tool the maker rates as unsuitable.
- **Why:** The series, not one attribute, is what the maker's speeds and tool life are published for.
- **Check:** The plan's tool table has a column "maker's rating for this material" with the catalog page.

### CAM-MAT-002: Flute count follows chip room
- **Status:** provisional
- **Source:** practice; owner:2026-12-13 (review delegated to the agent; promoted as sound practice, LESSONS-013)
- **Applies when:** choosing between tools of the same diameter
- **Rule:** Aluminium and other gummy non-ferrous alloys need large flute valleys: use the low flute counts the maker offers for them, and the lowest count for slotting and deep pockets. Steels, stainless and titanium use higher flute counts for a stiffer core, and the highest counts only where radial engagement is light (adaptive roughing, finishing), never in a full slot. Take the actual counts from the maker's series for the material (CAM-MAT-001) and let `toolwiz_alternative_tools` compare them.
- **Why:** Packed chips break small tools; too few flutes in a hard alloy wastes feed and stiffness.
- **Check:** No high-flute-count tool in a full-width slot; the plan gives the reason for each flute count.

### CAM-MAT-003: Coating matches the material
- **Status:** provisional
- **Source:** repo:oversight_engine.py (coating fit check); repo:cam_rules/40_TOOLING_CAPABILITY.md (CAM-TOOL-008); practice
- **Applies when:** choosing a tool
- **Rule:** Use the coating the maker specifies for the material. In aluminium, avoid aluminium-bearing coatings (AlTiN, TiAlN class) and prefer the maker's non-ferrous coating or a polished uncoated tool; in steels, stainless and titanium, use the maker's coating for that group. An unknown coating is flagged, never guessed (CAM-TOOL-008).
- **Why:** The wrong coating causes built-up edge in aluminium and early wear in hard alloys.
- **Check:** No coating-fit finding from the Setup Advisor.

### CAM-MAT-004: Corner radius for roughing tough alloys
- **Status:** provisional
- **Source:** practice; owner:2026-12-13 (review delegated to the agent; promoted as sound practice, LESSONS-013)
- **Applies when:** roughing steels, stainless or titanium where the part allows a floor radius or a finishing pass follows
- **Rule:** Prefer a corner-radius end mill over a sharp-corner one for roughing. Check that the radius is no larger than the model's floor fillet or that a finishing op removes what it leaves (CAM-STOCK-012).
- **Why:** A sharp corner is the first part of the tool to chip, and a chipped corner ends the tool's life early and unpredictably.
- **Check:** Each sharp-corner roughing tool in these materials has a reason in the plan.

### CAM-MAT-005: Largest tool that fits, shortest reach that clears
- **Status:** provisional
- **Source:** repo:docs/TOOL_RECOMMENDER.md ("A larger tool is almost always faster unless the cut is fully engaged"; stickout changes removal rate by a factor of 3); repo:cam_rules/40_TOOLING_CAPABILITY.md (CAM-TOOL-001, CAM-TOOL-005)
- **Applies when:** choosing roughing tools
- **Rule:** Rough with the largest diameter the feature allows (slot width, inside corner radius, CAM-CAD-005) and the shortest flute length and stickout that reach the depth (CAM-TOOL-005). Follow with smaller tools as rest machining only where the large tool cannot reach (CAM-SETUP-011). Confirm the gain with CAM-TOOL-040.
- **Why:** Stiffness rises steeply with diameter and falls steeply with stickout; both decide how fast and how accurately the tool can cut.
- **Check:** For each roughing op, the plan states the largest tool the feature allows and why the chosen one is that size.

## Strategy by material

### CAM-MAT-010: Aluminium: clear the chips, use the spindle
- **Status:** provisional
- **Source:** practice; repo:cam_rules/30_MACHINE_AWARENESS.md (CAM-MACH-002, CAM-MACH-003); owner:2026-12-13 (review delegated to the agent; promoted as sound practice, LESSONS-013)
- **Applies when:** aluminium and other free-cutting non-ferrous alloys
- **Rule:** The limits are usually spindle speed, chip evacuation and chip welding, not tool wear. Plan for the top of the spindle's range where the maker's data allows (CAM-MACH-002), keep chips out of pockets and slots (coolant or air aimed at the cut, CAM-MAT-020; helical entry sized per CAM-LINK-016; fewer flutes in slots, CAM-MAT-002), and never recut chips in a deep pocket.
- **Why:** Welded or recut chips, not abrasion, are what break small tools in aluminium.
- **Check:** The plan names how chips leave each pocket and slot deeper than about one tool diameter.

### CAM-MAT-011: Steels: steady load and heat into the chip
- **Status:** provisional
- **Source:** practice; owner:2026-12-13 (review delegated to the agent; promoted as sound practice, LESSONS-013)
- **Applies when:** carbon, alloy and tool steels
- **Rule:** Rough with constant-engagement strategies (Adaptive) at the maker's radial engagement for the series, so heat leaves in the chip. Do not mix intermittent coolant with high-speed dry cutting on coated carbide: follow the maker's coolant statement for the series (CAM-MAT-020). On hardened steel, use only tools the maker rates for that hardness.
- **Why:** Uneven engagement and thermal shock chip carbide edges.
- **Check:** The plan gives the maker's engagement and coolant statement for each steel roughing tool.

### CAM-MAT-012: Stainless and titanium: never rub, never dwell
- **Status:** provisional
- **Source:** repo:cam_rules/20_STOCK_AWARENESS.md (CAM-STOCK-013); repo:cam_rules/60_LINKING_AND_ENTRY.md (CAM-LINK-012); practice
- **Applies when:** austenitic and precipitation-hardening stainless, titanium alloys, nickel alloys
- **Rule:** Keep every flute cutting a real chip: chip load at or above the maker's minimum (CAM-LIFE-006), finishing stock thick enough to cut (CAM-STOCK-013), no spring passes that only rub. No dwell in the cut and no feed drop to near zero in corners: use arc lead-in and lead-out (CAM-LINK-014), corner blending (Minimum Cutting Radius) and constant-engagement roughing with light radial and full axial engagement. Ramp angles follow CAM-LINK-012. Coolant is required unless the maker says otherwise (CAM-MAT-020).
- **Why:** These alloys harden where a tool rubs or pauses, and the next pass then cuts the hardened skin.
- **Check:** Simulation shows no plunge or stop on a finished wall; no finishing op is below the maker's minimum chip load.

### CAM-MAT-013: Cut direction is climb unless there is a reason
- **Status:** provisional
- **Source:** fusion-docs:docs/fusion-reference/06-common-passes-linking.md PAS-07 ("climb usually gives a better finish in metal but needs a rigid machine")
- **Applies when:** every milling op
- **Rule:** Use climb milling for carbide tools. Use conventional only for a stated reason (a thin wall that climb would pull in, a hard skin or scale on the first pass, a hand of cut that requires it) and "Both ways" only for roughing where the maker allows it. Name the direction in the plan for any op that is not climb.
- **Why:** Climb cutting starts each chip thick and gives longer tool life and better finish on a machine without backlash.
- **Check:** The op's direction is Climb, or the plan gives the reason.

## Coolant

### CAM-MAT-020: Coolant is chosen per material and tool, and checked in the code
- **Status:** provisional
- **Source:** practice; repo:cam_rules/80_VERIFICATION.md (CAM-VER-030 reads coolant in the posted code); owner:2026-12-13 (review delegated to the agent; promoted as sound practice, LESSONS-013)
- **Applies when:** every cutting op
- **Rule:** Set each op's coolant from the maker's statement for the tool series in this material (flood, air, mist, through-tool, or dry) and the machine's fitted options, which the owner confirms once in `SHOP_ENTITLEMENTS.md`. Deep holes, slots and pockets need coolant or air that reaches the cut. Never leave Fusion's default coolant unreviewed. If a chatter or wear problem is reported, check coolant before changing feeds.
- **Why:** Coolant decides chip evacuation in aluminium and tool life in stainless and titanium; the wrong mode on coated carbide in steel cracks edges.
- **Check:** The plan's tool table has a coolant column with its source; the posted coolant codes match (CAM-VER-030).

### CAM-MAT-030: Chatter is a finding, with a fixed order of fixes
- **Status:** provisional
- **Source:** practice; repo:cutlog.py (chatter is logged per cut); owner:2026-12-13 (review delegated to the agent; promoted as sound practice, LESSONS-013)
- **Applies when:** the owner reports chatter, or a finish shows it
- **Rule:** Log it (`LESSONS_LEARNED.md`, and the tool's row in `TOOL_LIFE_LOG.md`). Fix in this order and change one thing at a time: (1) shorten stickout or use a stiffer holder (CAM-TOOL-005, CAM-TOOL-006), (2) reduce radial engagement and keep the chip load, (3) change spindle speed up or down by a step the owner agrees, (4) change to a variable-pitch or different flute-count tool. Do not answer chatter by lowering the feed alone.
- **Why:** Lower feed with the same speed thins the chip and often makes chatter and wear worse.
- **Check:** The lessons entry names the fix that worked.
