---
title: Brother S500X2 + T200A facts for the CAM rule book
source_folder: C:\Users\matti\OneDrive\CNC\Brother (shop PC, read-only)
extracted: 2026-12-11
---
# Brother S500X2 / CNC-C00 / T-200A: facts for CAM rules

Every fact cites a file under `C:\Users\matti\OneDrive\CNC\Brother\`. "Manual" page refs are the
Brother page footers. Status suggestion for imports: **provisional** (from OEM manual or the
machine's own backup) or **proposed** (from shop notes or post comments, not OEM-verified).

## 1. Rotary axis (T-200A)
| Fact | Source | Suggested status |
|---|---|---|
| Rotary is the **A axis, parallel to X**. | `Calibration_Macros\README.md` header; `Backup of machine\BackupOct30-2026Updated\MACRO_CHANGES_SUMMARY.md` (O8670 `G53 G0 A0.`) | provisional |
| T-200A comes in **right-handed and left-handed** versions; both `T200A left.STEP` and `T200A right.STEP` exist in `S500X1\T200A Rotary\`. **The mounting side on this machine is not stated anywhere in the folder.** | `Brother Manuals\T200A Rotary\T-200A_T-200Ad_Catalog.pdf` spec table "Type" | open: ask Matt |
| Roller gear cam drive, preloaded cam followers (catalog says backlash is eliminated). Gear ratio 1/20. | Catalog p.2 features + spec table | provisional |
| Max speed **100 min-1** (50 min-1 in high-inertia mode). | Catalog spec table | provisional |
| Indexing accuracy **<=10 arc-sec**, repeatability **<=4 arc-sec**; ISO 230-2 bidirectional positioning <=20 s, repeatability <=10 s. (10 arc-sec is about 4.8 um at 100 mm radius.) | Catalog spec table | provisional |
| Clamp: pneumatic mechanical + servo clamp. Clamp torque **480 N·m** at 0.5 MPa; max allowable momentary torque 720 N·m (unclamping may be needed after). | Catalog spec table, notes *5 | provisional |
| Load 100 kg (200 kg with support table); allowable work inertia 1.0 kg·m² (4.0 in high-inertia mode); allowable unbalance 5.0 kg·m. | Catalog spec table | provisional |
| Center height 170 mm; through hole 70H7. | Catalog spec table | provisional |
| 0-180° index time: 1.02 s clamp mode, 0.45 s unclamp mode. Catalog says light cuts can run unclamped on motor torque "depending on the machining load". | Catalog p.2 | provisional |
| T-200A is listed for S300X2/X1, **S500X2**/X1, R450X2/X1, R650X2/X1 (CNC-C00). | Catalog note *7 | provisional |

## 2. Simultaneous 4-axis and controller limits (NC Programming manual, `Brother Manuals\C00 Programming Manuals\NC_Programming manual.pdf`)
| Fact | Source |
|---|---|
| `G01` accepts **3 linear axes + 1 additional axis** per block. Two additional axes in one block -> alarm <<Invalid Command>>. Rotary feed is in deg/min. So **simultaneous XYZA cutting is supported by the control** (whether the option is enabled on this machine is still unconfirmed). | §3.3.1, p.3-17 |
| Helical (G02/G03 + out-of-plane axis): only **one** linear + one additional axis allowed out-of-plane. | §3.3.2.5 |
| `G93` inverse-time feed exists (§9.1.3). Under G93, helical, spiral, conical and circle-cutting commands alarm <<Command not possible during inverse time feed>>. Rule: with G93 output, arcs must be linearised. | §9.1.3; p.3-xx notes 18 |
| Positioning-method user param: "linear interpolation type 1" alarms when 2+ additional axes move in one G00. | §3 positioning (G00) |
| Exact stop is always forced on a block that clamps and on the next block that unclamps an additional axis (cycle-time cost for every index). | p.3-29 |
| During coordinate rotation, G28-G30, G52/G92, G131/G132, plane changes and G68.2 alarm <<During Rotational Transformation>>. | §3 coordinate rotation notes |

## 3. Clamp M-codes
| Fact | Source |
|---|---|
| **M442 = A unclamp, M443 = A clamp** (M440/M441 B, M444/M445 C). | NC Programming manual §12.5.4, M-code list |
| After **M442**, automatic A clamp/unclamp is **off** until M443. After **M443**, automatic clamp/unclamp is back on (the control clamps/unclamps around each A move itself). | §12.5.2-12.5.4 (same wording for B/C) |
| An A move in the **same block** as M442/M443 -> <<Invalid command>>. Another axis in the same block starts moving before the clamp finishes. | §12.5.x examples |
| M30 / reset / stop-level-5 alarm re-clamps. Clamp retry alarm suggests the cut was too heavy while unclamped. | §12.5.2 notes |
| Post behaviour: `COMMAND_UNLOCK_MULTI_AXIS` emits M442 only if `useClampCodes` is on **or** the section is simultaneous; `COMMAND_LOCK_MULTI_AXIS` emits M443 **whenever** A is enabled, regardless of `useClampCodes`. Default `useClampCodes=false`. | `PostProcessors\LatestOWGPost-USE THIS\OWGMods-edwildgoose6-24-26-patched-v3_3.cps` lines ~2109-2135, 337 |

## 4. Rotary fixture offset (G54.2) and COR
| Fact | Source |
|---|---|
| `G54.2 Pn` (n=1..8) enables rotary fixture offset (option). It recomputes work zero from the rotation center + reference vector as A turns. User param chooses whether XYZ physically move on G54.2/rotation (Type 2) or only absolute coords change (Type 1). | `Brother Manuals\C00 Rotary Fixture Offset Function.pdf` ch.12-14 §1-2 |
| Shop convention: **COR stored in G58** (backup: X-253.9676 Y-196.8943 Z191.5), paired with `G54.2 P1..P8` on its **own line**. Post WCS list has "G5x\nG54.2 Pn" entries and emits `G54.2 P0` at every section end that used it. | `Calibration_Macros\README.md`; `BackupOct30-2026Updated\POSSM1.NC`; post lines 522-531, 2212-2217 |
| Shop rotary-move practice: `G91 G28 Z0` before any A move, overshoot -2° then approach in +A (unidirectional). Comment calls it "worm-gear backlash", which conflicts with the catalog's roller-gear-cam claim; harmless but the reason is unverified. | `Calibration_Macros\O5101.NC` |
| User param "Z-axis height to prohibit travel of additional axes" (No. 0076) blocks manual/handle A rotation below a Z height. | SX2 Operation manual for advanced personnel §5.10.1; `PostProcessors\PostProcessorChangeLog_05-17-2026.md` |

## 5. Machine envelope and tooling (S500X2)
| Fact | Source |
|---|---|
| Travel **X 500 (±250) / Y 400 (±200) / Z 300**; table 600 mm long. | SX2 advanced manual §2.3.2 (p.2-5) |
| Spindle options 10,000 / 16,000 / 27,000 min-1, BT30 (BBT30 big-plus option), pull stud MAS-P30T-2. **Which option this machine has is not in the folder.** Fusion programs on the control use S11999/S12000. | SX2 advanced manual tool table p.3-24 |
| **21-tool magazine** (master gauge T98 in pocket 21, probe T99/H99 in pocket 20). For the 21-tool spec: tool **L1 <= 160 mm**, L2 <= 145 mm, D1 <= 40, D3 <= 46; D2 <= 110 (10k) / 55 (16k) / 50 (27k); M <= 3/2/2 kg; M×H <= 180/100/50 kg·mm; magazine total <= 35 kg. Balance G2.5 at >= 22,000 min-1. | SX2 advanced manual p.3-24; `Calibration_Macros\README.md`; `ATCTL.NC` |
| User param 0125 "Table load weight" sets rapid time constants (250 default); heavy fixtures on the rotary should be entered. | `Operation manual(data) X2.pdf` param 0125 |

## 6. Control / tool table conventions
| Fact | Source |
|---|---|
| Metric G21, **Tool Memory Type C**, tools 1-99. Diameter wear (`#12000+T`) is stored as **diameter**; geometry diameter `#13000+T` must stay 0 (Fusion wear-mode comp). | `BackupOct30-2026Updated\MACRO_VARIABLES_REFERENCE.md` §1 |
| `#100-#199` are overwritten by every Blum macro; persistent `#500-#999` registry is in that file. Max 4 nested G65 levels. | same |
| Probing: Blum TC52 (O8700-O8717), Laser NT (O8601-O8688), Z-Nano (O8914-O8918), KinematicsPerfect (O8500-O8561). | same |

## 7. Post processor facts (`PostProcessors\LatestOWGPost-USE THIS\OWGMods-edwildgoose6-24-26-patched-v3_3.cps`, newest in "USE THIS")
- Requires user params **0039** (allow G49 without Z) and **0053** (multiple M-codes per block) = on. (header)
- Tool change is `G100 T.. X Y G43 Z H D S M3 [coolant]` in one block; G100 can preload next tool with `L`. (flow doc)
- **SM4054** alarm if G49 is emitted while TLO is active away from Z home; fixed in Stage 3 by retracting `G91 G28 Z0` before G49 (manual §4.2.3 note 2). Default safe retract is G28. (header)
- DPRNT needs POPEN first or **SM4041**; stray PCLOS gives **CM4023**. (header, manual §6.6.2)
- `M298 L1-L6/L21-23` smoothing auto-chosen by stock-to-leave: >=0.5 mm L2 rough ... <=0.05 mm L5 finish; off for drilling/probing. (flow doc)
- A axis (`hasAAxis`): table axis [1,0,0], range ±360, **no TCP**, feed DPM or G93 (`useInverseTime`). AC trunnion: A -30..120. G68.2 optional (`useTiltedWorkplane`). (lines 682-704, flow doc)
- `tolerance` 0.002 mm, `minimumChordLength` 0.25 mm, `highFeedrate` 20000 mm/min. 4-decimal mm output (sub-micron option). (lines 98-119)
- `Calibration_Macros\README.md` mentions a newer `v3_8_6.cps` that is **not in this folder** (probably in the fusion-360-post-processors repo).

## 8. Gaps (not found in the folder)
1. Rotary mounting side (left vs right) and its X position on the table.
2. Spindle option (10k/16k/27k max RPM).
3. Whether the simultaneous 4-axis and rotary-fixture-offset options are enabled (SYSC*.NC parameter backups are binary/undocumented).
4. A Fusion machine definition (.mch) for S500X2 + T-200A. Programs on the control (O1001/O1006/O1007) were posted from **"Generic 3-axis"**; the `Brother Simulation Models - Fusion 360.zip` holds only M200Xd1, M300Xd1, U500Xd1 models and a TCPC post. Machine-simulation awareness needs one built.
5. Autodesk's Fusion post processor manual: not in this folder. The "post review" exists only as the OWG patch notes / flow .docx files and the Gemini-written `PostProcessorChangeLog_05-17-2026.md` (treat the latter as proposed; e.g. it says G54.1 P1-P48 while the post allows P1-300).
6. A-axis soft limits; T-200A install manual is the T-200Ad (D00) version.

## 9. Owner's answers (2026-12-11)
- Rotary mounted on the **right side** of the table facing the machine; correct in the owner's Fusion machine model (closes gaps 1 and 4: a machine model exists; the older programs were posted from Generic 3-axis).
- Blum laser tool setter in the **back-left corner** is not in the machine model.
- Spindle: **16k, non-dual-contact** (closes gap 2). A dual-contact spindle may come later.
- Installed options: **G54.2**, **High Accuracy**, **Sub-micron**. Simultaneous 4-axis: still unconfirmed.
- Current post: **v3_8_6** (Blum laser tool settings still being tuned). Section 7 was read from v3_3.
