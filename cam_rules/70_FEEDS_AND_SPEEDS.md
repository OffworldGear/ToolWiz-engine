# 70 Feeds and speeds

The agent does not choose cutting numbers. It gets them from the tool maker's published data when the part number is known,
checked against ToolWiz (the shop's calibrated engine); from ToolWiz alone when there is no maker data; or from the owner, and it checks that they fit the declared strategy and the operation's real engagement.

## Where numbers come from

### CAM-FEED-001: Retired, replaced by CAM-FEED-010
- **Status:** retired
- **Source:** owner:2026-12-11 (manufacturer first, see CAM-FEED-010)
- **Rule:** Was "ToolWiz first, then the maker, then ask". Replaced by CAM-FEED-010, which makes the maker's published data the default and ToolWiz the check.

### CAM-FEED-010: The manufacturer's published data is the default
- **Status:** vetted
- **Source:** owner:2026-12-11 ("always default to the manufacturers for a particular tool if the part number is specified and you can find the manufacturers speeds and feeds data in their published data"); owner:2026-12-12 (start at 65 %, compare with other vendors and ToolWiz)
- **Applies when:** any speed, feed, chip load, depth or stepover for a tool
- **Rule:** When the tool's part number is known and the maker publishes speeds and feeds for it (catalog, website, calculator, PDF chart), start from that data for the material and strategy, at the operating point set by CAM-FEED-013. Also run ToolWiz for the same tool, material, engagement, stickout and holder (CAM-FEED-013), and compare the maker with similar tools from other vendors (CAM-FEED-014). With no part number or no published data, use ToolWiz. With neither, ask the owner.
- **Why:** The maker knows its own geometry, grade and coating; ToolWiz knows the shop's machine, holder and setup; other vendors show whether this maker's chart is cautious or optimistic.
- **Check:** The hand-off names the maker's document (URL or catalog page, retrieval date) for each tool, the maker's low / mid / high values, ToolWiz's value and the chosen value.

### CAM-FEED-011: Retired, replaced by CAM-FEED-013
- **Status:** retired
- **Source:** owner:2026-12-12 (start at 65 % for production, see CAM-FEED-013)
- **Rule:** Was "use the maker's middle value; only suggest moving when ToolWiz sits in an outer third". It never wrote above the middle of the range. Replaced by CAM-FEED-013, which starts at 65 % and keeps the check of where ToolWiz sits.

### CAM-FEED-013: Start at 65 % of the maker's range, limited by ToolWiz
- **Status:** vetted
- **Source:** owner:2026-12-12 ("Our tools are primarily 1/4 in and smaller so the spindle rigidity is not a critical issue. So 65% is a good starting point"; production is the primary use case); owner:2026-12-11 (outside the maker's min / max needs a deeper analysis; at an extreme, understand it and notify); repo:docs/HANDOFF.md (0 / 50 / 100 % aggressiveness = bottom / middle / top of the vendor range)
- **Applies when:** every tool with maker data (CAM-FEED-010), production and prototype work alike
- **Rule:** Put the maker's range for surface speed and for chip load (adjusted for the op's radial engagement and the maker's own chip-thinning rule) on a 0 to 100 % scale, min to max.
  1. **Default operating point:** 65 % on both scales for name-brand tools. A tool with a logged operating point for this material and strategy (CAM-FEED-015, `TOOL_LIFE_LOG.md`) uses the logged point instead. Unbranded tools stay at 50 % (CAM-FEED-005).
  2. **ToolWiz limit:** run ToolWiz at the same aggressiveness (65 %, or the logged point) for the same tool, material, engagement, stickout, holder and machine. If ToolWiz's result is lower than the maker's value because of a real constraint (deflection, spindle power or torque, rpm limit, runout, chip thinning), use the lower value and name the constraint in the hand-off. Tools over 1/4 in always get this power check (CAM-MACH-003).
  3. **Never below the maker's minimum chip load.** If a constraint forces the chip load under the maker's minimum, reduce depth or width of cut instead (CAM-LIFE-006).
  4. **Position report:** state where the written value sits on the maker's scale. 90 to 100 % is an extreme: tell the owner why before writing. Outside the maker's min / max is a significant discrepancy: write nothing until CAM-FEED-012 has run.
- **Why:** The shop is moving into production and wants the fastest cycle that keeps tool life predictable. On tools of 1/4 in and under, the tool, not the BT30 spindle, is normally the limit, so the middle of the chart leaves speed unused.
- **Check:** The hand-off shows, per tool: maker min / max, the written value, its position in percent for speed and chip load, ToolWiz's value and limiting constraint.

### CAM-FEED-014: Compare the maker with similar tools from other vendors
- **Status:** vetted
- **Source:** owner:2026-12-12 ("Sometimes a manufacturer is conservative and other times they are aggressive depending on the company. We can compare to other vendors of similar tools and coating to get a good idea and also check with Tool Wiz"); repo:docs/TOOL_RECOMMENDER.md; repo:data/model_v2/consensus_by_vendor.json
- **Applies when:** every tool with maker data, the first time it is used for a material and strategy
- **Rule:** Compare the maker's range with at least two other vendors' published data for a similar tool: same diameter, flute count, similar flute length and coating family, same material and strategy. Use ToolWiz's vendor charts first (`consensus_by_vendor.json`, `toolwiz_tool_advice`, `toolwiz_alternative_tools`), then the vendors' own published charts. Classify the maker as **conservative** (its maximum is below the others' middle), **typical**, or **aggressive** (its 65 % point is above the others' maximum). Report the classification. For a conservative maker, propose a higher starting point to the owner; for an aggressive maker, propose starting at the top of the other vendors' range instead. Do not apply either without the owner's OK (CAM-PROC-004). Record the classification in `TOOL_LIFE_LOG.md` so it is done once per tool, material and strategy.
- **Why:** 65 % of a cautious chart and 65 % of an optimistic chart are different cuts.
- **Check:** The hand-off lists the vendors compared, their ranges with sources, and the classification.

### CAM-FEED-015: Step up after a clean run, step down after a bad one
- **Status:** provisional
- **Source:** owner:2026-12-12 (yes to proposing a step up after a tool runs a job cleanly); practice (step size and the clean-run test are this book's starting values, to be tuned from the log)
- **Applies when:** planning a job with a tool that has a logged run in the same material and strategy
- **Rule:** A run is **clean** when the tool reached its planned life (CAM-LIFE-002) with no breakage or chipping, wear at each planned check inside its limit (CAM-LIFE-003), parts in tolerance, and no chatter reported. After a clean run, propose a step up of 5 to 10 points on the maker's scale for the next run, chip load first, then surface speed (CAM-LIFE-006). Never past the maker's maximum or a ToolWiz constraint (CAM-FEED-013), and one step per run. After a run that was not clean, propose a step down of 10 points on the scale that explains the failure (speed for flank wear and heat, chip load or engagement for chipping, breakage and deflection) and log the cause. Every step is shown in the write preview (CAM-PROC-004) and logged (CAM-LIFE-007).
- **Why:** A fixed starting point is only a guess; the log is what finds the fastest setting that still gives predictable life on this machine.
- **Check:** Each operating point that differs from 65 % cites its `TOOL_LIFE_LOG.md` entry.

### CAM-FEED-012: Diagnose a significant discrepancy and propose a fix
- **Status:** vetted
- **Source:** owner:2026-12-11 ("we need a mechanism to understand why Tool Wiz is different and propose a solution")
- **Applies when:** CAM-FEED-013 finds ToolWiz outside the maker's range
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
- **Applies when:** finishing ops and any op whose stepdown / stepover the agent does not change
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
- **Rule:** Name-brand tools are HP grade; tools with no name brand are standard grade. Unnamed tools run at 50 % aggressiveness unless the owner says otherwise; name-brand tools start at 65 % (CAM-FEED-013).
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
