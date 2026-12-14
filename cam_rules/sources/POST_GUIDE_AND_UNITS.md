---
title: Post Processor Training Guide facts + Matt's 2026-12-14 machine answers
source: Autodesk "Post Processor Training Guide" (CAM Post Processor Guide 2/2/24), uploaded by Matt 2026-12-14
---
# Owner answers (Matt, 2026-12-14)
- Spindle max **16,000 min-1**.
- **4-axis option ON**, G54.2 ON, High Accuracy ON, Sub-micron ON.
- Machine runs **metric only**. Fusion documents mostly metric; **tool library usually in inch** -> every rule that reads tool geometry or feeds must check units.
- Fusion design "SpeedioWithRotary" is the intended machine-simulation model.

# Guide facts that change rules (section refs are the guide's)
1. **Machine simulation needs a Machine Definition with the rotary axis in it.** "You cannot use this property to define the rotary axes if you wish to use machine simulation" and a sim-capable post may not call machineConfiguration.set--- / setMachineConfiguration (§9.1). Our post's `hasAAxis` property path calls setMachineConfiguration in defineMachine and errors if both a CAM machine and hasAAxis are set (post lines 682-704). Rule: for sim-aware 4-axis work, hasAAxis=false and the A axis comes from the S500X2+T200A Machine Definition.
2. With a received Machine Definition, the post skips its own setMultiAxisFeedrate block (inside `if (!receivedMachineConfiguration)`), so **multi-axis feed mode (DPM vs inverse time) comes from the Definition's Multi-Axis tab** (§8.7, §1.5.3). Guide: prefer inverse time if supported; C00 supports G93 but no arcs in G93 (NC manual §9.1.3).
3. Machine Definition holds kinematics (up to 3 linear + 2 rotary, spindle, table), rotation vector, range, pivot Offset and Reset under Advanced, plus post, output folder, and multi-axis/retract/singularity settings (§1.5.3). Locations: Document, My machines (local/linked/cloud), Fusion Library. Shop PC local folder %APPDATA%\Autodesk\CAM360\machines is empty.
4. Part placement for sim: Setup "Part Attach Point" and "Table Attach Point" (§9.2); post can read getPartAttachPoint / getTableAttachPoint (§9.3).
5. Units: numeric post properties are **unitless** (no conversion) unless declared kind:"spatial" string properties (§5.1.7). The OWG post's `safeProbeFeedrate` and `toolBreakageTolerance` are plain numbers, so their meaning depends on the output unit.
6. `toPreciseUnit()` converts at 25.4 mm/in; **`toUnit()` uses 25 mm/in** (§3.3.1 table). The OWG post uses `toUnit(480, MM)` for default home Z (harmless in metric output, wrong by ~1.6% in inch output). Rule: post edits use toPreciseUnit for real dimensions.
7. Output unit defaults to the model's unit but can be overridden in the Post dialog (§1.5.1); `operation:tool_unit` tells the post the tool's own unit (§5.11 dump sample). Rule: Brother is metric-only -> force mm output (post `unit = MM` in onOpen, §5.2.1) or verify the dialog every time.
