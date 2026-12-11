# Fusion CAD/CAM Reference Catalogue

A source-cited catalogue of Autodesk Fusion CAM (and CAM-relevant CAD) methods, written so that a
rules system can cite each technique by a stable ID. It records **what Fusion does and how Autodesk
says to use it**. It does not decide shop policy; the rules system (see the sibling "CAM strategy
rules" work) turns these facts into rules.

Baseline: Fusion build **v.2707.1.23 (30 Nov 2026)**, sources retrieved Dec 2026.

## Files and ID prefixes

| File | Prefix | Covers |
|---|---|---|
| [00-mcp-and-api.md](00-mcp-and-api.md) | `MCP-`, `API-` | Fusion MCP servers, CAM API objects, parameter names and units |
| [01-setup-stock-heights.md](01-setup-stock-heights.md) | `SET-`, `STK-`, `HGT-` | Setups, WCS, stock modes, rest stock between setups, heights |
| [02-toolpaths-2d.md](02-toolpaths-2d.md) | `TP2-` | 2D Adaptive, Pocket, Face, Contour, Slot, Trace, Chamfer, Engrave, Bore, Circular, Thread |
| [03-toolpaths-3d.md](03-toolpaths-3d.md) | `TP3-` | 3D Adaptive, Offset Roughing, Steep & Shallow, Scallop, Ramp, Horizontal, Flat, Morphed Spiral, Blend, Geodesic, Deburr |
| [04-multi-axis.md](04-multi-axis.md) | `MAX-` | 3+2, 4-axis/rotary, Swarf, Multi-Axis Contour, Multi-Axis Roughing, tool-axis collision avoidance |
| [05-holes-drilling-threads.md](05-holes-drilling-threads.md) | `DRL-` | Drill cycles, hole recognition, hole tool collision modes |
| [06-common-passes-linking.md](06-common-passes-linking.md) | `PAS-`, `LNK-` | Parameters shared by most toolpaths: tolerance, smoothing, stock to leave, compensation, retracts, leads, ramps |
| [07-tools-holders-library.md](07-tools-holders-library.md) | `TL-` | Tool types, libraries, presets, expressions, form mills, holders |
| [08-simulation-collision.md](08-simulation-collision.md) | `SIM-` | Shaft/holder modes, Surface Manager, stock simulation, machine simulation, issues |
| [09-probing-inspection.md](09-probing-inspection.md) | `PRB-` | Probe WCS, Probe Geometry, Inspect Surface, part alignment |
| [10-machines-post.md](10-machines-post.md) | `MCH-` | Machine library, kinematics, post linking, NC programs |
| [11-cad-for-cam.md](11-cad-for-cam.md) | `CAD-` | Manufacturing model, fixtures, patches, corner radii, DFM |
| [12-workarounds-tool-substitution.md](12-workarounds-tool-substitution.md) | `WRK-` | Declaring a tool as another type, undercuts, back chamfers, keyholes, saws |
| [13-version-history.md](13-version-history.md) | `VER-` | 2026 CAM/API/MCP changes by build |
| [14-extensions-entitlements.md](14-extensions-entitlements.md) | `EXT-` | Which features need the Manufacturing/Design extensions, Jan 2027 plans, API detection, files on seats without the extension |
| [sources.md](sources.md) | `SRC-` | Every source URL with a trust tier |
| [FUSION_DOCS_handoff.md](FUSION_DOCS_handoff.md) | `DOC-` | Priority entries in the rules book's `cam_rules/sources/FUSION_DOCS.md` format |

## How to cite

- Cite the entry ID, e.g. "per `TP2-04`" or "see `WRK-01`". IDs are permanent: never renumber;
  if an entry becomes wrong, mark it **SUPERSEDED by X** instead of deleting it.
- Every entry ends with its sources, e.g. `[SRC-02 DOC]`.
- `[EXT]` marks a feature that needs the **Fusion Manufacturing Extension** (or Fusion for Manufacturing).
  A rule that uses an `[EXT]` feature must have a non-extension fallback or say the extension is required.

## Trust tiers

`DOC` (Autodesk help/API) > `BLOG` (Autodesk blog) > `STAFF` (Autodesk employee on the forum) > `COMM`
(community). A `COMM`-only technique is a **lead, not a rule**: it must be proven in Fusion simulation
on a real part before the rules system marks it as trusted. See `12-workarounds-tool-substitution.md`.

## Adding entries (how this grows)

1. Add the source to `sources.md` with the next free `SRC-` number and a tier.
2. Add the entry to the right file with the next free ID for that prefix.
3. State the fact as Fusion/Autodesk states it; put any shop opinion in the rules system, not here.
4. If a Fusion release changes behaviour, add a `VER-` entry and annotate the affected entry with
   `Changed in <build>: ...`.

## Known gaps

See the end of [sources.md](sources.md): AskFusion/YouTube transcripts, the meaning of "v90", and
turning/additive/cutting are not covered yet.
