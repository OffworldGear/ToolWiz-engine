# Version history relevant to CAM, API and MCP (VER-)

Fusion builds are numbered `v.27xx.x.xx`. No Autodesk source uses a "v90" label; if that name means
something specific in this project, add a `VER-` entry for it. Source for all rows: `[SRC-52 DOC]`
unless noted. "BI" = release notes flag backwards-incompatible changes.

| ID | Build / date | CAM-relevant changes |
|---|---|---|
| VER-01 | v.2606.1.22, 21 Jan 2026 | Not captured (release-note page truncated); re-check. |
| VER-02 | Feb 2026 | Haas/Renishaw add-ins moved to Python 3.14; MDM API search. |
| VER-03 | v.2701.1.15, 2 Mar 2026 (BI) | Blend intermediate drive curves; Trim / Delete Passes / Leads & Links edits for 3D Adaptive and 3D Pocket `[EXT]`; optional GPU in-process stock; machine auto-transparency in simulation; drilling trim-through-bottom re-enabled; API: reference tools for operations. Fix: Steep & Shallow with tapered mills missing cusp height. |
| VER-04 | v.2702.1.47, 13 Apr 2026 (BI) | Thread milling Automatic/Standard methods; 2D tool orientation options; multi-axis box clearance `[EXT]`; Steep & Shallow angle threshold incl. perpendicular passes; Machine Builder playback; API scripts from Autodesk Assistant. Fix: rest machining cutting air. |
| VER-05 | v.2703.1.11, 27 May 2026 (BI) | 3D Pocket flat area detection improved; Hole Template Editor search; API UCS support. |
| VER-06 | v.2704.1.15, 6 Jul 2026 (BI) | Blend entry/exit passes; **3+2 Clearing/Roughing** `[EXT]`; Machine Shallow Areas for Ramp; Legacy Toolpath Calculation Format option; IPS undo/redo; API TypeScript beta. Fixes: 3D Adaptive rest machining air-cutting with ball cutters. 17 Jul: MCP bulk component property editing. |
| VER-07 | v.2704.1.23, 9 Jul 2026 | Fix: GPU simulation missing tool-to-fixture collisions. |
| VER-08 | v.2705.1.11, 3 Sep 2026 | Part Alignment 2-axis method `[EXT]`; asymmetric tolerances for Probe WCS/Geometry; **holders from imported solids**; polar machining options; **drilling Trimmed** collision mode; Surface Manager for Rotary Offset Roughing / Rotary Contour `[EXT]`; Deburr point reduction; Geodesic Straighten Cuts at Boundaries; Steep & Shallow cusp stepdown near walls; TypeScript API GA. Fixes: hole recognition tapping tools; rotary collision avoidance. 15 Sep: Fusion Compute MCP public beta `[SRC-65 BLOG]`. |
| VER-09 | v.2706.1.14, 20 Oct 2026 | Turning groove Tool Limit. |
| VER-10 | v.2707.1.23, 30 Nov 2026 (BI) | **Machine Builder spindle/table collision checked during toolpath calculation**; Steep & Shallow **automatic cusp-based stepdown** `[EXT]`; red highlighting of ambiguous CAM selections after model change; NC Program attributes to posts as JSON. API: hole-recognition methods retired for `...WithInput` versions, `ToolPreset.supportedStockMaterials`, `CAM.activeContainer` (see API-11) `[SRC-67 DOC]`. Fixes: rest machining with angled WCS; Deburr ignoring tool-axis limits; Model override on 2D Chamfer; retract lead-out feed; pecking on cusp-cleanup/wall passes. `[SRC-78 BLOG]` |
| VER-11 | Announced 6 Oct 2026 (planned) | Full turn-mill machine simulation; Instant Prismatic Machining and pocket/hole/fillet recognition for automated CAM; System Modeler workflow automation; local documents. Not shipped as of this baseline. `[SRC-79 BLOG]` |
