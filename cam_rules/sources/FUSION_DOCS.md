# Source: Autodesk Fusion documentation (CAD and CAM)

Techniques and procedures from Autodesk's Fusion manuals, the Fusion blog, AskFusion videos and Autodesk University
material. Each entry is a candidate rule: it lands here first with its link, then is promoted into the numbered rule
files (usually as `provisional`, since it is documented but not yet proven on the owner's machine).

Status of this file: **slot open.** A separate docs sweep is collecting entries; until it lands, only the items below
are recorded.

## Entry format

```markdown
### DOC-<AREA>-NNN: short title
- **URL:** https://help.autodesk.com/... (or blog / video URL with timestamp)
- **Retrieved:** YYYY-MM-DD, Fusion version if stated
- **Technique:** what Autodesk says to do, in our words, with the key settings
- **Applies to:** operation / tool type / workspace
- **Promoted to:** rule ID, or "not yet"
```

Areas: `SETUP`, `STOCK`, `2D`, `3D`, `HOLE`, `LINK`, `TOOL`, `SIM`, `POST`, `MACHINE`, `CAD`, `MCP`.

## Coverage plan

So the rule book ends up exhaustive, the sweep should fill each of these areas:

| Area | Topics to cover |
|---|---|
| SETUP | Setup creation, WCS options, stock modes (box, cylinder, solid, from preceding setup), fixtures, multiple setups, templates |
| 2D | 2D Adaptive, Pocket, Contour, Slot, Trace, Thread, Bore, Circular, Engrave, 2D Chamfer, Face; heights, passes, multiple depths, tabs |
| 3D | Adaptive, Pocket, Steep and Shallow, Scallop, Parallel, Contour, Pencil, Flat, Horizontal, Ramp, Morph, Flow, Spiral, Radial, Blend, Project, Deburr; rest machining; machining boundaries; tolerances and smoothing |
| HOLE | Drill cycles, hole recognition, peck / chip break, tapping, thread milling, boring |
| LINK | Linking tab: retracts, stay-down, lead-in / out, ramp types, transitions, high-feed linking |
| TOOL | Tool types and which ops accept each (form mill, slot mill, lollipop, dovetail, thread mill, tapered, chamfer), shaft and holder definitions, presets, libraries |
| SIM | Simulate, stock comparison, collision options, Simulate with Machine, machine-limit checks |
| POST | Post processing, NC programs, tool tables, setup sheets |
| MACHINE | Machine library, machine definitions with kinematics |
| CAD | Modeling for CAM: patch surfaces, boundaries, sketches, components for fixtures, design changes and CAM regeneration |
| MCP | What the Fusion MCP server exposes and how to drive CAM through it |

## Entries so far

### DOC-MCP-001: Connecting to the Fusion desktop MCP server
- **URL:** https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_connecting_to_the_fusion_mcp_server_html.html
- **Retrieved:** 2026-12-11
- **Technique:** Enable in Fusion Preferences > General > API, "Fusion MCP Server (runs locally on this device)". The server listens at `http://127.0.0.1:27182/mcp` (default port 27182, changeable in the preference), Streamable HTTP, no sign-in. Fusion must be open. Claude Desktop uses the "Autodesk Fusion" connector instead of a URL.
- **Applies to:** MCP
- **Promoted to:** cam_rules/MCP_SETUP.md

### DOC-MCP-002: Fusion MCP servers overview
- **URL:** https://help.autodesk.com/cloudhelp/ENU/Fusion-MCP/files/FMCP-OVERVIEW.htm
- **Retrieved:** 2026-12-11
- **Technique:** Two servers: the desktop Fusion MCP (live modeling, command execution, inspecting the active document; local only, no auth; tools discovered at connection time and may change between releases) and the cloud Fusion Data MCP (hubs, projects, items; Autodesk sign-in; Fusion need not run).
- **Applies to:** MCP
- **Promoted to:** CAM-API-001 (re-list tools after an update)

### DOC-TOOL-001: Form mill tools
- **URL:** https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/FORM-MILL-OVERVIEW.htm
- **Retrieved:** 2026-12-11
- **Technique:** A form mill is defined by a closed half-profile sketch, revolved. Compensation point set by the user or automatic (level with the tip, at the widest diameter); cutting height changed with Tip Offset in the Tool Library. Works with most 2D and 3D strategies, not most multi-axis ones. The toolpath is computed from an approximated end mill, but simulation shows the form.
- **Applies to:** TOOL, SIM
- **Promoted to:** CAM-SUB-004
