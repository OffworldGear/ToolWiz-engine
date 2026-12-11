# 70 Feeds and speeds

Claude does not choose cutting numbers. It gets them from the tool maker's published data when the part number is known,
checked against ToolWiz (the shop's calibrated engine); from ToolWiz alone when there is no maker data; or from the owner, and it checks that they fit the declared strategy and the operation's real engagement.

## Where numbers come from

### CAM-FEED-001: Retired, replaced by CAM-FEED-010
- **Status:** retired
- **Source:** owner:2026-12-11 (manufacturer first, see CAM-FEED-010)
- **Rule:** Was "ToolWiz first, then the maker, then ask". Replaced by CAM-FEED-010, which makes the maker's published data the default and ToolWiz the check.

### CAM-FEED-010: The manufacturer's published data is the default
- **Status:** vetted
- **Source:** owner:2026-12-11 ("always default to the manufacturers for a particular tool if the part number is specified and you can find the manufacturers speeds and feeds data in their published data")
- **Applies when:** any speed, feed, chip load, depth or stepover for a tool
- **Rule:** When the tool's part number is known and the maker publishes speeds and feeds for it (catalog, website, calculator, PDF chart), start from that data for the material and strategy. Also run ToolWiz for the same tool, material, engagement, stickout and holder, and compare (CAM-FEED-011). Claude may suggest the more conservative or the more aggressive part of the maker's range **only** when ToolWiz falls outside the middle of that range, and says which way and why. With no part number or no published data, use ToolWiz. With neither, ask the owner.
- **Why:** The maker knows its own geometry, grade and coating; ToolWiz knows the shop's machine, holder and setup. The maker's range is the base and ToolWiz says where in it this setup belongs.
- **Check:** The hand-off names the maker's document (URL or catalog page, retrieval date) for each tool, the maker's low / mid / high values, ToolWiz's value and the chosen value.

### CAM-FEED-011: Where ToolWiz sits in the maker's range
- **Status:** vetted
- **Source:** owner:2026-12-11 ("outside of the Min/Max ... requires a deeper analysis. If it is in range, but at an extreme we should understand it and notify the user"; band edges are Claude's judgment as the owner asked); repo:docs/HANDOFF.md (0 / 50 / 100 % aggressiveness = bottom / middle / top of the vendor range)
- **Applies when:** every tool with maker data (CAM-FEED-010)
- **Rule:** Put the maker's range for surface speed and chip load (adjusted for the op's radial engagement and the maker's own chip-thinning rule) on a 0 to 100 % scale, min to max, and place ToolWiz's value on it. Bands:
  - **Middle (33 to 67 %):** use the maker's middle value; no suggestion.
  - **Outer thirds (10 to 33 %, 67 to 90 %):** use the maker's middle value and suggest moving toward the conservative or aggressive end, quoting ToolWiz's limiting constraint (deflection, power, torque, rpm limit, chip thinning, runout).
  - **Extreme (0 to 10 %, 90 to 100 %):** still in range, but find out why ToolWiz is pinned there (the limiting constraint and the inputs that drive it) and tell the owner in the hand-off before writing anything at that end.
  - **Outside the maker's min / max:** a significant discrepancy. Do not write either number until CAM-FEED-012 has run.
- **Check:** The hand-off shows the position in percent for speed and chip load.

### CAM-FEED-012: Diagnose a significant discrepancy and propose a fix
- **Status:** vetted
- **Source:** owner:2026-12-11 ("we need a mechanism to understand why Tool Wiz is different and propose a solution")
- **Applies when:** CAM-FEED-011 finds ToolWiz outside the maker's range
- **Rule:** Work through these in order and stop at the first that explains the gap:
  1. **Inputs differ:** tool geometry (diameter, flutes, flute length, neck, corner radius), stickout, holder and runout, coating and grade (CAM-FEED-005), material and temper mapping, the op's real engagement (CAM-FEED-002).
  2. **Conditions differ:** the maker's chart assumes something this setup does not (stickout ratio, rigid machine, coolant, a stated depth / width); read the chart's footnotes.
  3. **Machine limits:** the maker's surface speed needs more than the spindle's max rpm, or the cut needs more power or torque than the 16k spindle has at that rpm (CAM-MACH-002). Here the maker's chip load at the reachable rpm is the answer, not a change to ToolWiz.
  4. **Chart lookup in ToolWiz:** ToolWiz used another maker's chart, the cross-vendor consensus or physics alone (no chart for this brand or size); check the `model_note` and the chart source in its result.
  5. **Engine behaviour:** none of the above; ToolWiz's physics or a constraint disagrees with the maker.
  Report to the owner: the gap (both numbers and percent), the cause found, and the proposed fix: correct the inputs (1), use the maker's value with a stated adjustment (2, 3), add the maker's chart to ToolWiz's vendor charts (`tests/benchmarks/v2/`) with its source (4), or log an engine issue (5). Log every case in `LESSONS_LEARNED.md`; a cause that repeats becomes a rule or a ToolWiz fix.
- **Why:** A discrepancy is either an input error, which hurts the cut, or a gap in ToolWiz, which hurts every later cut; both are worth finding.
- **Check:** Each significant discrepancy has a lessons entry naming its cause and fix.

### CAM-FEED-002: The feed fits the op's own engagement
- **Status:** vetted
- **Source:** field-log:docs/FIELD_TEST_LOG.md (entries 3, 9, 10: finishing feeds written for ToolWiz's own 0.002 in skim doubled the feed)
- **Applies when:** finishing ops and any op whose stepdown / stepover Claude does not change
- **Rule:** Compute the feed for the stepdown and stepover the op will actually cut (`at_current_engagement` / `keep_engagement`), never for ToolWiz's default engagement. A finishing op with no stepover gets no feed proposal until its engagement is known.
- **Check:** For every finishing op, the feed's basis is the op's own engagement.

### CAM-FEED-003: A finishing pass too heavy for its tolerance gets a lighter pass, not a slower feed
- **Status:** vetted
- **Source:** repo:docs/SETUP_ADVISOR.md (CAUTION `finish_cut_too_heavy`)
- **Applies when:** a finishing op whose engagement forces the chip load below 40 % of normal
- **Rule:** Reduce the stock it removes (add a semi-finish pass) rather than slow the feed into rubbing.
- **Check:** No `finish_cut_too_heavy` finding.

### CAM-FEED-004: Presets carry the strategy
- **Status:** vetted
- **Source:** owner:2026-11-15; repo:docs/STRATEGY_DEFINITIONS.md
- **Applies when:** every cutting op
- **Rule:** Link the preset named "<material> - <strategy>" for the cut. Fusion's generic presets ("Aluminum - Roughing") are not ToolWiz strategies and are replaced.
- **Check:** Preset names parse; none are Fusion generics.

### CAM-FEED-005: Tool grade by brand
- **Status:** vetted
- **Source:** owner:2026-11-16
- **Applies when:** running ToolWiz for a tool
- **Rule:** Name-brand tools are HP grade; tools with no name brand are standard grade. Unnamed tools run at 50 % aggressiveness unless the owner says otherwise.
- **Check:** ToolWiz inputs show the grade.

### CAM-FEED-006: Tapping feed equals rpm x pitch
- **Status:** vetted
- **Source:** field-log:docs/FIELD_TEST_LOG.md (M1.6 x 0.35 tap programmed at 10.77 and 39.37 in/min instead of 24.32); repo:docs/WORKFLOW.md
- **Applies when:** tapping ops
- **Rule:** The tapping feed equals spindle rpm x thread pitch exactly, even if the post computes it from pitch.
- **Check:** Feed / rpm = pitch within rounding.

### CAM-FEED-007: Scallop and chamfer feeds follow the web calculator's model
- **Status:** vetted
- **Source:** owner:2026-11-15 (third and fourth rounds); repo:docs/HANDOFF.md
- **Applies when:** scallop-type 3D finishing and chamfer mills
- **Rule:** Chamfer mills use the "Chamfering" calculation; 3D finishing uses the scallop calculation with chip load capped at the chart-guarded v2 finishing chip load.
- **Check:** The source of the numbers in the hand-off names these models.

### CAM-FEED-008: Write cutting data in one place
- **Status:** proposed
- **Source:** repo:docs/WORKFLOW.md (open question 1, suggested answer)
- **Applies when:** an op already has a ToolWiz preset
- **Rule:** Warn and point to the preset instead of writing different numbers directly on the op, so feeds are set in one place.
- **Check:** Ops linked to ToolWiz presets show "(preset)" values, not "(custom)".

## What not to trust

- A ToolWiz number for a substituted tool (CAM-SUB-006).
- A maker's number from memory: always cite the document (CAM-FEED-010).
- A ToolWiz result from the v1 engine on a tool type v2 does not model (ball, bull nose, chamfer, thread mill, drills,
  taps): treat it as a starting point and cross-check the maker's chart.
- Vendor chart numbers above 1/8 in on the Speedio's 16k spindle without a ToolWiz power check (CAM-MACH-003).
