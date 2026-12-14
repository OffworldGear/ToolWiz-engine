# 75 Tool life and production pace

The shop is moving into production (owner, 2026-12-12). The aim is the fastest cycle that still gives **predictable**
tool life: no tool breaking without warning, and no tool wearing fast enough to move parts out of tolerance between
planned checks. The Blum Laser NT tool setter measures wear so offsets can follow it, but checks are planned, not
constant. Prototype work uses the same tools and the same settings.

This file holds no cutting numbers. Operating points come from `70_FEEDS_AND_SPEEDS.md`; lives and limits come from
the maker, the owner or `TOOL_LIFE_LOG.md`.

### CAM-LIFE-001: Production pace with predictable tool life is the goal
- **Status:** vetted
- **Source:** owner:2026-12-12 ("we need to speed up our process as much as possible, but we do not want to push tools so hard that they break unpredictably or they wear too fast and ruin the accuracy of our parts ... a middle of the road solution that keeps tool life reasonable that also lets us machine fast enough to meet our production goals"; "we can plan on production as the primary use case")
- **Applies when:** every plan, production or prototype
- **Rule:** Choose strategies, tools and operating points for the shortest cycle time that meets all three conditions: (1) no tool is expected to fail before its planned life, (2) wear between planned checks stays inside the wear budget of the features the tool finishes, (3) every safety and verification rule passes. When two options meet the conditions, take the faster. When speed and predictable life conflict, predictable life wins and the hand-off says what the faster option would have cost.
- **Why:** In production a broken tool or an out-of-tolerance batch costs more than the seconds saved; a cycle that is slower than it needs to be costs on every part.
- **Check:** The plan states, per tool, the operating point (CAM-FEED-013), the planned life (CAM-LIFE-002) and the wear check interval (CAM-LIFE-003).

### CAM-LIFE-002: Every production tool has a planned life
- **Status:** provisional
- **Source:** owner:2026-12-12 (tool life must be reasonable and predictable); practice; owner:2026-12-13 (review delegated to the agent; promoted as sound practice, LESSONS-013)
- **Applies when:** any tool in a setup that will run more than a few parts
- **Rule:** State a planned life per tool, in parts or in minutes of cutting, with its source: the maker's published life data, the owner's figure, or the last logged run of this tool in this material and strategy (`TOOL_LIFE_LOG.md`). With no source, mark the life "unknown, first run sets the baseline" and plan a wear check early in the run (CAM-LIFE-003). Never estimate a life from memory (CAM-PROC-003).
- **Why:** A tool changed on a plan does not break in the cut; a life that was never written down cannot be improved.
- **Check:** The plan's tool table has a planned life and a source for every tool.

### CAM-LIFE-003: Measure wear on a plan, not all the time
- **Status:** provisional
- **Source:** owner:2026-12-12 ("Because we have the Blum Laser NT tool setter, we can measure wear and adjust accordingly, but we still don't want to be doing that all of the time"); repo:cam_rules/sources/BROTHER_S500X2_T200A.md (Laser NT macros O8601-O8688; diameter wear in #12000+T)
- **Applies when:** production runs
- **Rule:** Give each tool a wear check interval and a wear limit. Finishing tools on toleranced features are checked most often; roughing tools only for breakage and at their planned life. The **wear budget** for a finishing tool is the share of the tightest tolerance band it finishes that the plan allots to wear: 25 % by default (set by the agent under the owner's delegation, 2026-12-13; a starting value to tune from `TOOL_LIFE_LOG.md`, and the owner may change it). State the resulting wear limit in the plan. At a check, measure with the Laser NT; inside the limit, update the wear offset (diameter wear, CAM-TOOL-009) and carry on; past the limit, change the tool. If offsets need adjusting more often than the planned interval, the operating point is too high: step down (CAM-FEED-015). The post's laser tool-setting output (v3_8_6) is still being tuned, so read those blocks before the first run (CAM-MACH-020).
- **Why:** The laser makes wear measurable, but every check costs cycle time and attention; the operating point should be set so the planned checks are enough.
- **Check:** The plan lists, per tool, the check interval, the wear limit and what happens at the limit.

### CAM-LIFE-004: Check small tools for breakage before the next tool follows them
- **Status:** proposed
- **Source:** practice; repo:cam_rules/sources/BROTHER_S500X2_T200A.md (Laser NT macros)
- **Applies when:** unattended or production runs with tools of 1/8 in and under, and any tool whose breakage would wreck the next one (a drill before a tap, a rougher before a small finisher)
- **Rule:** Run a laser broken-tool check after the tool's last cut and before the dependent tool starts. Stop the program on failure.
- **Why:** A small tool can break without a sound; the next tool then meets uncut material.
- **Check:** Posted code shows the breakage check after each listed tool.

### CAM-LIFE-005: Separate roughing and finishing tools on toleranced features
- **Status:** provisional
- **Source:** practice
- **Applies when:** a feature with a tolerance or finish requirement, in production
- **Rule:** Finish with a tool that does no roughing in the same run, so it only ever removes finishing stock (CAM-STOCK-012) and wears slowly and evenly. A tool may do both only on untoleranced features or when the magazine is full (21 pockets, 20 and 21 taken, CAM-MACH-004); say so in the plan.
- **Why:** Roughing wear on a finishing tool changes the size and finish it cuts, and it does so unevenly along the flutes.
- **Check:** No tool appears in both a roughing and a finishing op on a toleranced feature without a note.

### CAM-LIFE-006: Back off the right variable
- **Status:** provisional
- **Source:** practice (general tool-wear behaviour: surface speed drives heat and flank wear, chip load and engagement drive edge load and deflection); owner:2026-12-12 (middle of the road, not overly conservative)
- **Applies when:** lowering or raising an operating point for tool life, breakage, deflection or finish
- **Rule:** Treat surface speed and chip load as separate levers. For flank wear, heat or built-up edge, lower surface speed first. For chipping, breakage, deflection or poor wall accuracy, lower radial or axial engagement first, then chip load. Never run under the maker's minimum chip load: a tool that rubs wears faster than one that cuts, and work-hardens stainless and titanium. When raising (CAM-FEED-015), raise chip load before surface speed. Do not lower both at once "to be safe".
- **Why:** Slowing everything costs cycle time and often shortens life; the right lever fixes the cause.
- **Check:** Every change from the default operating point names the lever moved and the reason.

### CAM-LIFE-007: Log every production run per tool
- **Status:** provisional
- **Source:** owner:2026-12-12 (step up after a clean run needs a record of the run); repo:cutlog.py (ToolWiz cut log and calibration)
- **Applies when:** after any run the owner reports on
- **Rule:** Add a row to `TOOL_LIFE_LOG.md` for each tool that ran: tool (part number, T number), material, strategy, operating point in percent for speed and chip load, parts or minutes cut, wear measured at each check, how the run ended (planned change, wear limit, chipping, breakage, chatter), and the next step proposed (CAM-FEED-015). Where the owner uses ToolWiz's cut log, enter the cut there too so the engine's calibration sees it. Ask the owner for the figures; never fill in a result that was not reported.
- **Why:** The log is the only evidence for stepping up, and the first warning of a setting that is too high.
- **Check:** Each completed run has rows in the log; each non-default operating point cites one.

### CAM-LIFE-008: Sister tools when the run outlasts the tool
- **Status:** provisional
- **Source:** practice; owner:2026-12-13 (review delegated to the agent; promoted as sound practice, LESSONS-013)
- **Applies when:** a tool's planned life is shorter than the run or the unattended period
- **Rule:** Plan a scheduled tool change at the planned life, or load a duplicate (sister) tool and switch to it at that point, within the magazine's free pockets. Say which in the plan.
- **Check:** For every tool, planned life >= run length, or the plan names the change point.
