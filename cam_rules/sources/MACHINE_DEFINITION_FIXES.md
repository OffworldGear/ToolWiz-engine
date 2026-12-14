---
title: Proposed changes to Fusion machine "Speedio S500X2 T200A" (Matt chose it 2026-12-14)
status: proposed; Matt edits the cloud definition himself or approves a scripted edit
---
| # | Setting | Now | Proposed | Source |
|---|---|---|---|---|
| 1 | Spindle max speed | 0 (unset) | 16,000 rpm | Matt 2026-12-14 |
| 2 | Tool count | 100 | 21 | Calibration_Macros\README.md (pockets 20/21), ATCTL.NC |
| 3 | Tool limits (21-tool, 16k) | unset | gauge-line length L1 <= 160 mm, holder D2 <= 55 mm, L2 <= 145 mm, D1 <= 40 mm, mass <= 2 kg | SX2 advanced manual p.3-24 |
| 4 | Multi-axis feed mode | programmed feedrate (FPM) | Inverse time (minutes), max 9999.999; or DPM combination if Matt prefers. FPM is only valid with TCP, and the C00 path here runs TCP off. | Guide §8.7; post defineMachine; NC manual §9.1.3 |
| 5 | Post property "Use A-axis" (hasAAxis) | n/a | must stay OFF when this definition is on the setup (post errors otherwise; sim needs axes from the definition) | Guide §9.1; post lines 682-704 |
| 6 | A pivot | (431.79, 432.98, 978.61) mm | verify: design A axis is at Y 431, Z 995 (16.4 mm higher than 978.61 if same frame). Measured COR on machine is in G58 (X-253.9676 Y-196.8943 Z191.5, machine coords). | MCP read; POSSM1.NC |
| 7 | A range | unlimited | keep unlimited (T-200A is a continuous servo rotary); optional preference none | catalog |
| 8 | Feeds for A | - | A max rate 100 min-1 = 36,000 deg/min (50 min-1 in high-inertia mode) | catalog |
| 9 | Post | OWG v3_3 | Matt said current post is v3_8_6; point the definition at v3_8_6 once it is in the cloud library | memory 2026-12-11 |
| 10 | Fixture attach | only "table" (child of A) | fine for parts on the rotary; parts on the fixed riser/zero point need a separate non-rotating attach or a separate definition | MCP read |
| 11 | Output unit | metric=true | keep; Brother runs metric only | Matt |

## Update 2026-12-14 (after reading document copies, read-only)
- All 15 setups in FLSHSliderPawlsManufacture use a Document copy of "Speedio S500X2 T200A" identical to cloud except post (v3_7 2 in the copy, v3_3 in cloud). NC programs there name 6 different posts (v3_3 x24, Hi-Fly G54dot2NewLine x19, ProbeGeo 6-2-26 x5, v3_8 x3, v3_8 2 x2, ProbeGeo 5-29 x2).
- 4axisTest (older test) setups use "S500X2 with Rotary v2" copy; its 4 rotary programs had NO machine selected and used post property hasAAxis=TRUE, so those were not machine-simulated with rotary kinematics.
- **#6 pivot: DROPPED.** Pivot (432.98, 978.61) matches the T200A axis in its own sim model S500X1-21T_wT200A_RiserForMachineModel v5.
- Still needed: #1 spindle 16000; #2/#3 tool count 21 and size limits; #4 feed mode (only matters for simultaneous A; 3+1 indexing unaffected); #9 one current post.
- New: max feed/rapid 20 m/min in chosen vs 30 feed / 50,50,56 rapid in Rotary v2 (50/50/56 m/min is the published S500X2 rapid spec as I recall it; verify against the manual); only affects cycle-time estimates.
- Tool units mixed per setup (most inch, T99 mm, T2/T7/T14 vary): unit of each tool must be checked, not assumed by tool number.
