---
title: Cleanup review: FLSHSliderPawlsManufacture (v29) and 4axisTest (v22)
date: 2026-12-14
method: read-only Fusion MCP scripts on CADCAM; nothing changed; regeneration not timed
---
# SAFETY: shared O-numbers (same output folder)
Posting one program overwrites the other's NC file. Files on disk (dated 2026-10-30) are the 17-4 programs, NOT the Nitronic ones.
| O# | Program 1 | Program 2 |
|---|---|---|
| 0095 | Nitronic Op1 onFixture | Op0Prep.25"17-4StockInVise |
| 0098 | Nitronic OP2 Flip on Fixture | Op1MultiSliderInVise17-4.25inStockOther |
| 0099 | Nitronic OP2 remove tabs | Op2MultiSliderInVise17-4.25inStock |
Empty programs also share 0180, 0200, 0201, 0206, 0240, 0241, 0245. Control memory not checked.

# FLSHSliderPawlsManufacture: 15 setups, 217 ops, 55 NC programs
1. **30 empty NC programs** (older SS .125, 416 hard, bronze, 510 bronze, brass, NiSilver, Op1/Op2SliderPawls + "Other").
2. **120 out-of-date toolpaths** in 7 setups: Op1SliderOnly(17-4PH) 27/31, Toughmet Op1 onFixture 23/25, Nitronic Op1 onFixture 22/24, Op2SliderOnly(17-4PH) 15/18, Nitronic OP2 Flip 13/16, Toughmet Flip Op(2) 12/13, Op0Prep17-4Stock 8/8. Biggest regen cost; archive finished setups or regenerate per setup.
3. 17 ops with errors (missing selections; e.g. Drill33 (10), Adaptive17 copies, Pocket5 (4), Deburr2/5 copies), 11 suppressed, 19 with no toolpath (overlapping).
4. Possible duplicate setups: ToughMet vs Nitronic 3-jaw prep (same model/fixture; feeds not compared).
5. Live programs on old posts: both MakeFixtureFor1.25"Rounds, Toughmet Op1 onFixture (OTHER), Op2SliderOnly(17-4PH).
6. Unused document machines: Generic 3-axis, S500X2 with Rotary v2 (pull in "autodesk 3ax..." and SpeedioWithRotary v47).
7. Document tools: 508 entries, 163 used, 336 unused, only 41 distinct (e.g. T12 1/16" finisher x72, T6 1/16" ball x64).
8. Unused manufacturing models: SliderOnlyBronze .25+Stock (2 Sliders) (102 bodies, ~10k faces); .125"SlidersOnVise (30 bodies, ~3.9k faces).
9. CAD: 221 timeline steps, 130 components, 88 bodies, 53 joints. Broken joints: Op2RigidWith.125Stock (ThinStockForSmallPartsInSS-Ti), Slider 9 (32mmToughmetRounds). Warnings: Rigid 5, Rigid 11 (attach to 1"x2"Stock). Not selected by any setup: 1"x2"Stock, WideStock, #10-32x1 screw, #10-32x1/8 screws :7/:8. Heaviest: ThinStockForSmallPartsInSS-Ti (4,458 faces), FLSHMainCADNoConfigurations (2,625; hidden Frame 1,281).
10. Tolerances: 28 scallop/parallel at 0.005 mm; most adaptives 0.010-0.015, a few 0.005 (fine roughing tolerance slows calculation).

# 4axisTest: 2 setups, 27 ops, 6 programs (small)
- Errors: 2D Contour4, Horizontal2, Contour4 (3). 2 unused "S500X2 with Rotary" machines; 4/11 tools unused. References SpeedioWithRotary v30 (record of old T200 test). NC files 2024-12-06 (O0612 2025-04-09). Suggest archive whole document.

# Post file
v3_8_6 is NOT in C:\Users\matti\OneDrive\CNC\Brother\PostProcessors. It is at C:\Users\matti\OneDrive\SoftwareDevelopment\fusion-360-post-processors-EdWildgoose-\OWGMods-edwildgoose6-24-26-patched-v3_8_6.cps (2026-11-23, byte-identical to v3_8.cps), next to a newer v3_8_7 (2026-12-13).

# Suggested order (on a saved copy, after Matt approves)
Renumber the 3 shared O-numbers -> remove 30 empty programs -> remove 2 unused models + 2 unused machines -> archive finished setups -> unused tools, broken joints.
