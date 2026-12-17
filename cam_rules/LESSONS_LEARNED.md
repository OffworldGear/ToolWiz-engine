# Lessons learned

A dated log of what happened on real parts, in simulation, or in the owner's reviews, and what it changed in the rules.
Newest at the bottom. IDs are never reused.

Format:

```markdown
### LESSONS-NNN (YYYY-MM-DD): short title
- **Where:** part / setup / operation, Fusion version if relevant
- **What happened:** facts, numbers, quotes
- **Cause:** what was wrong (or "unknown")
- **Rule change:** rule IDs created, changed, promoted or retired (or "none")
- **Evidence:** link to the field log, a screenshot path, a commit
```

---

### LESSONS-001 (2026-11-14): Finishing feeds written for the wrong engagement
- **Where:** Op1EndCap7075 / Op2EndCap7075, Flat34, Scallop4 (6), 2D Contour7, 2D Contour239 (4); 1/16 in tools
- **What happened:** The advisor's plan wrote feeds computed for ToolWiz's default 0.002 in skim, doubling the feed (25.56 to 51.03 in/min) on ops that cut a different engagement.
- **Cause:** The plan used ToolWiz's recommended engagement, not the op's own.
- **Rule change:** CAM-FEED-002 (vetted), CAM-FEED-003.
- **Evidence:** docs/FIELD_TEST_LOG.md entries 3, 9, 10.

### LESSONS-002 (2026-11-14): Chamfer mill and ball computed as square end mills
- **Where:** Op1EndCap7075 > Trace1 (2) (chamfer mill T19); Scallop4 (6) (1/16 in ball)
- **What happened:** A chamfer-mill Trace got a roughing STOP and a suggestion to swap in an end mill; a ball scallop got a flat end mill suggestion "3026 % faster".
- **Cause:** Classification by strategy name only; tool type ignored.
- **Rule change:** CAM-API-007 (vetted); CAM-SETUP-013.
- **Evidence:** docs/FIELD_TEST_LOG.md entries 4, 5.

### LESSONS-003 (2026-11-15): Relative heights read as 3 in depths
- **Where:** Prep / Op1 / Op2 EndCap setups, several contours and drills
- **What happened:** Depths of about 3 in on tools with 0.19 to 0.5 in flutes.
- **Cause:** Heights "from selection" are offsets; an absolute top minus an offset bottom gave the WCS height (vise bottom centre).
- **Rule change:** CAM-LINK-001, CAM-API-003 (vetted); CAM-SETUP-001.
- **Evidence:** docs/FIELD_TEST_LOG.md, "Depths of about 3 in".

### LESSONS-004 (2026-11-22): Fusion v90 update broke two operations
- **Where:** FLSHLockPawl setup: a 2D Contour using `cleanCriticalEdgesToSize`, and Parallel10
- **What happened:** After the Fusion v90 update the two ops stopped working and were suppressed by the local session so the rest of the setup could proceed.
- **Cause:** Not yet known: the parameter's handling changed in v90. A separate fix is proposed (make ToolWiz tolerant of the new parameter, with a fallback).
- **Rule change:** CAM-API-001 (vetted).
- **Evidence:** session "CAM setups optimization for FLSHLockPawl" (2026-11-22); details to be added when the fix lands.

### LESSONS-005 (2026-11-15): Silent writes
- **Where:** Speeds & Feeds dialog
- **What happened:** The owner never saw a suggested feed before it was written.
- **Rule change:** CAM-PROC-004 (vetted).
- **Evidence:** docs/FIELD_TEST_LOG.md entry 20.

### LESSONS-006 (2026-11-15): Tapping feed not tied to pitch
- **Where:** Op2 Drill27 (4), Drill34 (2), M1.6 x 0.35 tap
- **What happened:** Feeds of 10.77 and 39.37 in/min at 1765 rpm; rpm x pitch is 24.32 in/min.
- **Rule change:** CAM-FEED-006 (vetted).
- **Evidence:** docs/FIELD_TEST_LOG.md, the owner's independent review.

### LESSONS-007 (2026-12-11): Manufacturer data is the default
- **Where:** owner's instruction in the project thread
- **What happened:** The owner set the order: the maker's published data first when the part number is known, ToolWiz to say where in the maker's range the setup belongs, and a diagnosis whenever the two disagree significantly.
- **Rule change:** CAM-FEED-001 retired; CAM-FEED-010, 011, 012 added (vetted).
- **Evidence:** owner:2026-12-11.

### LESSONS-008 (2026-12-11): Extensions and feed bands
- **Where:** owner's instructions in the project thread
- **What happened:** The owner asked that the rules know which Fusion extensions (Manufacturing, Design, Simulation and others, possibly renamed under new plans) are available, and use their features (toolpath trimming, Probe Geometry, Deburr, 4-axis continuous, ...) only when present. He also confirmed: ToolWiz outside the maker's min / max needs deeper analysis; in range but at an extreme needs an explanation and a notice.
- **Rule change:** CAM-EXT-001 to 005 added; CAM-FEED-011 bands revised (extreme = outer 10 %).
- **Evidence:** owner:2026-12-11.

### LESSONS-009 (2026-12-11): The Speedio has a rotary table
- **Where:** owner's answer in the project thread
- **What happened:** The owner confirmed the Speedio S500X2 has a Brother T-200A rotary table and a CNC-C00 controller (the controller name was an open question in docs/HANDOFF.md).
- **Rule change:** CAM-EXT-004 rewritten; CAM-MACH-005 added; `machines/speedio_s500x2.json` gains `rotary_axes` and `controller_status`. The Fusion docs sweep's EXT entries were promoted into the 05 table and CAM-EXT-001, CAM-EXT-005.
- **Evidence:** owner:2026-12-11; Brother T-200A specification page.

### LESSONS-010 (2026-12-11): Brother manuals, machine backup and post read
- **Where:** shop PC folder C:\Users\matti\OneDrive\CNC\Brother (read only)
- **What happened:** Facts collected with file and manual section: A axis parallel to X, C00 limits for simultaneous 4-axis and G93, M442 / M443 clamp codes, G54.2 rotary offsets, travels and magazine limits, post requirements. Gaps: rotary mounting side, spindle option (ToolWiz assumes the 16k option per docs/HANDOFF.md), whether the simultaneous and G54.2 options are enabled, no Fusion machine definition. Clamp torque disagrees between Brother's web page (280 N m) and the catalog PDF (480 N m).
- **Rule change:** CAM-MACH-004 rewritten (provisional), CAM-MACH-005 updated, CAM-MACH-006, 007, 008, 011 and CAM-TOOL-009 added, CAM-MACH-020 and CAM-EXT-004 updated; machine profile extended.
- **Evidence:** cam_rules/sources/BROTHER_S500X2_T200A.md.

### LESSONS-011 (2026-12-11): Owner's answers on the Speedio
- **Where:** owner's answers in the project thread
- **What happened:** Current post is v3_8_6 (Blum laser settings still being tuned). Rotary is on the right side of the table facing the machine, and correct in the owner's Fusion machine model. The Blum laser tool setter in the back-left corner is not modelled. Spindle is 16k non-dual-contact (dual contact may come later). G54.2, High Accuracy and Sub-micron are installed. Simultaneous 4-axis still unconfirmed.
- **Rule change:** CAM-MACH-011 rewritten (use the shop model, vetted), CAM-MACH-012 added (laser setter not modelled), CAM-MACH-008 to provisional, CAM-MACH-020 and CAM-EXT-004 updated; machine profile and SHOP_ENTITLEMENTS updated.
- **Evidence:** owner:2026-12-11.

### LESSONS-012 (2026-12-12): Production pace, 65 % starting point, step-ups, rules usable by any AI
- **Where:** owner's answers to the critical review of the rule book, in the project thread
- **What happened:** The review found no tool life rules and a feeds default that never wrote above the middle of the maker's range. The owner decided: production is the primary use case (as fast as possible, but no unpredictable breakage and no wear that ruins accuracy; the Blum Laser NT measures wear but should not be needed constantly); 65 % of the maker's range is the starting point because tools are mostly 1/4 in and under, so the BT30 spindle is not the limit; the agent may propose a step up after a clean run; makers differ, so compare with other vendors of similar tools and coating and with ToolWiz; the rules must be usable by other AIs and tools.
- **Cause:** The book was written as guards against mistakes, not as a way to reach the best setting.
- **Rule change:** CAM-FEED-011 retired; CAM-FEED-013, CAM-FEED-014 (vetted) and CAM-FEED-015 (provisional) added; CAM-FEED-010 and CAM-FEED-005 reworded; new `75_TOOL_LIFE.md` (CAM-LIFE-001 vetted, CAM-LIFE-002 to 008 provisional or proposed) and `TOOL_LIFE_LOG.md`; CAM-TOOL-040 added; "Claude" replaced by "the agent" throughout; `rules.json` export and `AGENTS.md` added. Remaining review gaps drafted as proposed or provisional rules: `45_MATERIAL_STRATEGY.md` (CAM-MAT-001 to 030), `65_HOLES_AND_THREADS.md` (CAM-HOLE-001 to 012), CAM-SETUP-030 to 033 (tolerance to pass plan), CAM-VER-050 (first-run prove-out); CAM-VER-040 now reviews the three longest ops.
- **Evidence:** project thread, 2026-12-12.

### LESSONS-013 (2026-12-13): Owner delegated the review of unvetted rules
- **Where:** project thread, after PR 5 listed 97 rules not yet vetted
- **What happened:** The owner said: "I need to trust you on this one. You are more of an expert than me."
- **Cause:** The owner cannot judge each machining-practice rule himself; evidence has to come from cuts, not from a read-through.
- **Rule change:** The agent reviewed the 30 proposed rules. 20 promoted to `provisional` (followed, and named in each hand-off). 10 stay `proposed` because they need a test in the shop's Fusion or on the machine, or an owner decision that is still open: CAM-SUB-101 to 105, CAM-API-008, CAM-SETUP-024, CAM-FEED-008, CAM-CAD-003, CAM-LIFE-004. No rule was promoted to `vetted`: that status still means the owner confirmed the specific rule or a logged cut proved it. Defaults set under the delegation: wear and deflection each get 25 % of a tolerance band (CAM-LIFE-003, CAM-SETUP-031); "tight" starts at a 0.002 in total band (CAM-SETUP-030). Unbranded tools stay at 50 % (CAM-FEED-005, the owner's own earlier decision).
- **Evidence:** project thread, 2026-12-13.
### LESSONS-014 (2026-12-14): Post guide, units and the 4-axis option
- **Where:** owner's answers and the Autodesk Post Processor Training Guide he uploaded
- **What happened:** Spindle max 16,000 rpm; simultaneous 4-axis option ON; machine metric only while the tool library is usually inch; "SpeedioWithRotary" is the intended simulation model. The guide says a rotary from a post property cannot be machine-simulated, a received Machine Definition sets the multi-axis feed mode, numeric post properties are unitless, and `toUnit()` converts at 25 mm/in.
- **Rule change:** CAM-MACH-011 rewritten, CAM-MACH-013, 014, 015 and CAM-API-010 added (015 from a read-only MCP read of the owner's machine definitions: none fully matches, all use programmed-feedrate multi-axis feed), CAM-MACH-007, 020 and CAM-EXT-004 updated; machine profile and SHOP_ENTITLEMENTS updated.
- **Evidence:** cam_rules/sources/POST_GUIDE_AND_UNITS.md.

### LESSONS-015 (2026-12-14): Reference machine definition chosen
- **Where:** owner's answer in the project thread
- **What happened:** The owner picked "Speedio S500X2 T200A" (cloud library) as the real definition. Fixes proposed: 16,000 rpm, 21-tool limits, inverse-time multi-axis feed, v3_8_6 post with hasAAxis off, A pivot Z check, riser not rotating with A.
- **Rule change:** CAM-MACH-011 and 015 updated; CAM-MACH-016 added (older 4axisTest rotary programs had no machine and hasAAxis on, so were never machine-simulated; six posts in use); CAM-API-010 notes mixed tool units within one setup. Pivot concern dropped: the 15 production setups' document copy has a pivot matching its own model. Machine profile `fusion_machine_definition` records the reference and pending fixes.
- **Evidence:** cam_rules/sources/MACHINE_DEFINITION_FIXES.md.

### LESSONS-016 (2026-12-14): Slow regeneration and document hygiene; post status
- **Where:** owner's message in the project thread
- **What happened:** The owner noted Fusion can take a long time to regenerate CAM after design changes or for no clear reason, and asked that stale setups, manufacturing models, workholding and joints be reviewed and raised with him before removal. Current post is v3_8_6 (PostProcessors folder on the shop PC); its Blum laser and Z-Nano tool-measurement updates are untested.
- **Rule change:** CAM-PROC-008 and CAM-CAD-006 added (review, ask, never delete alone); CAM-MACH-020 updated.
- **Evidence:** owner:2026-12-14.

### LESSONS-017 (2026-12-14): Cleanup review of FLSHSliderPawlsManufacture
- **Where:** FLSHSliderPawlsManufacture and 4axisTest (read-only review)
- **What happened:** Three O-numbers (0095, 0098, 0099) shared with another job in the same output folder, with the files on disk belonging to the other job; 30 empty NC programs; 2 unused models and 2 unused machines; 508 document tool entries for 41 distinct tools; broken joints; some adaptives at 0.005 mm tolerance. The v3_8_6 post file sits in a different folder than the owner named, next to a newer v3_8_7.
- **Rule change:** CAM-VER-031 added (unique O-numbers, STOP); CAM-SETUP-025 added (tolerance); CAM-PROC-008 and CAM-CAD-006 lists extended; CAM-MACH-020 post location to confirm.
- **Evidence:** cam_rules/sources/FILE_REVIEW_2026-12-14.md.
