---
title: Fusion machine definitions and SpeedioWithRotary model (read-only MCP read, 2026-12-14)
source: Fusion desktop MCP on CADCAM, readOnly scripts; SpeedioWithRotary v47 unmodified
---
# Document "SpeedioWithRotary" (project Workholding, mm)
- Components: T200A right v1 (+ RL96A-66-T200), S500X1-21T_Assy (CAD model is S500X1, not X2), RiserW/ZeroPointSC96-275.
- No CAM setups, no Document machine, only rigid joints (no motion joints).
- T200A on the RIGHT (+X), faceplate facing -X. A axis parallel to X at Y=431, Z=995 (design coords), on table Y centreline, 220 mm above table top (Z=775). Table X -300..300, Y 231..631. T200A+RL96 X 232..437 (overhangs table ~137). Mount plate Z 775..825. Riser X -177..99, Y 293..569, top Z 875; riser to RL96 face ~133 mm in X.

# Cloud machine library (local library empty). Units converted from raw cm.
Common A-D: chain Z>head; Y>X>A>table. Vectors Z(0,0,1) Y(0,-1,0) X(-1,0,0) A(-1,0,0). A unlimited, home 0, reset Never. Feed mode "programmed feedrate" (not DPM / inverse time). Singularity 10 deg / cone 3 deg / tol 0.04 mm. Sim model attached. Only attach part "table" is a child of A (riser parts rotate with A in sim).

| | Name (file) | Travels / home | A pivot (mm) | TCP | Post | Spindle / tools |
|---|---|---|---|---|---|---|
| A | Speedio S500X2 T200A (Generic 3-axis 3.mch) | X-500..0 Y-400..0 Z-300..0, home 0 | (431.79, 432.98, 978.61) | off | OWGMods...v3_3.cps (metric) | unset / 100; only one with retract/reconfigure |
| B | S500X2 with Rotary v2 (Generic 3-axis.mch) "T200 right, Silver CNC zero point left" | X-500..0 Y-400..0 Z0..300, home Z300 | (-2.5, 181, 995) | off | brother speedio6-6-24 (highflycnc)_G54dot2NewLine.cps | 16000, D150xL200 / 99; probably uses this design |
| C | SPEEDIO S500Xd1 | X±250 Y±200 Z-300..0 | (279.87, 0, 220) | ON | brother speedio6-6-24 (highflycnc).cps | 16000, D110xL250 / 21 |
| D | Speedio S500Xd1 14T 10K w/ T-200A (Skyler) | X±250 Y±200 Z-300..0 | (296.39, 975, -84.28) | off | same as B | 10000 / 300 |
| E | Generic 3-axis (Brother X500 from generic 3axis) | X-500..0 Y-400..0 Z-700..0 | none | - | same as C | 16000, D80xL180 |

# Issues for rules / machine file
1. No definition matches the real machine fully: A has the current post but no spindle/tool limits; B has limits but an old post. Neither has 21 tools / L160 limit.
2. B pivot Y=181 vs design A-axis Y=431 (250 mm off) if same frame. Unconfirmed.
3. All use programmed-feedrate multi-axis feed with TCP off: wrong for simultaneous A on a C00 without TCP (need DPM or inverse time).
4. Only E (3-axis) matches what posted the programs on the control.
5. Fusion print() output stopped returning after a >1 MiB dump in the read session; restart Fusion (after saving FLSHSliderPawlsManufacture, which has unsaved changes).
