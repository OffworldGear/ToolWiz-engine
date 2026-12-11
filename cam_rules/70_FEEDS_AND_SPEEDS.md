# 70 Feeds and speeds

Claude does not choose cutting numbers. It gets them from ToolWiz (the shop's calibrated engine), from the tool maker's
chart, or from the owner, and it checks that they fit the declared strategy and the operation's real engagement.

## Where numbers come from

### CAM-FEED-001: ToolWiz first, then the maker, then ask
- **Status:** vetted
- **Source:** repo:docs/SETUP_ADVISOR.md; repo:docs/HANDOFF.md (brand first, then Harvey + Helical default, then consensus)
- **Applies when:** any speed, feed, depth or stepover
- **Rule:** Use ToolWiz (`toolwiz_calculate_cut`, the Speeds & Feeds add-in, or a ToolWiz preset). Where ToolWiz falls back to the older v1 engine, or does not cover the tool (form tools, thread mills, substitutions), use the tool maker's chart. If neither exists, ask the owner.
- **Check:** Each op's numbers cite their source in the hand-off.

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
- A ToolWiz result from the v1 engine on a tool type v2 does not model (ball, bull nose, chamfer, thread mill, drills,
  taps): treat it as a starting point and cross-check the maker's chart.
- Vendor chart numbers above 1/8 in on the Speedio's 16k spindle without a ToolWiz power check (CAM-MACH-003).
